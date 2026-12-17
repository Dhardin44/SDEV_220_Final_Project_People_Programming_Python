from __future__ import annotations

from workshop_app.models.registration import Registration
from workshop_app.services.booking_service import generate_registration_confirmation
from workshop_app.ui.registration_tab import render_registration_confirmation


def test_generates_confirmation_message_and_receipt_with_id_and_workshop():
    reg = Registration(
        registration_id="REG-1234ABCD",
        workshop_id=7,
        workshop_title="Intro to Blacksmithing",
        customer_name="Andrew Seabolt",
        customer_email="andrew@example.com",
        customer_phone="555-234-5678",
        payment_amount=95.0,
        payment_date="2026-11-30",
        transaction_id="TXN-9876ZYXW",
        payment_status="paid",
        registration_status="confirmed",
        spots_reserved=1,
    )

    payload = generate_registration_confirmation(reg)
    rendered = render_registration_confirmation(reg)

    assert "confirmed" in str(payload["success_message"]).lower()
    assert "REG-1234ABCD" in str(payload["receipt_text"])
    assert "Intro to Blacksmithing" in str(payload["receipt_text"])
    assert "Simulated Registration Receipt" in rendered
    assert "REG-1234ABCD" in rendered
    assert "Intro to Blacksmithing" in rendered
