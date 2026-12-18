from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from workshop_app.services.instructor_service import get_instructors
from workshop_app.ui.browse_tab import create_browse_tab
from workshop_app.ui.enrollment_tab import display_enrollment
from workshop_app.ui.find_registration import display_registration_search
from workshop_app.ui.instructor_tab import display_instructor_workshops
from workshop_app.ui.payments_tab import display_payments
from workshop_app.ui.registration_tab import display_registration_panel


def build_main_window(sessions, registrations):
    root = tk.Tk()
    root.title("Arts & Crafts Workshop Registration")
    root.geometry("1000x700")
    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True)

    create_browse_tab(notebook, lambda: sessions)

    reg_frame = ttk.Frame(notebook)
    notebook.add(reg_frame, text="Registrations")
    display_registration_panel(reg_frame, sessions, registrations)

    instructor_frame = ttk.Frame(notebook)
    notebook.add(instructor_frame, text="Instructors")
    display_instructor_workshops(instructor_frame, sessions, get_instructors(sessions), registrations)

    payments_frame = ttk.Frame(notebook)
    notebook.add(payments_frame, text="Payments")
    display_payments(payments_frame, registrations)

    enrollment_frame = ttk.Frame(notebook)
    notebook.add(enrollment_frame, text="Enrollment")
    display_enrollment(enrollment_frame, sessions, registrations)

    return root


