from workshop_app.models.workshop import Workshop


def collect_and_validate_registration(
    workshops: list[Workshop],
    workshop_id: int | None,
    customer_name: str,
    email: str,
    phone: str,
) -> dict[str, object]:
    """Select an available workshop and collect/validate customer registration info."""
    errors: list[str] = []

    selected = next((w for w in workshops if w.workshop_id == workshop_id), None)
    if selected is None:
        errors.append("Please select a valid workshop.")
    elif not selected.has_available_spaces():
        errors.append("Selected workshop has no available spaces.")

    clean_name = customer_name.strip()
    clean_email = email.strip()
    clean_phone = phone.strip()

    if not clean_name:
        errors.append("Customer name is required.")
    if not clean_email or "@" not in clean_email:
        errors.append("Valid email address is required.")
    digits_only = "".join(ch for ch in clean_phone if ch.isdigit())
    if len(digits_only) < 7:
        errors.append("Valid phone number is required.")

    if errors:
        return {
            "is_valid": False,
            "errors": errors,
            "registration_data": None,
        }

    return {
        "is_valid": True,
        "errors": [],
        "registration_data": {
            "workshop_id": selected.workshop_id,
            "workshop_title": selected.title,
            "customer_name": clean_name,
            "email": clean_email,
            "phone": clean_phone,
        },
    }
