from workshop_app.models.workshop import Workshop

def format_browse_details(workshop: Workshop) -> str:
    """Return formatted materials and instructor info for browse view."""
    header = f"{workshop.title} ({workshop.category}) - ${workshop.price:.2f}"
    return f"{header}\n{workshop.format_materials_and_instructor()}"