def sample_data():
    from datetime import datetime, timedelta
    from workshop_app.models.workshop import Workshop
    from workshop_app.models.session import Session
    from workshop_app.models.registration import Registration

    now = datetime.now()
    pottery = Workshop(
        1, "Pottery Basics", "Ceramics", 45.0, "Learn hand-building and wheel basics to make a small bowl.",
        store_materials=["Clay", "Glazes", "Kiln firing"],
        customer_materials=["Apron", "Towel"],
        instructor_name="Jane Doe", instructor_email="jane.doe@example.com",
        capacity=10, enrolled_count=2,
        experience_level="Beginner", what_youll_make="A ceramic bowl",
        activities=["Wheel demo", "Hand-building", "Glazing"],
        supplies=["Apron", "Towel"],
    )
    watercolor = Workshop(
        2, "Watercolor Landscapes", "Painting", 35.0, "Paint a scenic landscape using watercolor techniques.",
        store_materials=["Watercolor paper", "Paints", "Brushes"],
        customer_materials=["Pencil", "Eraser"],
        instructor_name="Mike Ross", instructor_email="mike.ross@example.com",
        capacity=8, enrolled_count=7,
        experience_level="Beginner", what_youll_make="A landscape painting",
        activities=["Color mixing", "Brush techniques", "Final painting"],
        supplies=["Pencil", "Eraser"],
    )
    candles = Workshop(
        3, "Candle Making", "Crafts", 30.0, "Pour and scent your own soy candles.",
        store_materials=["Wax", "Wicks", "Jars", "Fragrance oils"],
        customer_materials=["Heat-safe container (optional)"],
        instructor_name="Sarah Lin", instructor_email="sarah.lin@example.com",
        capacity=6, enrolled_count=6,
        experience_level="All levels", what_youll_make="Two scented candles",
        activities=["Wax melting", "Scent blending", "Pouring"],
        supplies=["Optional container"],
    )
    glass = Workshop(
        4, "Stained Glass Basics", "Glass Art", 110.0, "Copper foil method for a small stained-glass panel.",
        store_materials=["Glass cutter", "Soldering iron", "Glass pieces"],
        customer_materials=["Safety glasses", "Closed-toe shoes"],
        instructor_name="Clara Vance", instructor_email="clara.vance@example.com",
        capacity=5, enrolled_count=0,
        experience_level="Intermediate", what_youll_make="A small stained-glass panel",
        activities=["Cutting", "Foiling", "Soldering"],
        supplies=["Safety glasses", "Closed-toe shoes"],
    )

    s1 = Session(1, pottery, now + timedelta(days=2, hours=2), 10, duration_minutes=90, location="Studio A")
    s1.registered_count = 2
    s2 = Session(2, watercolor, now + timedelta(days=5, hours=1), 8, duration_minutes=120, location="Studio B")
    s2.registered_count = 7
    s3 = Session(3, candles, now + timedelta(days=3, hours=3), 6, duration_minutes=75, location="Craft Room")
    s3.registered_count = 6
    s4 = Session(4, glass, now + timedelta(days=7), 5, is_canceled=True, duration_minutes=150, location="Glass Lab")
    s4.registered_count = 0

    registrations = [
        Registration("REG-1001", 1, "Pottery Basics", "Alex Smith", "alex@example.com", "555-111-2222", 45.0, now.strftime("%Y-%m-%d"), "TXN-1001", "paid", "confirmed", 1),
        Registration("REG-1002", 1, "Pottery Basics", "Morgan Lee", "morgan@example.com", "555-333-4444", 45.0, now.strftime("%Y-%m-%d"), "TXN-1002", "paid", "confirmed", 1),
        Registration("REG-2001", 2, "Watercolor Landscapes", "Jamie Rivera", "jamie@example.com", "555-555-6666", 35.0, now.strftime("%Y-%m-%d"), "TXN-2001", "paid", "confirmed", 1),
        Registration("REG-2002", 2, "Watercolor Landscapes", "Casey Kim", "casey@example.com", "555-777-8888", 35.0, now.strftime("%Y-%m-%d"), "TXN-2002", "paid", "confirmed", 1),
        Registration("REG-2003", 2, "Watercolor Landscapes", "Taylor Brooks", "taylor@example.com", "555-222-3333", 35.0, now.strftime("%Y-%m-%d"), "TXN-2003", "paid", "confirmed", 1),
        Registration("REG-2004", 2, "Watercolor Landscapes", "Jordan Patel", "jordan@example.com", "555-444-5555", 35.0, now.strftime("%Y-%m-%d"), "TXN-2004", "paid", "confirmed", 1),
        Registration("REG-2005", 2, "Watercolor Landscapes", "Sam Drew", "sam@example.com", "555-666-7777", 35.0, now.strftime("%Y-%m-%d"), "TXN-2005", "paid", "confirmed", 1),
        Registration("REG-2006", 2, "Watercolor Landscapes", "Riley Chen", "riley@example.com", "555-888-9999", 35.0, now.strftime("%Y-%m-%d"), "TXN-2006", "paid", "confirmed", 1),
        Registration("REG-2007", 2, "Watercolor Landscapes", "Avery Park", "avery@example.com", "555-101-2020", 35.0, now.strftime("%Y-%m-%d"), "TXN-2007", "paid", "confirmed", 1),
        Registration("REG-3001", 3, "Candle Making", "Chris Park", "chris@example.com", "555-121-3434", 30.0, now.strftime("%Y-%m-%d"), "TXN-3001", "paid", "confirmed", 1),
        Registration("REG-3002", 3, "Candle Making", "Drew Hall", "drew@example.com", "555-565-7878", 30.0, now.strftime("%Y-%m-%d"), "TXN-3002", "paid", "confirmed", 1),
        Registration("REG-3003", 3, "Candle Making", "Pat Quinn", "pat@example.com", "555-909-1212", 30.0, now.strftime("%Y-%m-%d"), "TXN-3003", "paid", "confirmed", 1),
        Registration("REG-3004", 3, "Candle Making", "Skyler Young", "skyler@example.com", "555-343-5656", 30.0, now.strftime("%Y-%m-%d"), "TXN-3004", "paid", "confirmed", 1),
        Registration("REG-3005", 3, "Candle Making", "Robin Cruz", "robin@example.com", "555-787-9090", 30.0, now.strftime("%Y-%m-%d"), "TXN-3005", "paid", "confirmed", 1),
        Registration("REG-3006", 3, "Candle Making", "Lee Morgan", "lee@example.com", "555-232-4545", 30.0, now.strftime("%Y-%m-%d"), "TXN-3006", "paid", "confirmed", 1),
        Registration("REG-9001", 1, "Pottery Basics", "Canceled User", "cancel@example.com", "555-000-0000", 45.0, now.strftime("%Y-%m-%d"), "TXN-9001", "refunded", "canceled", 1),
    ]

    return [s1, s2, s3, s4], registrations


def main():
    sessions, registrations = sample_data()
    root = build_main_window(sessions, registrations)
    root.mainloop()


if __name__ == "__main__":
    main()
