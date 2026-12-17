from types import SimpleNamespace
from workshop_app.services.availability_service import restore_workshop_availability


def test_restore_open_spot():
    workshop = SimpleNamespace(enrolled_count=5)
    assert restore_workshop_availability(workshop, 1) is True
    assert workshop.enrolled_count == 4


def test_restore_more_than_one():
    workshop = SimpleNamespace(enrolled_count=5)
    assert restore_workshop_availability(workshop, 3) is True
    assert workshop.enrolled_count == 2


def test_restore_more_than_enrolled():
    workshop = SimpleNamespace(enrolled_count=2)
    assert restore_workshop_availability(workshop, 5) is False
    assert workshop.enrolled_count == 2


def test_restore_not_a_number():
    workshop = SimpleNamespace(enrolled_count=5)
    assert restore_workshop_availability(workshop, "abc") is False
    assert workshop.enrolled_count == 5


def test_restore_zero():
    workshop = SimpleNamespace(enrolled_count=5)
    assert restore_workshop_availability(workshop, 0) is False
    assert workshop.enrolled_count == 5


def test_restore_negative():
    workshop = SimpleNamespace(enrolled_count=5)
    assert restore_workshop_availability(workshop, -2) is False
    assert workshop.enrolled_count == 5


def test_restore_float():
    workshop = SimpleNamespace(enrolled_count=5)
    assert restore_workshop_availability(workshop, 1.5) is False
    assert workshop.enrolled_count == 5


def test_restore_boolean():
    workshop = SimpleNamespace(enrolled_count=5)
    assert restore_workshop_availability(workshop, True) is False
    assert workshop.enrolled_count == 5
