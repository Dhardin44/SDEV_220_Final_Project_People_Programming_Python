from __future__ import annotations

def get_assigned_workshops(sessions, instructor_email):
    assigned_workshops = []
    for session in sessions:
        if session.workshop.instructor_email == instructor_email:
            assigned_workshops.append(session)
    return assigned_workshops


def get_instructors(sessions):
    instructors = {}
    for session in sessions:
        workshop = session.workshop
        if workshop.instructor_email:
            instructors[f"{workshop.instructor_name} ({workshop.instructor_email})"] = workshop.instructor_email
    return instructors


def get_registered_participants(registrations, workshop_id):
    participants = []
    for registration in registrations:
        if registration.workshop_id == workshop_id:
            if registration.registration_status.lower() == "confirmed":
                participants.append(registration.customer_name)
    return participants
