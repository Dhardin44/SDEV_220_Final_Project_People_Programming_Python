from types import SimpleNamespace
from workshop_app.services.registration_service import find_registration


def test_find_registration():
    registration = SimpleNamespace(registration_id="REG-123")
    registrations = [registration]

    assert find_registration(registrations, "REG-123") == registration


def test_registration_not_found():
    assert find_registration([], "REG-456") is None