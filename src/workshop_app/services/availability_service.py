from __future__ import annotations

def restore_workshop_availability(workshop, spots_reserved, session=None) -> bool:
    """Gives spots back to a workshop after a registration is cancelled.
    Returns True if the spots were restored, False if the number is not allowed."""
    # Booleans and floats are not allowed (True would otherwise count as 1)
    if isinstance(spots_reserved, (bool, float)):
        return False

    # Make sure the number of spots is a whole number
    try:
        spots_reserved = int(spots_reserved)
    except (ValueError, TypeError):
        return False

    # At least 1 spot must be given back
    if spots_reserved < 1:
        return False

    enrolled = session.registered_count if session is not None else workshop.enrolled_count
    # Can't give back more spots than the number of people enrolled
    if spots_reserved > enrolled:
        return False

    # Lower the enrollment total, which frees up the same number of spots
    if session is not None:
        session.registered_count -= spots_reserved
        workshop.enrolled_count = session.registered_count
    else:
        workshop.enrolled_count -= spots_reserved
    return True
