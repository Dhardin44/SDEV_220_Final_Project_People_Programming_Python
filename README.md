---  SDEV 220 Final Project: Arts & Crafts Workshop Registration System ---

Development Team:
----------------

Instructor -- Professor Martin Frankestein
Product Owner (PO) -- Deanna Hardin
Project Manager (PM) -- Dakota Fudge
Scrum Master -- Nathaniel Chua
Lead Python Developer -- Andrew Seabolt
Quality Assurance (QA) Engineer -- Jonathan Ouellette, Dhanashri Sisodiya
Developers -- Isabella Brimm, Robert Shelton


**Project Definition**

The Arts & Crafts Workshop Registration System is a modular, desktop, GUI based management application designed for established craft and hobby retailers (such as Michaels or Hobby Lobby). 

**Scope & Boundaries**

*In Scope:*

  **Workshop & Session Management:** Creating and managing workshop templates, scheduling specific calendar sessions, setting capacity limits, and tracking available spaces.

  **Customer Registration & Simulated Payments:** Allowing customers to browse active upcoming workshops, view required materials/supply lists, register, and process simulated payments with automated confirmations.

  **Instructor & Employee Rosters:** Providing instructors and coordinators with access to scheduled workshops and registered participant rosters.

*Out of Scope:*

  **Retail Inventory:** General store inventory, shelf stock tracking, inventory databases and retail e-commerce shopping carts are unnecessary.

**Architecture**

The application follows a basic separation of concerns, separating the main domain logic from the user interface to keep things clean:

* `src/workshop_app/models/` : Core domain entities (`Workshop`, `Session`, `Registration`).
* `src/workshop_app/services/`: Business logic, validation rules, availability, booking/payment, and enrollment/instructor lookups.
* `src/workshop_app/data/`: Lightweight JSON persistence for registrations.
* `src/workshop_app/ui/`: Tkinter graphical user interface (browse, registration, instructors, payments, enrollment).
* `tests/`: Automated test suite using `pytest`.

Collections used in the implementation include **lists** (sessions/registrations/materials), **dictionaries** (registration records, confirmations, UI mappings), **tuples** (payment table rows), and an **array** (`array('f')` for payment totals).

QUICK ANSWERS:

**A Python Workshop Management & Registration System for an Arts & Crafts Store**


**What is it?** A modular system to handle craft workshops, scheduled sessions, instructor assignments, and customer registrations.

**What does it do?** Manages session capacity limits, prevents double-booking, tracks attendance rosters, and supports customer class sign-ups.

**Target Audience:** Customers browsing craft classes, instructors managing their class schedules, and store admins overseeing offerings.

----------------------------

**How to Run**

From the project root:

```bash
python3 main.py
```

Alternative:

```bash
PYTHONPATH=src python3 -m workshop_app.main
```

Notes:
- Requires Python 3 (standard library). Tkinter is included with standard Python installs (on some Linux systems install `python3-tk`).
- Registration data is saved locally to `data/registrations.json` (runtime-generated; ignored by git).

**How to Test**

```bash
PYTHONPATH=src .venv/bin/pytest -q
```

**Documentation (Submission Artifacts)**

- Proposal/plan summary: `docs/proposal.md`
- Class diagram (Mermaid): `docs/class_diagram.md`
- Sample output / results report: `docs/sample_output.md`

----------------------------

 **Project Directory Structure**

```
SDEV_220_Final_Project_People_Programming_Python/
├── .gitattributes
├── .gitignore
├── conftest.py                 # Pytest config/helpers (adds src path / test run counter)
├── main.py                     # Convenience launcher (adds src to sys.path)
├── pytest.ini
├── README.md
├── requirements.txt
├── data/                       # Runtime-generated local data (ignored by git)
│   └── registrations.json      # Saved registration data
├── docs/                       # Project documentation / submission artifacts
│   ├── class_diagram.md
│   ├── proposal.md
│   └── sample_output.md
├── src/
│   └── workshop_app/
│       ├── __init__.py
│       ├── main.py             # App entry point
│       ├── data/
│       │   ├── __init__.py
│       │   └── registration_io.py      # Load/save registrations JSON
│       ├── models/                     # Core domain entities
│       │   ├── __init__.py
│       │   ├── registration.py         # Registration/payment record
│       │   ├── session.py              # Scheduled session, capacity, availability
│       │   └── workshop.py             # Workshop details and materials
│       ├── services/                   # Business logic / validation
│       │   ├── __init__.py
│       │   ├── availability_service.py # Capacity/seat restore checks
│       │   ├── booking_service.py      # Registration, checkout, confirmation/cancel
│       │   ├── enrollment_service.py   # Enrollment/roster views
│       │   ├── instructor_service.py   # Instructor assignments/schedules
│       │   ├── payment_service.py      # Payment records/totals/helpers
│       │   ├── registration_service.py # Registration lookup/helpers
│       │   └── workshop_service.py     # Workshop/session filtering and management
│       └── ui/                         # Tkinter GUI
│           ├── __init__.py
│           ├── browse_tab.py           # Browse available workshops (US-01/02)
│           ├── enrollment_tab.py       # Enrollment view
│           ├── find_registration.py    # Registration lookup UI helper
│           ├── instructor_tab.py       # Instructor roster/schedule view (US-05)
│           ├── main_window.py          # Root window / tab wiring / demo data
│           ├── payments_tab.py         # Payments/receipts view
│           └── registration_tab.py     # Registration/cancel/receipt UI (US-03/04)
└── tests/                              # Automated pytest suite
    ├── __init__.py
    ├── test_access_registration.py
    ├── test_availability.py
    ├── test_cancel_registration.py
    ├── test_capacity.py
    ├── test_email_confirmation.py
    ├── test_enrollment_service.py
    ├── test_instructor_service.py
    ├── test_payment_service.py
    ├── test_registration.py
    ├── test_registration_confirmation.py
    ├── test_registration_info.py
    ├── test_registration_service.py
    ├── test_restore_availability.py
    ├── test_save_registration_payment.py
    ├── test_simulated_payment.py
    ├── test_verify_availability.py
    └── test_workshop_service.py
```
