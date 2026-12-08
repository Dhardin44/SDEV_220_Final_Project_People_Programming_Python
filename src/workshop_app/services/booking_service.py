from datetime import datetime, timezone
import json
from pathlib import Path
from uuid import uuid4

from workshop_app.models.registration import Registration
from workshop_app.models.workshop import Workshop


SAVED_REGISTRATIONS: list[Registration] = []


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
) -> dict[str, object]:
    """Save registration and payment details after successful simulated payment and update workshop spaces."""
    if payment_status.strip().lower() not in {"confirmed", "paid", "completed"}:
        return {
            "saved": False,
            "error": "Registration can only be confirmed after a successful simulated payment.",
            "registration": None,
        }

    if workshop.is_canceled:
        return {
            "saved": False,
            "error": "Cannot register for a canceled workshop.",
            "registration": None,
        }

    if spots_reserved <= 0:
        return {
            "saved": False,
            "error": "Spots reserved must be at least 1.",
            "registration": None,
        }

    rem = workshop.remaining_spaces()
    if rem is not None and rem < spots_reserved:
        return {
            "saved": False,
            "error": "Not enough remaining workshop spaces.",
            "registration": None,
        }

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
    )

    workshop.enrolled_count += spots_reserved

    target_store = store if store is not None else SAVED_REGISTRATIONS
    target_store.append(record)

    if storage_path is not None:
        path = Path(storage_path)
        existing: list[dict[str, object]] = []
        if path.exists():
            existing = json.loads(path.read_text(encoding="utf-8"))
        existing.append(record.to_dict())
        path.write_text(json.dumps(existing, indent=2), encoding="utf-8")

    return {
        "saved": True,
        "registration": record,
        "remaining_spaces": workshop.remaining_spaces(),
    }
