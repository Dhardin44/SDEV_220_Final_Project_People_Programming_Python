from __future__ import annotations

from pathlib import Path
from tkinter import messagebox, ttk
from workshop_app.models.registration import Registration
from workshop_app.models.workshop import Workshop
from workshop_app.services.booking_service import (
    build_checkout_summary,
    cancel_registration,
    generate_email_confirmation,
    generate_registration_confirmation,
    process_simulated_payment,
    save_registration_and_payment,
    verify_workshop_availability,
)
from workshop_app.services.availability_service import restore_workshop_availability
from workshop_app.services.registration_service import find_registration


def format_email_confirmation_display(
    registration: Registration,
    workshop: Workshop,
    save_path: str | Path | None = None,
) -> str:
    """Return displayable simulated email confirmation text."""
    email_data = generate_email_confirmation(registration, workshop, save_path=save_path)
    return str(email_data["body"])


def render_registration_confirmation(registration: Registration) -> str:
    """Render the confirmation banner and simulated receipt text."""
    confirmation = generate_registration_confirmation(registration)
    return f"{confirmation['success_message']}\n\n{confirmation['receipt_text']}"


def render_simulated_checkout_screen(workshop: Workshop, quantity: int = 1) -> str:
    """Return formatted simulated checkout screen text."""
    summary = build_checkout_summary(workshop, quantity=quantity)
    return (
        "=== Simulated Checkout ===\n"
        f"Workshop: {summary['workshop_name']}\n"
        f"Price: ${summary['unit_price']:.2f}\n"
        f"Total Amount Due: ${summary['total_amount_due']:.2f}\n"
        "Notice: Simulated checkout only — do not enter real payment card information.\n"
        "[Confirm Payment]  [Cancel Payment]"
    )


class SimulatedCheckoutFrame:
    """Tkinter simulated checkout screen with Confirm and Cancel actions (lazy-imports tkinter)."""

    def __init__(self, master, workshop: Workshop, quantity: int = 1):
        import tkinter as tk

        self._tk = tk
        self.frame = tk.Frame(master)
        self.workshop = workshop
        self.quantity = quantity
        self.result: dict[str, object] | None = None

        summary = build_checkout_summary(workshop, quantity=quantity)
        tk.Label(self.frame, text="Simulated Checkout", font=("TkDefaultFont", 14, "bold")).pack(pady=(8, 4))
        tk.Label(self.frame, text=f"Workshop: {summary['workshop_name']}").pack()
        tk.Label(self.frame, text=f"Price: ${summary['unit_price']:.2f}").pack()
        tk.Label(self.frame, text=f"Total Amount Due: ${summary['total_amount_due']:.2f}").pack()
        tk.Label(self.frame, text="Simulated payment only. No real card information is collected.").pack(pady=(4, 8))

        btn_row = tk.Frame(self.frame)
        btn_row.pack(pady=4)
        tk.Button(btn_row, text="Confirm Payment", command=self.confirm_payment).pack(side=tk.LEFT, padx=6)
        tk.Button(btn_row, text="Cancel Payment", command=self.cancel_payment).pack(side=tk.LEFT, padx=6)

    def pack(self, **kwargs):
        self.frame.pack(**kwargs)

    def confirm_payment(self) -> dict[str, object]:
        self.result = process_simulated_payment(self.workshop, action="confirm", quantity=self.quantity)
        return self.result

    def cancel_payment(self) -> dict[str, object]:
        self.result = process_simulated_payment(self.workshop, action="cancel", quantity=self.quantity)
        return self.result


