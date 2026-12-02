from datetime import datetime, timedelta
from workshop_app.models.session import Session


def make_session(max_capacity, registered_count):
    session = Session(1, None, datetime.now() + timedelta(days=1), max_capacity)
    session.registered_count = registered_count
    return session


def test_set_capacity_valid():
    session = make_session(10, 4)

    assert session.set_max_capacity(20)
    assert session.max_capacity == 20
    assert session.available_spaces == 16


def test_set_capacity_equal_to_registered():
    session = make_session(10, 4)

    assert session.set_max_capacity(4)
    assert session.is_fully_booked


def test_set_capacity_below_registered():
    session = make_session(10, 4)

    assert not session.set_max_capacity(3)
    assert session.max_capacity == 10


def test_set_capacity_zero_or_negative():
    session = make_session(10, 0)

    assert not session.set_max_capacity(0)
    assert not session.set_max_capacity(-5)
    assert session.max_capacity == 10


def test_set_capacity_not_a_number():
    session = make_session(10, 0)

    assert not session.set_max_capacity("abc")
    assert not session.set_max_capacity(None)
    assert session.set_max_capacity("15")
    assert session.max_capacity == 15