from __future__ import annotations

import tkinter as tk
from pathlib import Path
from tkinter import ttk

from workshop_app.data.registration_io import load_registrations, save_registrations
from workshop_app.services.instructor_service import get_instructors
from workshop_app.ui.browse_tab import create_browse_tab
from workshop_app.ui.enrollment_tab import display_enrollment
from workshop_app.ui.instructor_tab import display_instructor_workshops
from workshop_app.ui.payments_tab import display_payments
from workshop_app.ui.registration_tab import display_registration_panel


DATA_FILE = Path(__file__).resolve().parents[3] / "data" / "registrations.json"


def _reconcile_session_counts(sessions, registrations):
    # reset then count confirmed registrations by session_id (fallback to workshop_id)
    by_session = {s.session_id: 0 for s in sessions}
    by_workshop = {}
    for reg in registrations:
        if str(reg.registration_status).lower() != "confirmed":
            continue
        sid = getattr(reg, "session_id", None)
        if sid in by_session:
            by_session[sid] += int(reg.spots_reserved or 0)
        else:
            by_workshop[reg.workshop_id] = by_workshop.get(reg.workshop_id, 0) + int(reg.spots_reserved or 0)
    for s in sessions:
        count = by_session.get(s.session_id, 0)
        if count == 0 and by_workshop.get(s.workshop.workshop_id):
            # only apply workshop-level fallback when no session-specific regs exist for any session of that workshop
            has_session_specific = any(getattr(r, "session_id", None) == s.session_id for r in registrations)
            if not has_session_specific:
                # assign only to first matching session to avoid double-counting
                pass
        s.registered_count = count
        s.workshop.enrolled_count = count
    # workshop-level fallback for legacy records with no session_id: apply to sessions with matching workshop where counts still zero
    legacy = {}
    for reg in registrations:
        if str(reg.registration_status).lower() != "confirmed":
            continue
        if getattr(reg, "session_id", None) is None:
            legacy[reg.workshop_id] = legacy.get(reg.workshop_id, 0) + int(reg.spots_reserved or 0)
    for wid, count in legacy.items():
        matches = [s for s in sessions if s.workshop.workshop_id == wid]
        if len(matches) == 1 and matches[0].registered_count == 0:
            matches[0].registered_count = count
            matches[0].workshop.enrolled_count = count


