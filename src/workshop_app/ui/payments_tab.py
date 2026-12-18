from __future__ import annotations

import tkinter as tk
from tkinter import ttk
from workshop_app.services.payment_service import (
    get_payment_rows,
    get_receipt_lines,
    get_total_completed_payments,
)


def display_payments(parent, registrations):
    container = ttk.Frame(parent)
    container.pack(fill="both", expand=True)
    ttk.Label(container, text="Payments and Receipts").pack(anchor="w", padx=8, pady=4)

    columns = ("Customer", "Workshop", "Amount", "Date", "Transaction ID", "Status")
    table = ttk.Treeview(container, columns=columns, show="headings")

    for column in columns:
        table.heading(column, text=column)

    table.pack(fill="both", expand=True, padx=8, pady=4)

    total_var = tk.StringVar(value="Total completed payments: $0.00")
    ttk.Label(container, textvariable=total_var).pack(anchor="w", padx=8)

    def refresh():
        for row in table.get_children():
            table.delete(row)
        for index, row in enumerate(get_payment_rows(registrations)):
            table.insert("", "end", iid=str(index), values=row)
        total = get_total_completed_payments(registrations)
        total_var.set(f"Total completed payments: ${total:.2f}")

    def show_receipt():
        selected = table.selection()
        if not selected:
            return
        index = int(selected[0])
        if index >= len(registrations):
            return
        registration = registrations[index]

        window = tk.Toplevel(parent)
        window.title("Receipt")
        window.geometry("360x240")

        ttk.Label(window, text="Receipt").pack(pady=4)
        for line in get_receipt_lines(registration):
            ttk.Label(window, text=line).pack(anchor="w", padx=10)

    btn_row = ttk.Frame(container)
    btn_row.pack(anchor="w", padx=8, pady=6)
    ttk.Button(btn_row, text="View Receipt", command=show_receipt).pack(side="left")
    ttk.Button(btn_row, text="Refresh", command=refresh).pack(side="left", padx=8)

    refresh()
    container.refresh = refresh
    return container
