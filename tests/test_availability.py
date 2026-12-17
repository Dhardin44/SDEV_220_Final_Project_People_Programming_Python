from __future__ import annotations

from workshop_app.models.workshop import Workshop


def test_workshop_has_spaces_available():
    workshop = Workshop(
        workshop_id=1,
        title="Pottery Basics",
        category="Pottery",
        price=45.00,
        description="Learn the basics of pottery",
        capacity=10,
        enrolled_count=3
    )

    assert workshop.remaining_spaces() == 7
    assert workshop.has_available_spaces() is True


def test_workshop_is_full():
    workshop = Workshop(
        workshop_id=2,
        title="Painting 101",
        category="Painting",
        price=30.00,
        description="Intro to painting",
        capacity=5,
        enrolled_count=5
    )

    assert workshop.remaining_spaces() == 0
    assert workshop.has_available_spaces() is False


def test_workshop_has_no_capacity_limit():
    workshop = Workshop(
        workshop_id=3,
        title="Open Craft Night",
        category="General",
        price=20.00,
        description="Casual craft session",
        capacity=None,
        enrolled_count=12
    )

    assert workshop.remaining_spaces() is None
    assert workshop.has_available_spaces() is True
