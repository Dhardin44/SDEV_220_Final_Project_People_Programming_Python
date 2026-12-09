from types import SimpleNamespace
from workshop_app.services.booking_service import cancel_registration

from workshop_app.ui.registration_tab import confirm_cancellation

def test_cancel_registration():
    registration = SimpleNamespace(registration_status="confirmed")

    assert cancel_registration(registration)
    assert registration.registration_status == "canceled"

def test_duplicate_cancellation():
    registration = SimpleNamespace(registration_status="confirmed")

    assert cancel_registration(registration)
    assert not cancel_registration(registration)
    assert registration.registration_status == "canceled"

def test_confirm_cancellation(monkeypatch):
    registration = SimpleNamespace(registration_status="confirmed")

    monkeypatch.setattr("tkinter.messagebox.askyesno", lambda *args: True)

    assert confirm_cancellation(registration)
    assert registration.registration_status == "canceled"

def test_decline_cancellation(monkeypatch):
    registration = SimpleNamespace(registration_status="confirmed")

    monkeypatch.setattr("tkinter.messagebox.askyesno", lambda *args: False)

    assert not confirm_cancellation(registration)
    assert registration.registration_status == "confirmed"