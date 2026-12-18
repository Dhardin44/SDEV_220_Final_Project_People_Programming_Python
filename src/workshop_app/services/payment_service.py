from __future__ import annotations

from array import array


def get_transaction_status(registration) -> str:
    """Return "refunded", "canceled" or "paid" for a registration's transaction"""
    if registration.payment_status.strip().lower() == "refunded":
        return "refunded"

    if registration.registration_status.strip().lower() in ("canceled", "cancelled"):
        return "canceled"

    return registration.payment_status.strip().lower()


def get_receipt(registration) -> dict[str, object]:
    """Collect the details shown on a simulated receipt"""
    return {
        "customer_name": registration.customer_name,
        "workshop_title": registration.workshop_title,
        "payment_amount": registration.payment_amount,
        "payment_date": registration.payment_date,
        "transaction_id": registration.transaction_id,
        "status": get_transaction_status(registration),
    }


def get_all_receipts(registrations) -> list[dict[str, object]]:
    receipts = []
    for registration in registrations:
        receipts.append(get_receipt(registration))
    return receipts


def get_total_completed_payments(registrations) -> float:
    """Add up payments that were completed and have not been refunded"""
    amounts = array("f")  # array collection used for payment totals
    for registration in registrations:
        if registration.payment_status.strip().lower() == "paid":
            amounts.append(float(registration.payment_amount))
    return round(float(sum(amounts)), 2)


def get_payment_rows(registrations) -> list[tuple]:
    """Build one table row of text for each registration"""
    rows: list[tuple] = []
    for receipt in get_all_receipts(registrations):
        rows.append(
            (
                receipt["customer_name"],
                receipt["workshop_title"],
                f"${receipt['payment_amount']:.2f}",
                receipt["payment_date"],
                receipt["transaction_id"],
                receipt["status"].capitalize(),
            )
        )
    return rows


def get_receipt_lines(registration) -> list[str]:
    """Build the lines of text shown on one receipt"""
    receipt = get_receipt(registration)
    return [
        f"Customer: {receipt['customer_name']}",
        f"Workshop: {receipt['workshop_title']}",
        f"Amount: ${receipt['payment_amount']:.2f}",
        f"Date: {receipt['payment_date']}",
        f"Transaction ID: {receipt['transaction_id']}",
        f"Status: {receipt['status'].capitalize()}",
    ]
