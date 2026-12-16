from datetime import datetime, timedelta
from types import SimpleNamespace
from workshop_app.models.workshop import Workshop
from workshop_app.models.session import Session
from workshop_app.services.enrollment_service import (
    get_workshop_enrollment,
    get_enrolled_participants
)

def test_workshop_enrollment():
    workshop = Workshop(1, "Painting", "Art", 25.0, "Painting class")
    session = Session(1, workshop, datetime.now() + timedelta(days=1), 10)
    session.registered_count = 4

    enrollment = get_workshop_enrollment([session])

    assert enrollment[0]["workshop"] == "Painting"
    assert enrollment[0]["registered"] == 4
    assert enrollment[0]["available"] == 6
    assert enrollment[0]["full"] == False

def test_full_workshop():
    workshop = Workshop(1, "Painting", "Art", 25.0, "Painting class")
    session = Session(1, workshop, datetime.now() + timedelta(days=1), 10)
    session.registered_count = 10

    enrollment = get_workshop_enrollment([session])

    assert enrollment[0]["available"] == 0
    assert enrollment[0]["full"] == True

def test_past_workshop():
    workshop = Workshop(1, "Painting", "Art", 25.0, "Painting class")
    session = Session(1, workshop, datetime.now() - timedelta(days=1), 10)

    assert get_workshop_enrollment([session]) == []

def test_enrolled_participants():
    registrations = [
        SimpleNamespace(workshop_id=1, customer_name="Alice", registration_status="confirmed"),
        SimpleNamespace(workshop_id=1, customer_name="Bob", registration_status="canceled"),
        SimpleNamespace(workshop_id=2, customer_name="Sarah", registration_status="confirmed")
    ]

    assert get_enrolled_participants(registrations, 1) == ["Alice"]