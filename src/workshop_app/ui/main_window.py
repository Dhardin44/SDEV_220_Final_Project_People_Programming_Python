from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from workshop_app.services.instructor_service import get_instructors
from workshop_app.ui.browse_tab import create_browse_tab
from workshop_app.ui.enrollment_tab import display_enrollment
from workshop_app.ui.find_registration import display_registration_search
from workshop_app.ui.instructor_tab import display_instructor_workshops
from workshop_app.ui.payments_tab import display_payments


def build_main_window(sessions, registrations):
    root = tk.Tk()
    root.title("Arts & Crafts Workshop Registration")
    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True)

    create_browse_tab(notebook, lambda: sessions)

    reg_frame = ttk.Frame(notebook)
    notebook.add(reg_frame, text="Registrations")
    display_registration_search(reg_frame, registrations)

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


def main():
    # Minimal demo data so the app launches; services remain the source of truth.
    from datetime import datetime, timedelta
    from workshop_app.models.workshop import Workshop
    from workshop_app.models.session import Session
    from workshop_app.models.registration import Registration

    ws = Workshop(1, "Pottery", "Ceramics", 45.0, "Make a bowl", store_materials=["Clay"], customer_materials=["Apron"], instructor_name="Jane Doe", instructor_email="jane@example.com", capacity=10, enrolled_count=1)
    sess = Session(1, ws, datetime.now() + timedelta(days=2), 10, location="Room A", duration_minutes=90)
    sess.registered_count = 1
    reg = Registration("REG-001", 1, "Pottery", "Alex Smith", "alex@example.com", "555-1111", 45.0, "2026-12-01", "TXN-1", "paid", "confirmed", 1)
    root = build_main_window([sess], [reg])
    root.mainloop()


if __name__ == "__main__":
    main()
