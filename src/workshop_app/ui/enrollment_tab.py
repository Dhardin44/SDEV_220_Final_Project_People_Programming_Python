from __future__ import annotations

from tkinter import ttk, messagebox
from workshop_app.services.enrollment_service import (
    get_workshop_enrollment,
    get_enrolled_participants
)


def display_enrollment(parent, sessions, registrations):
    container = ttk.Frame(parent)
    container.pack(fill="both", expand=True)

    table = ttk.Treeview(
        container,
        columns=("workshop", "registered", "available", "status"),
        show="headings"
    )

    table.heading("workshop", text="Workshop")
    table.heading("registered", text="Enrolled")
    table.heading("available", text="Available Spaces")
    table.heading("status", text="Status")
    table.pack(fill="both", expand=True, padx=8, pady=8)

    workshop_ids = {}

    def refresh():
        for row in table.get_children():
            table.delete(row)
        workshop_ids.clear()
        for item in get_workshop_enrollment(sessions):
            status = "Full" if item["full"] else "Available"
            row = table.insert("", "end", values=(
                item["workshop"],
                item["registered"],
                item["available"],
                status
            ))
            workshop_ids[row] = item["workshop_id"]

    def view_participants():
        selected = table.selection()
        if not selected:
            messagebox.showwarning("Selection", "Select a workshop first.")
            return
        workshop_id = workshop_ids[selected[0]]
        participants = get_enrolled_participants(registrations, workshop_id)
        if participants:
            messagebox.showinfo("Participants", "\n".join(participants))
        else:
            messagebox.showinfo("Participants", "No registered participants.")

    btn_row = ttk.Frame(container)
    btn_row.pack(anchor="w", padx=8, pady=4)
    ttk.Button(btn_row, text="View Participants", command=view_participants).pack(side="left")
    ttk.Button(btn_row, text="Refresh", command=refresh).pack(side="left", padx=8)

    refresh()
    container.refresh = refresh
    return container
