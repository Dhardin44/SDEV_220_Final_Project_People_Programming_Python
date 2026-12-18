from __future__ import annotations

import tkinter as tk
from tkinter import ttk
from workshop_app.services.instructor_service import get_assigned_workshops, get_registered_participants, get_instructors


def display_instructor_workshops(parent, sessions, instructors, registrations=()):
    container = ttk.Frame(parent)
    container.pack(fill="both", expand=True)
    ttk.Label(container, text="Select Instructor:").pack(anchor="w", padx=8, pady=4)

    selected_instructor = tk.StringVar()

    instructor_dropdown = ttk.Combobox(
        container,
        textvariable=selected_instructor,
        values=list(instructors.keys()),
        state="readonly",
        width=50,
    )
    instructor_dropdown.pack(anchor="w", padx=8, pady=4)

    results_frame = ttk.Frame(container)
    results_frame.pack(fill="both", expand=True, padx=8, pady=4)

    def show_participants(session):
        participants = get_registered_participants(registrations, session.workshop.workshop_id)
        window = tk.Toplevel(parent)
        window.title("Registered Participants")
        window.geometry("320x220")
        ttk.Label(window, text=f"Participants: {session.workshop.title}").pack(pady=4)
        if not participants:
            ttk.Label(window, text="No registered participants.").pack()
        else:
            for participant in participants:
                ttk.Label(window, text=participant).pack(anchor="w", padx=10)

    def refresh(_event=None):
        for widget in results_frame.winfo_children():
            widget.destroy()

        current = get_instructors(sessions)
        instructor_dropdown["values"] = list(current.keys())
        key = selected_instructor.get()
        if key not in current and current:
            key = next(iter(current.keys()))
            selected_instructor.set(key)
        if not key or key not in current:
            ttk.Label(results_frame, text="No instructors available.").pack(anchor="w")
            return

        assigned_workshops = get_assigned_workshops(sessions, current[key])
        if not assigned_workshops:
            ttk.Label(results_frame, text="No workshops assigned.").pack(anchor="w")
            return

        for session in assigned_workshops:
            card = ttk.LabelFrame(results_frame, text=session.workshop.title)
            card.pack(fill="x", padx=4, pady=4)
            ttk.Label(card, text=f"Date: {session.start_time:%m/%d/%Y}  Start: {session.start_time:%I:%M %p}").pack(anchor="w", padx=6)
            ttk.Label(card, text=f"Duration: {getattr(session, 'duration', 'TBD')}  Location: {getattr(session, 'location', 'TBD')}").pack(anchor="w", padx=6)
            ttk.Label(card, text=f"Capacity: {session.max_capacity}  Current Enrollment: {session.registered_count}").pack(anchor="w", padx=6)
            if getattr(session, "is_cancelled", False) or getattr(session, "is_canceled", False):
                ttk.Label(card, text="Status: Canceled").pack(anchor="w", padx=6)
            ttk.Button(card, text="View Registered Participants", command=lambda s=session: show_participants(s)).pack(anchor="w", padx=6, pady=4)

    instructor_dropdown.bind("<<ComboboxSelected>>", refresh)
    refresh()
    container.refresh = refresh
    return container
