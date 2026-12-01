import tkinter as tk
from tkinter import ttk

def display_availability(parent, session):
        ttk.Label(parent, text=f"Maximum Capacity: {session.max_capacity}").pack()
        ttk.Label(parent, text=f"Remaining Spaces: {session.available_spaces}").pack()

        if not session.is_upcoming:
            status = "Registration Closed"
        elif session.is_fully_booked:
            status = "Fully Booked"
        else:
            status = "Registration Available"

        ttk.Label(parent, text=f"Status: {status}").pack()