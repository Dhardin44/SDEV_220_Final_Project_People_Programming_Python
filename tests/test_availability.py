from datetime import datetime, timedelta
from workshop_app.models.workshop import Workshop
from workshop_app.models.session import Session

def test_available_spaces():
    workshop = Workshop(1, "Pottery", "Crafts", 45.00, "Pottery class")
    session = Session(1, workshop, datetime.now() + timedelta(days=1), 10)
    session.registered_count = 3

    assert session.available_spaces == 7

def test_fully_booked():
    workshop = Workshop(1, "Pottery", "Crafts", 45.00, "Pottery class")
    session = Session(1, workshop, datetime.now() + timedelta(days=1), 10)
    session.registered_count = 10

    assert session.available_spaces == 0
    assert session.is_fully_booked

def test_past_session():
    workshop = Workshop(1, "Pottery", "Crafts", 45.00, "Pottery class")
    session = Session(1, workshop, datetime.now() + timedelta(days=-1), 10)

    assert not session.is_upcoming
    