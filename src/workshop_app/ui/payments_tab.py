from __future__ import annotations

import tkinter as tk
from tkinter import ttk
from workshop_app.services.payment_service import (
    get_payment_rows,
    get_receipt_lines,
    get_total_completed_payments,
)


def display_payments(parent, registrations):
    ttk.Label(parent, text="Payments and Receipts").pack()

    if not registrations:
        ttk.Label(parent, text="No payments have been recorded.").pack()
        return

    columns = ("Customer", "Workshop", "Amount", "Date", "Transaction ID", "Status")
    table = ttk.Treeview(parent, columns=columns, show="headings")

    for column in columns:
        table.heading(column, text=column)

    for index, row in enumerate(get_payment_rows(registrations)):
        table.insert("", "end", iid=str(index), values=row)

    table.pack()

    total = get_total_completed_payments(registrations)
    ttk.Label(parent, text=f"Total completed payments: ${total:.2f}").pack()

    def show_receipt():
        selected = table.selection()

        if not selected:
            return

        registration = registrations[int(selected[0])]

        window = tk.Toplevel(parent)
        window.title("Receipt")
        window.geometry("300x200")

        ttk.Label(window, text="Receipt").pack()

        for line in get_receipt_lines(registration):
            ttk.Label(window, text=line).pack()

    ttk.Button(parent, text="View Receipt", command=show_receipt).pack()
