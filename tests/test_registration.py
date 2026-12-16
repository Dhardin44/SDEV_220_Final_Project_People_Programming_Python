from datetime import datetime, timedelta

from workshop_app.models.session import Session
from workshop_app.models.workshop import Workshop
from workshop_app.services.workshop_service import get_available_sessions

#Tests to verify only upcoming workshop sessions with open seats are displayed
def test_only_open_upcoming_sessions_are_available():    
    now = datetime.now()
    tomorrow = now + timedelta(days=1)
    yesterday = now - timedelta(days=1)

    workshop = Workshop(1, "Pottery", "Ceramics", 45.00, "Make a bowl", experience_level = "Beginner", )

    open_session = Session(1, workshop, tomorrow, 5)
    full_session = Session(2, workshop, tomorrow, 5)
    full_session.registered_count = 5

    past_session = Session(3, workshop, yesterday, 5)
    canceled_session = Session(4, workshop, tomorrow, 5, is_canceled=True)

    sessions = [open_session, full_session, past_session, canceled_session]

    assert get_available_sessions(sessions) == [open_session]