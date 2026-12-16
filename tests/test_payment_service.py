from types import SimpleNamespace
from workshop_app.services.payment_service import (
    get_transaction_status,
    get_receipt,
    get_all_receipts,
    get_total_completed_payments,
    get_payment_rows,
    get_receipt_lines,
)


def make_registration(
    payment_amount=80.0, payment_status="paid", registration_status="confirmed"
):
    return SimpleNamespace(
        customer_name="Jane Doe",
        workshop_title="Screen Printing",
        payment_amount=payment_amount,
        payment_date="2026-12-01",
        transaction_id="TXN-ABC123",
        payment_status=payment_status,
        registration_status=registration_status,
    )


def test_status_paid():
    assert get_transaction_status(make_registration()) == "paid"


def test_status_canceled():
    registration = make_registration(registration_status="canceled")

    assert get_transaction_status(registration) == "canceled"


def test_status_cancelled_spelling():
    registration = make_registration(registration_status="cancelled")

    assert get_transaction_status(registration) == "canceled"


def test_status_refunded():
    registration = make_registration(payment_status="refunded")

    assert get_transaction_status(registration) == "refunded"


def test_status_refunded_wins_over_canceled():
    registration = make_registration(
        payment_status="refunded", registration_status="canceled"
    )

    assert get_transaction_status(registration) == "refunded"


def test_receipt_has_all_details():
    receipt = get_receipt(make_registration())

    assert receipt["customer_name"] == "Jane Doe"
    assert receipt["workshop_title"] == "Screen Printing"
    assert receipt["payment_amount"] == 80.0
    assert receipt["payment_date"] == "2026-12-01"
    assert receipt["transaction_id"] == "TXN-ABC123"
    assert receipt["status"] == "paid"


def test_all_receipts():
    registrations = [
        make_registration(),
        make_registration(registration_status="canceled"),
        make_registration(payment_status="refunded"),
    ]

    receipts = get_all_receipts(registrations)

    assert len(receipts) == 3
    assert [r["status"] for r in receipts] == ["paid", "canceled", "refunded"]


def test_all_receipts_empty():
    assert get_all_receipts([]) == []


def test_total_skips_refunded():
    registrations = [
        make_registration(payment_amount=80.0),
        make_registration(payment_amount=65.0, payment_status="refunded"),
        make_registration(payment_amount=20.0),
    ]

    assert get_total_completed_payments(registrations) == 100.0


def test_total_keeps_canceled_without_refund():
    registrations = [
        make_registration(payment_amount=80.0, registration_status="canceled"),
    ]

    assert get_total_completed_payments(registrations) == 80.0


def test_total_rounds_to_cents():
    registrations = [
        make_registration(payment_amount=10.1),
        make_registration(payment_amount=20.2),
    ]

    assert get_total_completed_payments(registrations) == 30.3


def test_total_empty():
    assert get_total_completed_payments([]) == 0.0


def test_payment_rows():
    rows = get_payment_rows([make_registration()])

    assert rows == [
        (
            "Jane Doe",
            "Screen Printing",
            "$80.00",
            "2026-12-01",
            "TXN-ABC123",
            "Paid",
        )
    ]


def test_payment_rows_show_status():
    registrations = [
        make_registration(),
        make_registration(registration_status="canceled"),
        make_registration(payment_status="refunded"),
    ]

    statuses = [row[5] for row in get_payment_rows(registrations)]

    assert statuses == ["Paid", "Canceled", "Refunded"]


def test_payment_rows_empty():
    assert get_payment_rows([]) == []


def test_receipt_lines():
    lines = get_receipt_lines(make_registration())

    assert lines == [
        "Customer: Jane Doe",
        "Workshop: Screen Printing",
        "Amount: $80.00",
        "Date: 2026-12-01",
        "Transaction ID: TXN-ABC123",
        "Status: Paid",
    ]