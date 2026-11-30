from workshop_app.models.workshop import Workshop

def verify_workshop_availability(workshop: Workshop | None, requested_spots: int = 1) -> dict[str, object]:
    """Verify remaining spaces before registration & block full/canceled workshops"""
    if workshop is None:
        return {
            "available": False,
            "remaining_spaces": 0,
            "reason": "Workshop not found.",
        }

    if workshop.is_canceled:
        return {
            "available": False,
            "remaining_spaces": 0,
            "reason": "Workshop has been canceled.",
        }

    if requested_spots <= 0:
        return {
            "available": False,
            "remaining_spaces": workshop.remaining_spaces() or 0,
            "reason": "Requested spot count must be positive.",
        }

    rem = workshop.remaining_spaces()
    if rem is None:
        return {
            "available": True,
            "remaining_spaces": None,
            "reason": "Spaces available.",
        }

    if rem < requested_spots:
        return {
            "available": False,
            "remaining_spaces": rem,
            "reason": "Workshop is full or has fewer spaces remaining than requested.",
        }
    return {
        "available": True,
        "remaining_spaces": rem, 
        "reason": f"{rem} space(s) available.",
    }
