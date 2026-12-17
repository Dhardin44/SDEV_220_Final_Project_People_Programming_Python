from workshop_app.models.registration import Registration
from workshop_app.models.workshop import Workshop
from workshop_app.services.booking_service import generate_email_confirmation
from workshop_app.ui.registration_tab import format_email_confirmation_display


def test_generates_simulated_email_with_all_details_and_saves_file(tmp_path):
    ws = Workshop(
        workshop_id=4,
        title="Stained Glass Basics",
        category="Glass Art",
        price=110.0,
        description="Copper foil method.",
    )
    ws.store_materials = ["Glass cutter", "Soldering iron"]
    ws.customer_materials = ["Safety glasses", "Non-slip shoes"]
    ws.instructor_name = "Clara Vance"
    ws.instructor_email = "clara@example.com"

    reg = Registration(
        registration_id="REG-55667788",
        workshop_id=4,
        workshop_title="Stained Glass Basics",
        customer_name="Andrew Seabolt",
        customer_email="andrew@example.com",
        customer_phone="555-888-9999",
        payment_amount=110.0,
        payment_date="2026-11-30",
        transaction_id="TXN-11223344",
        payment_status="paid",
        registration_status="confirmed",
        spots_reserved=1,
    )

    email_file = tmp_path / "confirmation_email.txt"
    result = generate_email_confirmation(reg, ws, save_path=email_file)
    display_text = format_email_confirmation_display(reg, ws)

    assert result["simulated"] is True
    assert result["recipient"] == "andrew@example.com"
    assert email_file.exists()

    saved_content = email_file.read_text(encoding="utf-8")
    for expected in [
        "Andrew Seabolt",
        "andrew@example.com",
        "Stained Glass Basics",
        "Clara Vance",
        "clara@example.com",
        "$110.00",
        "paid",
        "Glass cutter, Soldering iron",
        "Safety glasses, Non-slip shoes",
        "REG-55667788",
    ]:
        assert expected in saved_content
        assert expected in display_text
