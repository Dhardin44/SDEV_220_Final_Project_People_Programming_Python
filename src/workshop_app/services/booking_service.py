from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any
from uuid import uuid4

from workshop_app.models.registration import Registration
from workshop_app.models.workshop import Workshop


SAVED_REGISTRATIONS: list[Registration] = []


def verify_workshop_availability(workshop: Workshop | None, requested_spots: int = 1, session=None) -> dict[str, object]:
    """Verify remaining spaces before registration & block full/canceled workshops."""
    if workshop is None:
        return {"available": False, "remaining_spaces": 0, "reason": "Workshop not found."}

    canceled = getattr(workshop, "is_canceled", False) or bool(getattr(session, "is_canceled", False))
    if canceled:
        return {"available": False, "remaining_spaces": 0, "reason": "Workshop has been canceled."}

    if requested_spots <= 0:
        rem = session.available_spaces if session is not None else (workshop.remaining_spaces() or 0)
        return {"available": False, "remaining_spaces": rem, "reason": "Requested spot count must be positive."}

    rem = session.available_spaces if session is not None else workshop.remaining_spaces()
    if rem is None:
        return {"available": True, "remaining_spaces": None, "reason": "Spaces available."}

    if rem < requested_spots:
        return {
            "available": False,
            "remaining_spaces": rem,
            "reason": "Workshop is full or has fewer spaces remaining than requested.",
        }
    return {"available": True, "remaining_spaces": rem, "reason": f"{rem} space(s) available."}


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


def process_simulated_payment(workshop: Workshop, action: str, quantity: int = 1) -> dict[str, object]:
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


def save_registration_and_payment(
    workshop: Workshop,
    customer_name: str,
    customer_email: str,
    customer_phone: str,
    payment_amount: float,
    payment_status: str = "confirmed",
    spots_reserved: int = 1,
    storage_path: str | Path | None = None,
    store: list[Registration] | None = None,
    session=None,
) -> dict[str, object]:
    """Save registration and payment details after successful simulated payment and update workshop spaces."""
    if payment_status.strip().lower() not in {"confirmed", "paid", "completed"}:
        return {
            "saved": False,
            "error": "Registration can only be confirmed after a successful simulated payment.",
            "registration": None,
        }

    canceled = getattr(workshop, "is_canceled", False) or bool(getattr(session, "is_canceled", False))
    if canceled:
        return {"saved": False, "error": "Cannot register for a canceled workshop.", "registration": None}

    if spots_reserved <= 0:
        return {"saved": False, "error": "Spots reserved must be at least 1.", "registration": None}

    rem = session.available_spaces if session is not None else workshop.remaining_spaces()
    if rem is not None and rem < spots_reserved:
        return {"saved": False, "error": "Not enough remaining workshop spaces.", "registration": None}

    registration_id = f"REG-{uuid4().hex[:8].upper()}"
    transaction_id = f"TXN-{uuid4().hex[:10].upper()}"
    payment_date = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    record = Registration(
        registration_id=registration_id,
        workshop_id=workshop.workshop_id,
        workshop_title=workshop.title,
        customer_name=customer_name.strip(),
        customer_email=customer_email.strip(),
        customer_phone=customer_phone.strip(),
        payment_amount=round(float(payment_amount), 2),
        payment_date=payment_date,
        transaction_id=transaction_id,
        payment_status="paid",
        registration_status="confirmed",
        spots_reserved=spots_reserved,
        session_id=getattr(session, "session_id", None),
    )

    # Keep session (UI source of truth) and workshop counts in sync.
    if session is not None:
        session.registered_count += spots_reserved
        workshop.enrolled_count = session.registered_count
        remaining = session.available_spaces
    else:
        workshop.enrolled_count += spots_reserved
        remaining = workshop.remaining_spaces()

    target_store = store if store is not None else SAVED_REGISTRATIONS
    target_store.append(record)

    if storage_path is not None:
        out_path = Path(storage_path)
        existing: list[dict[str, object]] = []
        if out_path.exists():
            existing = json.loads(out_path.read_text(encoding="utf-8"))
        existing.append(record.to_dict())
        out_path.write_text(json.dumps(existing, indent=2), encoding="utf-8")

    return {"saved": True, "registration": record, "remaining_spaces": remaining}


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
            payload = {"recipient": registration.customer_email, "subject": subject, "body": body}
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


def cancel_registration(registration: Registration) -> bool:
    """Cancel an active/confirmed registration. Returns False if not cancelable."""
    if registration.registration_status.lower() != "confirmed":
        return False
    registration.registration_status = "canceled"
    return True
