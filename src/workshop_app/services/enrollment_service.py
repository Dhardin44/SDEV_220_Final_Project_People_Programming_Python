from __future__ import annotations

def get_workshop_enrollment(sessions):
    enrollment = []
    for session in sessions:
        if session.is_upcoming:
            enrollment.append({
                "workshop_id": session.workshop.workshop_id,
                "workshop": session.workshop.title,
                "registered": session.registered_count,
                "available": session.available_spaces,
                "full": session.is_fully_booked
            })
    return enrollment


def get_enrolled_participants(registrations, workshop_id):
    participants = []
    for registration in registrations:
        if registration.workshop_id == workshop_id:
            if registration.registration_status.lower() == "confirmed":
                participants.append(registration.customer_name)
    return participants