def build_main_window(sessions, registrations):
    root = tk.Tk()
    root.title("Arts & Crafts Workshop Registration")
    root.geometry("1100x760")
    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True)

    state = {"browse": None, "registration": None, "payments": None, "enrollment": None, "instructor": None}

    def persist():
        try:
            save_registrations(DATA_FILE, registrations)
        except Exception:
            # keep UI responsive; persistence errors shouldn't crash demo
            pass

    def refresh_all():
        for key in ("browse", "registration", "payments", "enrollment", "instructor"):
            widget = state.get(key)
            if widget is not None and hasattr(widget, "refresh"):
                try:
                    widget.refresh()
                except Exception:
                    pass

    def on_change():
        persist()
        refresh_all()

    def on_register_session(session):
        notebook.select(1)
        reg = state.get("registration")
        if reg is not None and hasattr(reg, "preselect"):
            reg.preselect(session.session_id)

    state["browse"] = create_browse_tab(notebook, lambda: sessions, on_register=on_register_session)

    reg_frame = ttk.Frame(notebook)
    notebook.add(reg_frame, text="Registrations")
    state["registration"] = display_registration_panel(reg_frame, sessions, registrations, on_change=on_change)

    instructor_frame = ttk.Frame(notebook)
    notebook.add(instructor_frame, text="Instructors")
    state["instructor"] = display_instructor_workshops(instructor_frame, sessions, get_instructors(sessions), registrations)

    payments_frame = ttk.Frame(notebook)
    notebook.add(payments_frame, text="Payments")
    state["payments"] = display_payments(payments_frame, registrations)

    enrollment_frame = ttk.Frame(notebook)
    notebook.add(enrollment_frame, text="Enrollment")
    state["enrollment"] = display_enrollment(enrollment_frame, sessions, registrations)

    def on_tab_changed(_event=None):
        refresh_all()

    notebook.bind("<<NotebookTabChanged>>", on_tab_changed)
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
        capacity=10, enrolled_count=0,
        experience_level="Beginner", what_youll_make="A ceramic bowl",
        activities=["Wheel demo", "Hand-building", "Glazing"],
        supplies=["Apron", "Towel"],
    )
    watercolor = Workshop(
        2, "Watercolor Landscapes", "Painting", 35.0, "Paint a scenic landscape using watercolor techniques.",
        store_materials=["Watercolor paper", "Paints", "Brushes"],
        customer_materials=["Pencil", "Eraser"],
        instructor_name="Mike Ross", instructor_email="mike.ross@example.com",
        capacity=8, enrolled_count=0,
        experience_level="Beginner", what_youll_make="A landscape painting",
        activities=["Color mixing", "Brush techniques", "Final painting"],
        supplies=["Pencil", "Eraser"],
    )
    candles = Workshop(
        3, "Candle Making", "Crafts", 30.0, "Pour and scent your own soy candles.",
        store_materials=["Wax", "Wicks", "Jars", "Fragrance oils"],
        customer_materials=["Heat-safe container (optional)"],
        instructor_name="Sarah Lin", instructor_email="sarah.lin@example.com",
        capacity=6, enrolled_count=0,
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
    knitting = Workshop(
        5, "Knitting for Beginners", "Fiber Arts", 25.0, "Learn basic stitches and start a simple scarf.",
        store_materials=["Yarn", "Knitting needles", "Pattern guide"],
        customer_materials=["Scissors"],
        instructor_name="Emma Hart", instructor_email="emma.hart@example.com",
        capacity=12, enrolled_count=0,
        experience_level="Beginner", what_youll_make="A simple knitted scarf",
        activities=["Casting on", "Knit & purl stitches", "Binding off"],
        supplies=["Scissors"],
    )
    woodworking = Workshop(
        6, "Intro to Woodworking", "Woodworking", 60.0, "Build a small wooden shelf using basic tools and safe techniques.",
        store_materials=["Wood boards", "Screws", "Hand tools", "Sandpaper"],
        customer_materials=["Safety glasses", "Closed-toe shoes"],
        instructor_name="Daniel Brooks", instructor_email="daniel.brooks@example.com",
        capacity=8, enrolled_count=0,
        experience_level="Beginner", what_youll_make="A small wooden shelf",
        activities=["Measuring & cutting", "Assembly", "Sanding & finishing"],
        supplies=["Safety glasses", "Closed-toe shoes"],
    )
    acrylic = Workshop(
        7, "Acrylic Painting Workshop", "Painting", 40.0, "Create a colorful canvas painting with guided acrylic techniques.",
        store_materials=["Canvas", "Acrylic paints", "Brushes", "Palette"],
        customer_materials=["Apron or old shirt"],
        instructor_name="Maya Patel", instructor_email="maya.patel@example.com",
        capacity=10, enrolled_count=0,
        experience_level="All levels", what_youll_make="An acrylic canvas painting",
        activities=["Color mixing", "Layering", "Guided painting"],
        supplies=["Apron or old shirt"],
    )
    jewelry = Workshop(
        8, "Jewelry Making Basics", "Crafts", 35.0, "Design and assemble a pair of handmade earrings or a bracelet.",
        store_materials=["Beads", "Wire", "Clasps", "Pliers"],
        customer_materials=["None"],
        instructor_name="Olivia Reed", instructor_email="olivia.reed@example.com",
        capacity=10, enrolled_count=0,
        experience_level="Beginner", what_youll_make="A bracelet or pair of earrings",
        activities=["Design planning", "Beading/wire work", "Finishing"],
        supplies=["None"],
    )

    s1 = Session(1, pottery, now + timedelta(days=2, hours=2), 10, duration_minutes=90, location="Studio A")
    s2 = Session(2, watercolor, now + timedelta(days=5, hours=1), 8, duration_minutes=120, location="Studio B")
    s3 = Session(3, candles, now + timedelta(days=3, hours=3), 6, duration_minutes=75, location="Craft Room")
    s4 = Session(4, glass, now + timedelta(days=7), 5, is_canceled=True, duration_minutes=150, location="Glass Lab")
    s5 = Session(5, knitting, now + timedelta(days=1, hours=4), 12, duration_minutes=90, location="Studio C")
    s6 = Session(6, woodworking, now + timedelta(days=6, hours=2), 8, duration_minutes=120, location="Wood Shop")
    s7 = Session(7, acrylic, now + timedelta(days=4, hours=1), 10, duration_minutes=90, location="Studio B")
    s8 = Session(8, jewelry, now + timedelta(days=8, hours=3), 10, duration_minutes=75, location="Craft Room")

    registrations = [
        Registration("REG-1001", 1, "Pottery Basics", "Alex Smith", "alex@example.com", "555-111-2222", 45.0, now.strftime("%Y-%m-%d"), "TXN-1001", "paid", "confirmed", 1, session_id=1),
        Registration("REG-1002", 1, "Pottery Basics", "Morgan Lee", "morgan@example.com", "555-333-4444", 45.0, now.strftime("%Y-%m-%d"), "TXN-1002", "paid", "confirmed", 1, session_id=1),
        Registration("REG-2001", 2, "Watercolor Landscapes", "Jamie Rivera", "jamie@example.com", "555-555-6666", 35.0, now.strftime("%Y-%m-%d"), "TXN-2001", "paid", "confirmed", 1, session_id=2),
        Registration("REG-2002", 2, "Watercolor Landscapes", "Casey Kim", "casey@example.com", "555-777-8888", 35.0, now.strftime("%Y-%m-%d"), "TXN-2002", "paid", "confirmed", 1, session_id=2),
        Registration("REG-2003", 2, "Watercolor Landscapes", "Taylor Brooks", "taylor@example.com", "555-222-3333", 35.0, now.strftime("%Y-%m-%d"), "TXN-2003", "paid", "confirmed", 1, session_id=2),
        Registration("REG-2004", 2, "Watercolor Landscapes", "Jordan Patel", "jordan@example.com", "555-444-5555", 35.0, now.strftime("%Y-%m-%d"), "TXN-2004", "paid", "confirmed", 1, session_id=2),
        Registration("REG-2005", 2, "Watercolor Landscapes", "Sam Drew", "sam@example.com", "555-666-7777", 35.0, now.strftime("%Y-%m-%d"), "TXN-2005", "paid", "confirmed", 1, session_id=2),
        Registration("REG-2006", 2, "Watercolor Landscapes", "Riley Chen", "riley@example.com", "555-888-9999", 35.0, now.strftime("%Y-%m-%d"), "TXN-2006", "paid", "confirmed", 1, session_id=2),
        Registration("REG-2007", 2, "Watercolor Landscapes", "Avery Park", "avery@example.com", "555-101-2020", 35.0, now.strftime("%Y-%m-%d"), "TXN-2007", "paid", "confirmed", 1, session_id=2),
        Registration("REG-3001", 3, "Candle Making", "Chris Park", "chris@example.com", "555-121-3434", 30.0, now.strftime("%Y-%m-%d"), "TXN-3001", "paid", "confirmed", 1, session_id=3),
        Registration("REG-3002", 3, "Candle Making", "Drew Hall", "drew@example.com", "555-565-7878", 30.0, now.strftime("%Y-%m-%d"), "TXN-3002", "paid", "confirmed", 1, session_id=3),
        Registration("REG-3003", 3, "Candle Making", "Pat Quinn", "pat@example.com", "555-909-1212", 30.0, now.strftime("%Y-%m-%d"), "TXN-3003", "paid", "confirmed", 1, session_id=3),
        Registration("REG-3004", 3, "Candle Making", "Skyler Young", "skyler@example.com", "555-343-5656", 30.0, now.strftime("%Y-%m-%d"), "TXN-3004", "paid", "confirmed", 1, session_id=3),
        Registration("REG-3005", 3, "Candle Making", "Robin Cruz", "robin@example.com", "555-787-9090", 30.0, now.strftime("%Y-%m-%d"), "TXN-3005", "paid", "confirmed", 1, session_id=3),
        Registration("REG-3006", 3, "Candle Making", "Lee Morgan", "lee@example.com", "555-232-4545", 30.0, now.strftime("%Y-%m-%d"), "TXN-3006", "paid", "confirmed", 1, session_id=3),
        Registration("REG-9001", 1, "Pottery Basics", "Canceled User", "cancel@example.com", "555-000-0000", 45.0, now.strftime("%Y-%m-%d"), "TXN-9001", "refunded", "canceled", 1, session_id=1),
    ]

    return [s1, s2, s3, s4, s5, s6, s7, s8], registrations


def main():
    sessions, registrations = sample_data()
    loaded = None
    try:
        loaded = load_registrations(DATA_FILE)
    except Exception:
        loaded = None
    if loaded:
        registrations = loaded
    else:
        # first run / invalid file: seed demo registrations
        save_registrations(DATA_FILE, registrations)
    _reconcile_session_counts(sessions, registrations)
    root = build_main_window(sessions, registrations)
    root.mainloop()


if __name__ == "__main__":
    main()
