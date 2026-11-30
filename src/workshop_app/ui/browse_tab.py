from workshop_app.models.workshop import Workshop


def format_browse_details(workshop: Workshop) -> str:
    """Return formatted materials and instructor info for browse view."""
    header = f"{workshop.title} ({workshop.category}) - ${workshop.price:.2f}"
    return f"{header}\n{workshop.format_materials_and_instructor()}"


def select_workshop_for_registration(workshops: list[Workshop], workshop_id: int) -> dict[str, object]:
    """Select a workshop by ID and determine whether registration is available."""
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
