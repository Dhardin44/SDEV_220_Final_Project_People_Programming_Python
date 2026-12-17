from __future__ import annotations

from workshop_app.models.workshop import Workshop
from workshop_app.services.booking_service import build_checkout_summary, process_simulated_payment
from workshop_app.ui.registration_tab import render_simulated_checkout_screen


def test_checkout_screen_displays_name_price_total_and_no_card_notice():
    ws = Workshop(1, "Leatherworking 101", "Crafts", 65.0, "Make a cardholder.")
    screen_text = render_simulated_checkout_screen(ws, quantity=2)

    assert "Leatherworking 101" in screen_text
    assert "Price: $65.00" in screen_text
    assert "Total Amount Due: $130.00" in screen_text
    assert "do not enter real payment card information" in screen_text.lower()
    assert "[Confirm Payment]" in screen_text
    assert "[Cancel Payment]" in screen_text


def test_confirm_and_cancel_simulated_payment():
    ws = Workshop(2, "Glass Blowing", "Art", 120.0, "Intro session.")

    summary = build_checkout_summary(ws, quantity=1)
    assert "card_number" not in summary

    confirmed = process_simulated_payment(ws, action="confirm", quantity=1)
    assert confirmed["status"] == "confirmed"
    assert confirmed["paid"] is True

    canceled = process_simulated_payment(ws, action="cancel", quantity=1)
    assert canceled["status"] == "canceled"
    assert canceled["paid"] is False
