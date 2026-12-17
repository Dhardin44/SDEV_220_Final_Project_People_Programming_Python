from __future__ import annotations

import json
from workshop_app.models.registration import Registration
from workshop_app.models.workshop import Workshop
from workshop_app.services.booking_service import save_registration_and_payment


def test_saves_registration_payment_and_updates_remaining_spaces(tmp_path):
    ws = Workshop(1, "Screen Printing", "Printmaking", 80.0, "Poster basics", capacity=5, enrolled_count=2)
    store: list[Registration] = []
    out_file = tmp_path / "registrations.json"

    res1 = save_registration_and_payment(
        workshop=ws,
        customer_name="Jane Doe",
        customer_email="jane@example.com",
        customer_phone="555-010-2222",
        payment_amount=80.0,
        payment_status="confirmed",
        spots_reserved=1,
        storage_path=out_file,
        store=store,
    )
    res2 = save_registration_and_payment(
        workshop=ws,
        customer_name="John Smith",
        customer_email="john@example.com",
        customer_phone="555-010-3333",
        payment_amount=80.0,
        payment_status="confirmed",
        spots_reserved=1,
        storage_path=out_file,
        store=store,
    )

    assert res1["saved"] is True
    assert res2["saved"] is True
    reg1 = res1["registration"]
    reg2 = res2["registration"]
    assert isinstance(reg1, Registration)
    assert isinstance(reg2, Registration)
    assert reg1.registration_id != reg2.registration_id
    assert reg1.transaction_id != reg2.transaction_id
    assert reg1.payment_amount == 80.0
    assert reg1.payment_date
    assert reg1.payment_status == "paid"
    assert reg1.registration_status == "confirmed"
    assert ws.enrolled_count == 4
    assert ws.remaining_spaces() == 1

    saved_json = json.loads(out_file.read_text(encoding="utf-8"))
    assert len(saved_json) == 2


def test_does_not_save_when_payment_not_confirmed():
    ws = Workshop(2, "Clay Sculpting", "Ceramics", 65.0, "Handbuilding", capacity=4, enrolled_count=1)
    store: list[Registration] = []

    res = save_registration_and_payment(
        workshop=ws,
        customer_name="Alex Taylor",
        customer_email="alex@example.com",
        customer_phone="555-019-9999",
        payment_amount=65.0,
        payment_status="canceled",
        store=store,
    )

    assert res["saved"] is False
    assert res["registration"] is None
    assert len(store) == 0
    assert ws.enrolled_count == 1
    assert ws.remaining_spaces() == 3
