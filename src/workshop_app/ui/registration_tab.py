from pathlib import Path
from workshop_app.models.registration import Registration
from workshop_app.models.workshop import Workshop
from workshop_app.services.booking_service import generate_email_confirmation


def format_email_confirmation_display(
    registration: Registration,
    workshop: Workshop,
    save_path: str | Path | None = None,
) -> str:
    """Return displayable simulated email confirmation text."""
    email_data = generate_email_confirmation(registration, workshop, save_path=save_path)
    return str(email_data["body"])
