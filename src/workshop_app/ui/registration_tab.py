from tkinter import ttk

def display_cancellation_confirmation(parent, refund_status, refund_amount):
    ttk.Label(parent, text="Registration successfully canceled.").pack()
    ttk.Label(parent, text=f"Refund Status: {refund_status}").pack()

    if refund_amount is not None:
        ttk.Label(parent, text=f"Refund Amount: ${refund_amount:.2f}").pack()

