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
)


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
