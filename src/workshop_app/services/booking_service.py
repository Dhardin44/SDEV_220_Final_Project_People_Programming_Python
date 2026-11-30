from workshop_app.models.registration import Registration


def generate_registration_confirmation(registration: Registration) -> dict[str, object]:
    """Build a registration confirmation payload and simulated receipt."""
    success_message = (
        f"Registration confirmed for {registration.customer_name} "
        f"({registration.workshop_title})."
    )
    receipt_lines = [
        "=== Simulated Registration Receipt ===",
        f"Confirmation Status: {registration.registration_status.upper()}",
        f"Registration ID: {registration.registration_id}",
        f"Transaction ID: {registration.transaction_id}",
        f"Workshop: {registration.workshop_title} (ID: {registration.workshop_id})",
        f"Spots Reserved: {registration.spots_reserved}",
        f"Amount Paid: ${registration.payment_amount:.2f} ({registration.payment_status})",
        f"Payment Date: {registration.payment_date}",
    ]
    receipt_text = "\n".join(receipt_lines)

    return {
        "success_message": success_message,
        "registration_id": registration.registration_id,
        "workshop_id": registration.workshop_id,
        "workshop_title": registration.workshop_title,
        "receipt_text": receipt_text,
    }
