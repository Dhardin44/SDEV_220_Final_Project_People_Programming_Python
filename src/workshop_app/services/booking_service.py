from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any

from workshop_app.models.registration import Registration
from workshop_app.models.workshop import Workshop


def generate_email_confirmation(
    registration: Registration,
    workshop: Workshop,
    save_path: str | Path | None = None,
) -> dict[str, Any]:
    """Generate a simulated confirmation email and optionally save it to disk."""
    store_materials = getattr(workshop, "store_materials", None) or []
    customer_materials = getattr(workshop, "customer_materials", None) or []
    instructor_name = getattr(workshop, "instructor_name", "") or "TBD"
    instructor_email = getattr(workshop, "instructor_email", "") or "N/A"

    supplied_str = ", ".join(store_materials) if store_materials else "None"
    bring_str = ", ".join(customer_materials) if customer_materials else "None"

    subject = f"Workshop Registration Confirmation ({registration.registration_id}) - {workshop.title}"
    body = (
        f"To: {registration.customer_email}\n"
        f"Subject: {subject}\n"
        f"Generated (UTC): {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')}\n"
        "Delivery Mode: SIMULATED (no external email sent)\n"
        "\n"
        f"Hello {registration.customer_name},\n"
        "\n"
        "Your workshop registration is confirmed. Here are your booking details:\n"
        f"- Registration ID: {registration.registration_id}\n"
        f"- Transaction ID: {registration.transaction_id}\n"
        f"- Customer Name: {registration.customer_name}\n"
        f"- Customer Email: {registration.customer_email}\n"
        f"- Customer Phone: {registration.customer_phone}\n"
        f"- Workshop: {workshop.title} (ID: {workshop.workshop_id})\n"
        f"- Category: {workshop.category}\n"
        f"- Instructor: {instructor_name} ({instructor_email})\n"
        f"- Spots Reserved: {registration.spots_reserved}\n"
        f"- Payment Amount: ${registration.payment_amount:.2f}\n"
        f"- Payment Status: {registration.payment_status}\n"
        f"- Payment Date: {registration.payment_date}\n"
        f"- Materials Supplied (Store): {supplied_str}\n"
        f"- Materials to Bring (Customer): {bring_str}\n"
    )

    saved_to: str | None = None
    if save_path is not None:
        out_path = Path(save_path)
        if out_path.suffix.lower() == ".json":
            payload = {
                "recipient": registration.customer_email,
                "subject": subject,
                "body": body,
            }
            out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        else:
            out_path.write_text(body, encoding="utf-8")
        saved_to = str(out_path)

    return {
        "recipient": registration.customer_email,
        "subject": subject,
        "body": body,
        "saved_to": saved_to,
        "simulated": True,
    }
