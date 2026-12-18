|======================================|
| Final Project Proposal/Plan (Summary)|
|======================================|

*** Client ***

A local arts & crafts retail store (similar to Michaels / Hobby Lobby) that offers in-store workshops.

*** System Purpose ***

Provide a desktop application for managing arts & crafts workshops, scheduled sessions, customer registrations, simulated payments, and instructor rosters.

*** Scope (In Scope) ***

- Workshop & session management: workshop details, scheduled sessions, capacity limits, availability tracking.
- Customer registration & simulated payment: browse upcoming available workshops, view details/materials, register, simulated checkout (no real card data), confirmation/receipt, cancellation with seat restoration.
- Instructor/employee rosters: view instructor schedules and enrolled participant rosters.
- Local JSON persistence for registrations (`data/registrations.json`, runtime-generated).

*** Out of Scope ***

- Retail inventory / e-commerce / real payment processing.
- External email delivery (email confirmation is simulated/displayed).

*** Team & Collaboration ***

- Roles (from class plan): Instructor - Professor Martin Frankestein; PO - Deanna Hardin; PM - Dakota Fudge; Scrum Master - Nathaniel Chua; Lead Python Developer - Andrew Seabolt; QA - Jonathan Ouellette, Dhanashri Sisodiya; Developers - Isabella Brimm, Robert Shelton.
- Collaboration: GitHub repository + Pull Requests + Trello/Kanban board (see Canvas/Module 3/6 submissions for links/communication plan).

** Technical Design **

- Python + Tkinter GUI.
- Separation of concerns: `models/` (domain), `services/` (business logic), `ui/` (Tkinter), `data/` (JSON persistence).
- Collections used: lists (sessions/registrations/materials), dicts (records/UI mappings/confirmations), tuples (payment table rows), and `array('f')` for payment totals.
- Automated tests: `pytest` suite in `tests/`.
