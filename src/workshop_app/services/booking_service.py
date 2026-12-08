from workshop_app.models.workshop import Workshop


def build_checkout_summary(workshop: Workshop, quantity: int = 1) -> dict[str, object]:
    """Calculate simulated checkout summary without collecting real payment card info."""
    if quantity <= 0:
        raise ValueError("Quantity must be at least 1.")

    unit_price = round(float(workshop.price), 2)
    total_due = round(unit_price * quantity, 2)

    return {
        "workshop_id": workshop.workshop_id,
        "workshop_name": workshop.title,
        "unit_price": unit_price,
        "quantity": quantity,
        "total_amount_due": total_due,
        "payment_mode": "SIMULATED_NO_CARD_REQUIRED",
    }


def process_simulated_payment(
    workshop: Workshop,
    action: str,
    quantity: int = 1,
) -> dict[str, object]:
    """Confirm or cancel a simulated payment."""
    summary = build_checkout_summary(workshop, quantity=quantity)
    normalized_action = action.strip().lower()

    if normalized_action == "confirm":
        return {
            "status": "confirmed",
            "paid": True,
            "summary": summary,
            "message": f"Simulated payment confirmed for {summary['workshop_name']} (${summary['total_amount_due']:.2f}).",
        }

    if normalized_action == "cancel":
        return {
            "status": "canceled",
            "paid": False,
            "summary": summary,
            "message": f"Simulated payment canceled for {summary['workshop_name']}.",
        }

    raise ValueError("Action must be 'confirm' or 'cancel'.")
