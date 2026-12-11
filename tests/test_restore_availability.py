from types import SimpleNamespace
from workshop_app.services.availability_service import restore_workshop_availability


def make_workshop(enrolled_count):
    return SimpleNamespace(enrolled_count=enrolled_count)


def test_restore_one_spot():
    workshop = make_workshop(5)

    assert restore_workshop_availability(workshop, 1)
    assert workshop.enrolled_count == 4


def test_restore_several_spots():
    workshop = make_workshop(5)

    assert restore_workshop_availability(workshop, 3)
    assert workshop.enrolled_count == 2


def test_restore_all_spots():
    workshop = make_workshop(5)

    assert restore_workshop_availability(workshop, 5)
    assert workshop.enrolled_count == 0


def test_restore_too_many_spots():
    workshop = make_workshop(2)

    assert not restore_workshop_availability(workshop, 3)
    assert workshop.enrolled_count == 2


def test_restore_zero_or_negative():
    workshop = make_workshop(5)

    assert not restore_workshop_availability(workshop, 0)
    assert not restore_workshop_availability(workshop, -2)
    assert workshop.enrolled_count == 5


def test_restore_not_a_number():
    workshop = make_workshop(5)

    assert not restore_workshop_availability(workshop, "abc")
    assert not restore_workshop_availability(workshop, None)
    assert restore_workshop_availability(workshop, "2")
    assert workshop.enrolled_count == 3


def test_restore_decimal_number():
    workshop = make_workshop(5)

    assert not restore_workshop_availability(workshop, 2.5)
    assert not restore_workshop_availability(workshop, 2.0)
    assert not restore_workshop_availability(workshop, "2.5")
    assert workshop.enrolled_count == 5


def test_restore_boolean():
    workshop = make_workshop(5)

    assert not restore_workshop_availability(workshop, True)
    assert not restore_workshop_availability(workshop, False)
    assert workshop.enrolled_count == 5
