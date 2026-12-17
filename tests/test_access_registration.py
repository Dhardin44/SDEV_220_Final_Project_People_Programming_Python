from __future__ import annotations

from workshop_app.models.workshop import Workshop
from workshop_app.ui.browse_tab import select_workshop_for_registration


def test_select_workshop_with_available_spaces():
    w1 = Workshop(
        workshop_id=1,
        title="Pottery Basics",
        category="Ceramics",
        price=60.0,
        description="Wheel throwing fundamentals.",
        capacity=10,
        enrolled_count=4,
    )
    w2 = Workshop(
        workshop_id=2,
        title="Candle Making",
        category="Crafts",
        price=35.0,
        description="Soy wax pouring and scent blending.",
        capacity=8,
        enrolled_count=8,
    )

    result = select_workshop_for_registration([w1, w2], workshop_id=1)
    assert result["selected_workshop"] is w1
    assert result["can_register"] is True
    assert result["registration_label"] == "Register for Workshop"


def test_select_workshop_when_full_has_no_registration_option():
    w1 = Workshop(
        workshop_id=1,
        title="Pottery Basics",
        category="Ceramics",
        price=60.0,
        description="Wheel throwing fundamentals.",
        capacity=10,
        enrolled_count=4,
    )
    w2 = Workshop(
        workshop_id=2,
        title="Candle Making",
        category="Crafts",
        price=35.0,
        description="Soy wax pouring and scent blending.",
        capacity=8,
        enrolled_count=8,
    )

    result = select_workshop_for_registration([w1, w2], workshop_id=2)
    assert result["selected_workshop"] is w2
    assert result["can_register"] is False
    assert result["registration_label"] is None
