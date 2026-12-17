from datetime import datetime, timedelta
from types import SimpleNamespace
from workshop_app.models.workshop import Workshop
from workshop_app.models.session import Session
from workshop_app.services.instructor_service import get_assigned_workshops, get_registered_participants


def test_assigned_workshops():
    workshop = Workshop(1, "Pottery", "Crafts", 45.00, "Pottery class")
    workshop.instructor_email = "sarah@example.com"
    session = Session(1, workshop, datetime.now() + timedelta(days=1), 10)
    assert get_assigned_workshops([session], "sarah@example.com") == [session]


def test_no_assigned_workshops():
    workshop = Workshop(1, "Pottery", "Crafts", 45.00, "Pottery class")
    workshop.instructor_email = "sarah@example.com"
    session = Session(1, workshop, datetime.now() + timedelta(days=1), 10)
    assert get_assigned_workshops([session], "michael@example.com") == []


def test_registered_participants():
    registration = SimpleNamespace(workshop_id=1, customer_name="John Doe", registration_status="confirmed")
    assert get_registered_participants([registration], 1) == ["John Doe"]
