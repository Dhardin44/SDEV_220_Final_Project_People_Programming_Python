import tkinter as tk
from workshop_app.models.workshop import Workshop
from workshop_app.services.booking_service import build_checkout_summary, process_simulated_payment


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


class SimulatedCheckoutFrame(tk.Frame):
    """Tkinter simulated checkout screen with Confirm and Cancel actions."""

    def __init__(self, master: tk.Misc, workshop: Workshop, quantity: int = 1):
        super().__init__(master)
        self.workshop = workshop
        self.quantity = quantity
        self.result: dict[str, object] | None = None

        summary = build_checkout_summary(workshop, quantity=quantity)
        tk.Label(self, text="Simulated Checkout", font=("TkDefaultFont", 14, "bold")).pack(pady=(8, 4))
        tk.Label(self, text=f"Workshop: {summary['workshop_name']}").pack()
        tk.Label(self, text=f"Price: ${summary['unit_price']:.2f}").pack()
        tk.Label(self, text=f"Total Amount Due: ${summary['total_amount_due']:.2f}").pack()
        tk.Label(
            self,
            text="Simulated payment only. No real card information is collected.",
        ).pack(pady=(4, 8))

        btn_row = tk.Frame(self)
        btn_row.pack(pady=4)
        tk.Button(btn_row, text="Confirm Payment", command=self.confirm_payment).pack(side=tk.LEFT, padx=6)
        tk.Button(btn_row, text="Cancel Payment", command=self.cancel_payment).pack(side=tk.LEFT, padx=6)

    def confirm_payment(self) -> dict[str, object]:
        self.result = process_simulated_payment(self.workshop, action="confirm", quantity=self.quantity)
        return self.result

    def cancel_payment(self) -> dict[str, object]:
        self.result = process_simulated_payment(self.workshop, action="cancel", quantity=self.quantity)
        return self.result