def collect_and_validate_registration(
    workshops: list[Workshop],
    workshop_id: int | None,
    customer_name: str,
    email: str,
    phone: str,
) -> dict[str, object]:
    """Select an available workshop and collect/validate customer registration info (PR #15)."""
    errors: list[str] = []

    selected = next((w for w in workshops if w.workshop_id == workshop_id), None)
    if selected is None:
        errors.append("Please select a valid workshop.")
    elif not selected.has_available_spaces():
        errors.append("Selected workshop has no available spaces.")

    clean_name = customer_name.strip()
    clean_email = email.strip()
    clean_phone = phone.strip()

    if not clean_name:
        errors.append("Customer name is required.")
    if not clean_email or "@" not in clean_email:
        errors.append("Valid email address is required.")
    digits_only = "".join(ch for ch in clean_phone if ch.isdigit())
    if len(digits_only) < 7:
        errors.append("Valid phone number is required.")

    if errors:
        return {"is_valid": False, "errors": errors, "registration_data": None}

    return {
        "is_valid": True,
        "errors": [],
        "registration_data": {
            "workshop_id": selected.workshop_id,
            "workshop_title": selected.title,
            "customer_name": clean_name,
            "email": clean_email,
            "phone": clean_phone,
        },
    }


def confirm_cancellation(registration):
    if registration.registration_status.lower() != "confirmed":
        messagebox.showwarning("Cancellation", "Registration is not active.")
        return False

    confirmed = messagebox.askyesno(
        "Confirm Cancellation",
        "Are you sure you want to cancel this registration?"
    )

    if confirmed:
        return cancel_registration(registration)

    return False


def display_cancel_button(parent, registration):
    ttk.Button(
        parent,
        text="Cancel Registration",
        command=lambda: confirm_cancellation(registration)
    ).pack()


def display_cancellation_confirmation(parent, refund_status, refund_amount):
    ttk.Label(parent, text="Registration successfully canceled.").pack()
    ttk.Label(parent, text=f"Refund Status: {refund_status}").pack()
    if refund_amount is not None:
        ttk.Label(parent, text=f"Refund Amount: ${refund_amount:.2f}").pack()


def _session_label(session):
    dt = session.start_time.strftime("%Y-%m-%d %H:%M")
    return f"{session.session_id}: {session.workshop.title} ({dt}) - {session.available_spaces} spots left"


