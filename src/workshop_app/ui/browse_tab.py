from __future__ import annotations

from workshop_app.models.session import Session
from workshop_app.models.workshop import Workshop
from workshop_app.services.workshop_service import WorkshopService, get_available_sessions


def format_workshop_details(workshop: Workshop, session: Session) -> str:
    activities = (
        "\n".join(f"- {activity}" for activity in workshop.activities) or "None listed"
    )
    supplies = "\n".join(f"- {supply}" for supply in workshop.supplies) or "None listed"

    return (
        f"{workshop.title}\n\n"
        f"Category: {workshop.category}\n"
        f"Description: {workshop.description}\n"
        f"Participants will create: {workshop.what_youll_make}\n"
        f"Class activities:\n{activities}\n"
        f"Experience level needed: {workshop.experience_level}\n"
        f"Materials needed:\n{supplies}\n"
        f"Date: {session.start_time.strftime('%Y-%m-%d %H:%M')}\n"
        f"Start time: {session.start_time.strftime('%Y-%m-%d %H:%M')}\n"
        f"Duration: {session.duration_minutes} minutes\n"
        f"Location: {session.location}\n"
        f"Price: ${workshop.price:.2f}"
    )


def browse_workshops(workshop_service: WorkshopService):
    sessions = workshop_service.get_upcoming_sessions()
    if not sessions:
        print("No upcoming workshop sessions are scheduled.")
        return

    while True:
        print("\nUpcoming workshops:")
        for index, session in enumerate(sessions, start=1):
            print(
                f"{index}. {session.workshop.title} - "
                f"{session.start_time.strftime('%Y-%m-%d %H:%M')}"
            )

        choice = input("Enter a number to view details, or q to quit: ")
        if choice.strip().lower() in {"q", "quit"}:
            return

        try:
            selection = int(choice.strip())
        except ValueError:
            print("Invalid input. Please enter a valid number, or q to quit.")
            continue

        if not 1 <= selection <= len(sessions):
            print("That workshop number is not in the list.")
            continue

        session = sessions[selection - 1]
        print(format_workshop_details(session.workshop, session))
        input("Press Enter to return to the workshop list.")


def format_browse_details(workshop: Workshop) -> str:
    """Return formatted materials and instructor info for browse view (PR #12)."""
    header = f"{workshop.title} ({workshop.category}) - ${workshop.price:.2f}"
    return f"{header}\n{workshop.format_materials_and_instructor()}"


def select_workshop_for_registration(workshops: list[Workshop], workshop_id: int) -> dict[str, object]:
    """Select a workshop by ID and determine whether registration is available (PR #13)."""
    selected = next((w for w in workshops if w.workshop_id == workshop_id), None)
    if selected is None:
        return {
            "selected_workshop": None,
            "can_register": False,
            "registration_label": None,
            "status_message": "Workshop not found.",
        }

    if selected.has_available_spaces():
        return {
            "selected_workshop": selected,
            "can_register": True,
            "registration_label": "Register for Workshop",
            "status_message": "Registration available",
        }

    return {
        "selected_workshop": selected,
        "can_register": False,
        "registration_label": None,
        "status_message": "Workshop full - registration unavailable",
    }


# --- Tkinter browse tab (PR #47) ---

def refresh_available_workshops(workshop_list, status_label, sessions, selection_state=None):
    import tkinter as tk
    available_sessions = get_available_sessions(sessions)
    #Clears old rows so refreshing doesn't duplicate them
    workshop_list.delete(0, tk.END)

    for session in available_sessions:
        workshop = session.workshop
        date = session.start_time.strftime("%b %d, %Y")
        start_time = session.start_time.strftime("%I:%M %p")

        workshop_list.insert(
            tk.END,
            f"{workshop.title} | {workshop.category} | "
            f"{workshop.experience_level} | {date} | {start_time} | "
            f"${workshop.price:.2f} | {session.available_spaces} spots left",
        )

    if selection_state is not None:
        selection_state["sessions"] = available_sessions

    status_label.configure(
        text="" if available_sessions else "No workshops are currently available. Check again later!"
    )


def create_browse_tab(notebook, get_sessions, on_register=None):
    import tkinter as tk
    from tkinter import ttk

    frame = ttk.Frame(notebook)
    notebook.add(frame, text="Browse")

    title_label = ttk.Label(frame, text="Available Workshops", font=("TkDefaultFont", 14, "bold"))
    title_label.pack(pady=(10, 4))

    status_label = ttk.Label(frame, text="")
    status_label.pack()

    workshop_list = tk.Listbox(frame, width=110, height=12)
    workshop_list.pack(fill="both", expand=True, padx=10, pady=10)

    details = tk.Text(frame, height=10, width=110, wrap="word")
    details.pack(fill="both", expand=False, padx=10, pady=(0, 10))
    details.configure(state="disabled")
    selection_state = {"sessions": []}

    def show_details(_event=None):
        sel = workshop_list.curselection()
        details.configure(state="normal")
        details.delete("1.0", "end")
        if not sel:
            details.insert("end", "Select a workshop to view details.\n")
        else:
            session = selection_state["sessions"][sel[0]]
            details.insert("end", format_workshop_details(session.workshop, session))
        details.configure(state="disabled")

    def do_refresh():
        refresh_available_workshops(workshop_list, status_label, get_sessions(), selection_state)
        show_details()

    def register_selected():
        sel = workshop_list.curselection()
        if not sel:
            status_label.configure(text="Select a workshop first, then click Register for Selected.")
            return
        session = selection_state["sessions"][sel[0]]
        if on_register is not None:
            on_register(session)
        else:
            status_label.configure(text=f"Selected: {session.workshop.title} (Session {session.session_id})")

    workshop_list.bind("<<ListboxSelect>>", show_details)

    btn_row = ttk.Frame(frame)
    btn_row.pack(pady=(0, 10))
    ttk.Button(btn_row, text="Refresh", command=do_refresh).pack(side="left", padx=8)
    ttk.Button(btn_row, text="Register for Selected", command=register_selected).pack(side="left", padx=8)

    do_refresh()
    frame.refresh = do_refresh
    frame.get_selected_session = lambda: selection_state["sessions"][workshop_list.curselection()[0]] if workshop_list.curselection() else None
    return frame
