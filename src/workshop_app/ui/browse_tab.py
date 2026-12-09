import tkinter as tk
from tkinter import ttk

def display_availability(parent, session):
        ttk.Label(parent, text=f"Maximum Capacity: {session.max_capacity}").pack()
        ttk.Label(parent, text=f"Remaining Spaces: {session.available_spaces}").pack()

        if not session.is_upcoming:
            status = "Registration Closed"
        elif session.is_fully_booked:
            status = "Fully Booked"
        else:
            status = "Registration Available"

        ttk.Label(parent, text=f"Status: {status}").pack()
from workshop_app.models.session import Session
from workshop_app.models.workshop import Workshop
from workshop_app.services.workshop_service import WorkshopService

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
