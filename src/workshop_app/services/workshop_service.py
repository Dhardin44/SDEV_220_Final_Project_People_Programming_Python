def display_available_workshops(sessions):
    #Prints upcoming workshop sessions with open seats
    print("Available Workshops:")
    print("---------------------")
    
    for session in sessions:
        #Shows sessions that haven't started and still have open seats
        if session.is_upcoming and not session.is_fully_booked:
            workshop = session.workshop
            print(f"\nWorkshop ID: {workshop.workshop_id}")
            print(f"Title: {workshop.title}")
            print(f"Category: {workshop.category}")
            print(f"Price: ${workshop.price:.2f}")
            print(f"Description: {workshop.description}")
            print(f"Session ID: {session.session_id}")
            print(f"Date and Time: {session.start_time}")
            print(f"Available Spots: {session.available_spaces}")
            print("---------------------")

def get_available_sessions(sessions):
    #Returns workshow sessions that are upcoming
    return[
        session
        for session in sessions
        if session.is_upcoming
        and not session.is_fully_booked
        and not session.is_canceled
    ]
    