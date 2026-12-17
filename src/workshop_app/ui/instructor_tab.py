from __future__ import annotations

import tkinter as tk
from tkinter import ttk
from workshop_app.services.instructor_service import get_assigned_workshops, get_registered_participants


def display_instructor_workshops(parent, sessions, instructors, registrations=()):
    ttk.Label(parent, text="Select Instructor:").pack()

    selected_instructor = tk.StringVar()

    instructor_dropdown = ttk.Combobox(
        parent,
        textvariable=selected_instructor,
        values=list(instructors.keys()),
        state="readonly"
    )
    instructor_dropdown.pack()

    results_frame = ttk.Frame(parent)
    results_frame.pack()

    def show_participants(session):
        participants = get_registered_participants(
            registrations, session.workshop.workshop_id
        )

        window = tk.Toplevel(parent)
        window.title("Registered Participants")
        window.geometry("300x200")

        ttk.Label(window, text="Registered Participants").pack()

        if not participants:
            ttk.Label(window, text="No registered participants.").pack()
        else:
            for participant in participants:
                ttk.Label(window, text=participant).pack()

    def show_workshops(event):
        for widget in results_frame.winfo_children():
            widget.destroy()

        key = selected_instructor.get()
        if not key or key not in instructors:
            return
        assigned_workshops = get_assigned_workshops(sessions, instructors[key])

        if not assigned_workshops:
            ttk.Label(results_frame, text="No workshops assigned.").pack()
            return

        for session in assigned_workshops:
            ttk.Label(results_frame, text=f"Workshop: {session.workshop.title}").pack()
            ttk.Label(results_frame, text=f"Date: {session.start_time:%m/%d/%Y}").pack()
            ttk.Label(results_frame, text=f"Start Time: {session.start_time:%I:%M %p}").pack()
            ttk.Label(results_frame, text=f"Duration: {getattr(session, 'duration', 'TBD')}").pack()
            ttk.Label(results_frame, text=f"Location: {getattr(session, 'location', 'TBD')}").pack()
            ttk.Label(results_frame, text=f"Capacity: {session.max_capacity}").pack()
            ttk.Label(results_frame, text=f"Current Enrollment: {session.registered_count}").pack()

            if getattr(session, "is_cancelled", False) or getattr(session, "is_canceled", False):
                ttk.Label(results_frame, text="Status: Canceled").pack()

            ttk.Button(
                results_frame,
                text="View Registered Participants",
                command=lambda s=session: show_participants(s)
            ).pack()

    instructor_dropdown.bind("<<ComboboxSelected>>", show_workshops)
