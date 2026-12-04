#Display Workshop Details

def display_available_workshops(sessions):
    print("Available Workshops:")
    print("---------------------")
    
    for session in sessions:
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
    