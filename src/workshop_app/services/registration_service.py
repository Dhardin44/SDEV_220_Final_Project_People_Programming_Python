from __future__ import annotations

def find_registration(registrations, registration_id):
    for registration in registrations:
        if registration.registration_id == registration_id:
            return registration
    return None
