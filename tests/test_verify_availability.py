from __future__ import annotations

from workshop_app.models.workshop import Workshop
from workshop_app.services.booking_service import verify_workshop_availability


def test_available_workshop_reports_remaining_spaces():
    ws = Workshop(1, "Welding 101", "Metalwork", 90.0, "MIG basics", capacity=6, enrolled_count=2)
    result = verify_workshop_availability(ws, requested_spots=1)

    assert result["available"] is True
    assert result["remaining_spaces"] == 4


def test_prevents_registration_when_full_or_canceled():
    full_ws = Workshop(2, "Full Class", "Art", 50.0, "Sold out", capacity=4, enrolled_count=4)
    canceled_ws = Workshop(3, "Canceled Class", "Art", 50.0, "Canceled", capacity=10, enrolled_count=1, is_canceled=True)

    full_res = verify_workshop_availability(full_ws)
    canceled_res = verify_workshop_availability(canceled_ws)

    assert full_res["available"] is False
    assert full_res["remaining_spaces"] == 0
    assert canceled_res["available"] is False
    assert canceled_res["remaining_spaces"] == 0
