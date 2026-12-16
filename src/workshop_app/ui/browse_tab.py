import tkinter as tk
from tkinter import ttk

from workshop_app.services.workshop_service import get_available_sessions

#Shows workshop sessions available for registration, returns workshop details, and notifies if sessions are unavailable
def refresh_available_workshops(workshop_list, status_label, sessions):
    available_sessions = get_available_sessions(sessions)
    #Clears old rows so refreshing doesn't duplicate them
    workshop_list.delete(0, tk.END)

    for session in available_sessions:
        workshop = session.workshop
        date = session.start_time.strftime("%b %d, %Y")
        start_time = session.start_time.strftime("%I:%M %p")

        workshop_list.insert(
            tk.END
            f"{workshop.title} | {workshop.category} | "
            f"{workshop.experience_level} | {date} | {start_time} | "
            f"${workshop.price:.2f} | {session.available_spaces} spots left",
        )
    
    status_label.configure(
        text="" if available_sessions else "No workshops are currently available. Check again later!"
    )

    return available_sessions

#Creates the browse tab and loads initial list of sessions
def create_browse_tab(notebook, get_sessions):
    browse_tab = ttk.Frame(notebook)
    notebook.add(browse_tab, text="Browse")

    workshop_list = tk.Listbox(browse_tab, width=90, height=10)
    workshop_list.pack(fill="both", expand=True, padx=10, pady=10)

    status_label = ttk.Label(browse_tab)
    status_label.pack(anchor="w", padx=10)

    #Fetches the newest workshop sessions each time the tab refreshes
    def refresh():
        refresh_available_workshops(
            workshop_list, status_label, get_sessions()
        )
    
    ttk.Button(browse_tab, text="Refresh", command=refresh).pack(
        anchor="w", padx=10, pady=10
    )

    refresh()
    return browse_tab