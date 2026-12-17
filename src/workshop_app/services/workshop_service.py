from __future__ import annotations

import json
import os
from datetime import datetime
from workshop_app.models.workshop import Workshop


def display_available_workshops(sessions):
    #Prints upcoming workshop sessions with open seats
    print("Available Workshops:")
    print("---------------------")

    for session in sessions:
        #Shows sessions that haven't started and still have open seats
        if session.is_upcoming and not session.is_fully_booked:
            workshop = session.workshop
            print(f"\nWorkshop ID: {workshop.workshop_id}")
            print(f"Title: {workshop.title}")
            print(f"Category: {workshop.category}")
            print(f"Price: ${workshop.price:.2f}")
            print(f"Description: {workshop.description}")
            print(f"Session ID: {session.session_id}")
            print(f"Date and Time: {session.start_time}")
            print(f"Available Spots: {session.available_spaces}")
            print("---------------------")


def get_available_sessions(sessions):
    #Returns workshow sessions that are upcoming
    return [
        session
        for session in sessions
        if session.is_upcoming
        and not session.is_fully_booked
        and not getattr(session, "is_canceled", False)
    ]


class WorkshopService:
    def __init__(self, sessions=None):
        self.sessions = list(sessions) if sessions else []

    def get_upcoming_sessions(self):
        now = datetime.now()
        return [s for s in self.sessions if s.start_time > now and not getattr(s, "is_canceled", False)]


# --- save/edit (PR #35) ---

def save_workshops(workshops):
    workshop_data = []
    for workshop in workshops:
        workshop_data.append({
            "workshop_id": workshop.workshop_id,
            "title": workshop.title,
            "category": workshop.category,
            "price": workshop.price,
            "description": workshop.description,
            "supply_list": getattr(workshop, "supply_list", getattr(workshop, "store_materials", [])),
        })

    with open("workshops_temp.json", "w") as file:
        json.dump(workshop_data, file, indent=4)

    os.replace("workshops_temp.json", "workshops.json")


def load_workshops():
    workshops = []
    try:
        with open("workshops.json", "r") as file:
            workshop_data = json.load(file)

        for data in workshop_data:
            workshops.append(Workshop(
                data["workshop_id"],
                data["title"],
                data["category"],
                data["price"],
                data["description"],
                supply_list=data.get("supply_list", []),
            ))
    except FileNotFoundError:
        return []
    return workshops


def validate_workshop(title, category, price, description):
    if not str(title).strip():
        return False
    if not str(category).strip():
        return False
    if not str(description).strip():
        return False
    if price < 0:
        return False
    return True


def edit_workshop(workshops, workshop_id, title, category, price, description):
    try:
        price = float(price)
    except (ValueError, TypeError):
        return False

    if not validate_workshop(title, category, price, description):
        return False

    for workshop in workshops:
        if workshop.workshop_id == workshop_id:
            workshop.title = title
            workshop.category = category
            workshop.price = price
            workshop.description = description
            save_workshops(workshops)
            return True
    return False


def validate_date(start_time):
    if not isinstance(start_time, datetime):
        return False
    if start_time <= datetime.now():
        return False
    return True