def display_registration_panel(parent, sessions, registrations, on_change=None, preselect_session_id=None):
    import tkinter as tk

    container = ttk.Frame(parent)
    container.pack(fill="both", expand=True, padx=10, pady=10)

    # --- Register section ---
    reg_box = ttk.LabelFrame(container, text="Register for a Workshop")
    reg_box.pack(fill="x", padx=5, pady=5)

    ttk.Label(reg_box, text="Select session:").grid(row=0, column=0, sticky="w", padx=5, pady=2)
    session_var = tk.StringVar()
    session_combo = ttk.Combobox(reg_box, textvariable=session_var, state="readonly", width=70)
    session_combo.grid(row=0, column=1, sticky="w", padx=5, pady=2)

    mapping = {}

    def refresh_sessions():
        values = []
        mapping.clear()
        for s in sessions:
            if s.is_upcoming and not getattr(s, "is_canceled", False) and not s.is_fully_booked:
                label = _session_label(s)
                values.append(label)
                mapping[label] = s
        session_combo["values"] = values
        if values:
            # keep current selection if still present
            current = session_var.get()
            if current in mapping:
                session_combo.set(current)
            else:
                session_combo.current(0)
        else:
            session_var.set("")

    def preselect(session_id):
        refresh_sessions()
        for label, sess in mapping.items():
            if sess.session_id == session_id:
                session_combo.set(label)
                status_var.set(f"Selected: {sess.workshop.title}")
                return True
        status_var.set("Selected session is not available for registration.")
        return False

    refresh_sessions()

    ttk.Label(reg_box, text="Name:").grid(row=1, column=0, sticky="w", padx=5, pady=2)
    name_var = tk.StringVar()
    ttk.Entry(reg_box, textvariable=name_var, width=35).grid(row=1, column=1, sticky="w", padx=5, pady=2)

    ttk.Label(reg_box, text="Email:").grid(row=2, column=0, sticky="w", padx=5, pady=2)
    email_var = tk.StringVar()
    ttk.Entry(reg_box, textvariable=email_var, width=35).grid(row=2, column=1, sticky="w", padx=5, pady=2)

    ttk.Label(reg_box, text="Phone:").grid(row=3, column=0, sticky="w", padx=5, pady=2)
    phone_var = tk.StringVar()
    ttk.Entry(reg_box, textvariable=phone_var, width=35).grid(row=3, column=1, sticky="w", padx=5, pady=2)

    status_var = tk.StringVar(value="Select an available session to register.")
    ttk.Label(reg_box, textvariable=status_var, foreground="blue").grid(row=5, column=0, columnspan=2, sticky="w", padx=5, pady=4)

    def submit_registration():
        label = session_var.get()
        session = mapping.get(label)
        if session is None:
            messagebox.showwarning("Registration", "Please select an available session.")
            return
        workshop = session.workshop
        info = collect_and_validate_registration([workshop], workshop.workshop_id, name_var.get(), email_var.get(), phone_var.get())
        if not info["is_valid"]:
            messagebox.showerror("Registration", "\n".join(info["errors"]))
            return
        avail = verify_workshop_availability(workshop, 1, session=session)
        if not avail["available"]:
            messagebox.showwarning("Registration", str(avail["reason"]))
            refresh_sessions()
            return
        summary = build_checkout_summary(workshop, 1)
        confirm = messagebox.askyesno(
            "Simulated Checkout",
            f"Workshop: {summary['workshop_name']}\nPrice: ${summary['unit_price']:.2f}\nTotal Due: ${summary['total_amount_due']:.2f}\n\nSimulated payment only. Confirm payment?"
        )
        if not confirm:
            process_simulated_payment(workshop, action="cancel", quantity=1)
            status_var.set("Payment canceled. Registration not saved.")
            return
        process_simulated_payment(workshop, action="confirm", quantity=1)
        result = save_registration_and_payment(
            workshop=workshop,
            customer_name=name_var.get(),
            customer_email=email_var.get(),
            customer_phone=phone_var.get(),
            payment_amount=summary["total_amount_due"],
            payment_status="confirmed",
            spots_reserved=1,
            store=registrations,
            session=session,
        )
        if not result["saved"]:
            messagebox.showerror("Registration", str(result.get("error")))
            return
        registration = result["registration"]
        confirmation = render_registration_confirmation(registration)
        status_var.set(f"Registered! ID: {registration.registration_id} | TXN: {registration.transaction_id}")
        messagebox.showinfo("Registration Confirmed", confirmation)
        name_var.set("")
        email_var.set("")
        phone_var.set("")
        refresh_sessions()
        refresh_details()
        if on_change:
            on_change()

    ttk.Button(reg_box, text="Register (Simulated Checkout)", command=submit_registration).grid(row=4, column=1, sticky="w", padx=5, pady=6)
    ttk.Button(reg_box, text="Refresh Sessions", command=refresh_sessions).grid(row=4, column=0, sticky="w", padx=5, pady=6)

    # --- Lookup/manage section ---
    lookup_box = ttk.LabelFrame(container, text="Find / Manage Registration")
    lookup_box.pack(fill="both", expand=True, padx=5, pady=5)

    ttk.Label(lookup_box, text="Registration ID:").grid(row=0, column=0, sticky="w", padx=5, pady=2)
    lookup_var = tk.StringVar()
    ttk.Entry(lookup_box, textvariable=lookup_var, width=30).grid(row=0, column=1, sticky="w", padx=5, pady=2)

    details = tk.Text(lookup_box, height=10, width=90)
    details.grid(row=2, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)
    details.configure(state="disabled")

    current = {"registration": None}

    def show_details(registration):
        details.configure(state="normal")
        details.delete("1.0", "end")
        if registration is None:
            details.insert("end", "Registration not found.\n")
        else:
            lines = [
                f"Registration ID: {registration.registration_id}",
                f"Workshop: {registration.workshop_title} (ID: {registration.workshop_id})",
                f"Session ID: {getattr(registration, 'session_id', None)}",
                f"Customer: {registration.customer_name}",
                f"Email: {registration.customer_email}",
                f"Phone: {registration.customer_phone}",
                f"Spots Reserved: {registration.spots_reserved}",
                f"Payment: ${registration.payment_amount:.2f} ({registration.payment_status}) on {registration.payment_date}",
                f"Transaction: {registration.transaction_id}",
                f"Status: {registration.registration_status}",
            ]
            details.insert("end", "\n".join(lines))
        details.configure(state="disabled")

    def refresh_details():
        reg = current.get("registration")
        if reg is not None:
            show_details(find_registration(registrations, reg.registration_id) or reg)

    def do_search():
        reg = find_registration(registrations, lookup_var.get().strip())
        current["registration"] = reg
        show_details(reg)

    def _find_session_for_registration(reg):
        session_id = getattr(reg, "session_id", None)
        if session_id is not None:
            for s in sessions:
                if s.session_id == session_id:
                    return s
        # fallback: match by workshop and available enrollment to restore
        for s in sessions:
            if s.workshop.workshop_id == reg.workshop_id and s.registered_count >= reg.spots_reserved:
                return s
        for s in sessions:
            if s.workshop.workshop_id == reg.workshop_id:
                return s
        return None

    def do_cancel():
        reg = current.get("registration")
        if reg is None:
            messagebox.showwarning("Cancellation", "Search for a registration first.")
            return
        if reg.registration_status.lower() != "confirmed":
            messagebox.showwarning("Cancellation", "Registration is not active.")
            return
        if not messagebox.askyesno("Confirm Cancellation", f"Cancel {reg.registration_id} for {reg.customer_name}?"):
            return
        if not cancel_registration(reg):
            messagebox.showwarning("Cancellation", "Registration could not be canceled.")
            return
        session = _find_session_for_registration(reg)
        workshop = session.workshop if session else Workshop(reg.workshop_id, reg.workshop_title, "", 0.0, "")
        restore_workshop_availability(workshop, reg.spots_reserved, session=session)
        reg.payment_status = "refunded"
        show_details(reg)
        refresh_sessions()
        if on_change:
            on_change()
        messagebox.showinfo("Cancellation", f"Registration {reg.registration_id} canceled. Refund status: refunded.")

    def view_receipt():
        reg = current.get("registration")
        if reg is None:
            messagebox.showwarning("Receipt", "Search for a registration first.")
            return
        window = tk.Toplevel(parent)
        window.title(f"Receipt - {reg.registration_id}")
        window.geometry("560x360")
        text = tk.Text(window, wrap="word")
        text.pack(fill="both", expand=True, padx=8, pady=8)
        text.insert("end", render_registration_confirmation(reg))
        text.configure(state="disabled")

    def view_email_confirmation():
        reg = current.get("registration")
        if reg is None:
            messagebox.showwarning("Email Confirmation", "Search for a registration first.")
            return
        session = _find_session_for_registration(reg)
        workshop = session.workshop if session else Workshop(reg.workshop_id, reg.workshop_title, "", 0.0, "")
        window = tk.Toplevel(parent)
        window.title(f"Email Confirmation - {reg.registration_id}")
        window.geometry("760x420")
        text = tk.Text(window, wrap="word")
        text.pack(fill="both", expand=True, padx=8, pady=8)
        text.insert("end", format_email_confirmation_display(reg, workshop))
        text.configure(state="disabled")

    ttk.Button(lookup_box, text="Search", command=do_search).grid(row=0, column=2, sticky="w", padx=5, pady=2)
    ttk.Button(lookup_box, text="View Receipt", command=view_receipt).grid(row=1, column=0, sticky="w", padx=5, pady=4)
    ttk.Button(lookup_box, text="View Email Confirmation", command=view_email_confirmation).grid(row=1, column=1, sticky="w", padx=5, pady=4)
    ttk.Button(lookup_box, text="Cancel Selected Registration", command=do_cancel).grid(row=1, column=2, sticky="w", padx=5, pady=4)

    if preselect_session_id is not None:
        preselect(preselect_session_id)

    container.refresh_sessions = refresh_sessions
    container.preselect = preselect
    container.refresh_details = refresh_details
    return container
