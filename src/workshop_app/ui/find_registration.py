from __future__ import annotations

from tkinter import ttk
from workshop_app.services.registration_service import find_registration


def display_registration_search(parent, registrations):
    ttk.Label(parent, text="Enter Registration ID:").pack()

    registration_entry = ttk.Entry(parent)
    registration_entry.pack()

    result_label = ttk.Label(parent, text="")
    result_label.pack()

    def search():
        registration_id = registration_entry.get().strip()
        if not registration_id:
            result_label.config(text="Please enter a registration ID")
            return
        registration = find_registration(registrations, registration_id)
        if registration:
            result_label.config(text="Registration found")
        else:
            result_label.config(text="Registration not found")

    ttk.Button(parent, text="Search", command=search).pack()
