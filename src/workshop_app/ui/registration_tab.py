from tkinter import messagebox, ttk
from workshop_app.services.booking_service import cancel_registration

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