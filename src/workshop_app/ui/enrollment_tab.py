from tkinter import ttk, messagebox
from workshop_app.services.enrollment_service import (
    get_workshop_enrollment,
    get_enrolled_participants
)

def display_enrollment(parent, sessions, registrations):
    enrollment = get_workshop_enrollment(sessions)
    workshop_ids = {}

    table = ttk.Treeview(
        parent,
        columns=("workshop", "registered", "available", "status"),
        show="headings"
    )

    table.heading("workshop", text="Workshop")
    table.heading("registered", text="Enrolled")
    table.heading("available", text="Available Spaces")
    table.heading("status", text="Status")

    for item in enrollment:
        status = "Full" if item["full"] else "Available"
  
        row = table.insert("", "end", values=(
            item["workshop"],
            item["registered"],
            item["available"],
            status
        ))

        workshop_ids[row] = item["workshop_id"]

    table.pack(fill="both", expand=True)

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

    ttk.Button(
        parent,
        text="View Participants",
        command=view_participants
    ).pack()
    

