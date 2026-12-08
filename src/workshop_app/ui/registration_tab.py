from workshop_app.models.registration import Registration
from workshop_app.services.booking_service import generate_registration_confirmation


def render_registration_confirmation(registration: Registration) -> str:
    """Render the confirmation banner and simulated receipt text."""
    confirmation = generate_registration_confirmation(registration)
    return f"{confirmation['success_message']}\n\n{confirmation['receipt_text']}"
