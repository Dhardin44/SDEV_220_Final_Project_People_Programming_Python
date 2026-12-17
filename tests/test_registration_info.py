from __future__ import annotations

from workshop_app.models.workshop import Workshop
from workshop_app.ui.registration_tab import collect_and_validate_registration


def test_collect_valid_registration_for_available_workshop():
    open_ws = Workshop(1, "Intro to Python", "Coding", 50.0, "Basics", capacity=10, enrolled_count=3)
    full_ws = Workshop(2, "Sold Out Class", "Art", 40.0, "Full", capacity=5, enrolled_count=5)

    result = collect_and_validate_registration(
        workshops=[open_ws, full_ws],
        workshop_id=1,
        customer_name="Linus Torvalds",
        email="torvalds@example.com",
        phone="555-123-4567",
    )

    assert result["is_valid"] is True
    assert result["errors"] == []
    assert result["registration_data"] == {
        "workshop_id": 1,
        "workshop_title": "Intro to Python",
        "customer_name": "Linus Torvalds",
        "email": "torvalds@example.com",
        "phone": "555-123-4567",
    }


def test_reject_full_workshop_and_missing_required_fields():
    full_ws = Workshop(2, "Sold Out Class", "Art", 40.0, "Full", capacity=5, enrolled_count=5)

    result = collect_and_validate_registration(
        workshops=[full_ws],
        workshop_id=2,
        customer_name="   ",
        email="not-an-email",
        phone="12",
    )

    assert result["is_valid"] is False
    assert result["registration_data"] is None
    assert len(result["errors"]) >= 3
