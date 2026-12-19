|=======================|
| Sample Output/Results |
|=======================|

*** How to Run ***

From the project root:

```bash
python3 main.py
```

Alternative:

```bash
PYTHONPATH=src python3 -m workshop_app.main
```

** Automated Tests **

```bash
PYTHONPATH=src .venv/bin/pytest -q
```

** Example result: **

```text
..........................................................               [100%]
58 passed in 0.07s
```

## GUI Demo Flow (manual)
1. Launch app (`python3 main.py`).
2. **Browse** tab shows upcoming available sessions (title/category/level/date/time/price/spots). Select a session to view details; click **Register for Selected** to prefill registration.
3. **Registrations** tab: enter name/email/phone, click **Register (Simulated Checkout)**, confirm simulated payment. A confirmation/receipt is shown and registration is saved to `data/registrations.json`.
4. Look up a registration by ID (demo: `REG-1001`) and use **View Receipt** / **View Email Confirmation** / **Cancel Selected Registration**.
5. **Instructors / Payments / Enrollment** tabs refresh to reflect changes (enrollment counts, participant roster, payment rows/total).

** Sample Service Output (captured) **

```text
== CHECKOUT ==
{'workshop_id': 1, 'workshop_name': 'Pottery Basics', 'unit_price': 45.0, 'quantity': 1, 'total_amount_due': 45.0, 'payment_mode': 'SIMULATED_NO_CARD_REQUIRED'}

== RECEIPT ==
=== Simulated Registration Receipt ===
Confirmation Status: CONFIRMED
Registration ID: REG-1001
Transaction ID: TXN-1001
Workshop: Pottery Basics (ID: 1)
Spots Reserved: 1
Amount Paid: $45.00 (paid)
Payment Date: 2026-12-18

== EMAIL (excerpt) ==
To: alex@example.com
Subject: Workshop Registration Confirmation (REG-1001) - Pottery Basics
...
Delivery Mode: SIMULATED (no external email sent)
Hello Alex Smith,
Your workshop registration is confirmed. Here are your booking details:

== PAYMENTS TOTAL ==
515.0

== PAYMENT ROW SAMPLE ==
('Alex Smith', 'Pottery Basics', '$45.00', '2026-12-18', 'TXN-1001', 'Paid')

== ENROLLMENT SNAPSHOT ==
{'workshop_id': 1, 'workshop': 'Pottery Basics', 'registered': 2, 'available': 8, 'full': False}
{'workshop_id': 2, 'workshop': 'Watercolor Landscapes', 'registered': 7, 'available': 1, 'full': False}
{'workshop_id': 3, 'workshop': 'Candle Making', 'registered': 6, 'available': 0, 'full': True}

== SESSIONS (seed data) ==
1 | Pottery Basics | 2026-12-20 19:08 | spots: 8/10 | canceled: False
2 | Watercolor Landscapes | 2026-12-23 18:08 | spots: 1/8 | canceled: False
3 | Candle Making | 2026-12-21 20:08 | spots: 0/6 | canceled: False
4 | Stained Glass Basics | 2026-12-25 17:08 | spots: 5/5 | canceled: True
5 | Knitting for Beginners | 2026-12-19 21:08 | spots: 12/12 | canceled: False
6 | Intro to Woodworking | 2026-12-24 19:08 | spots: 8/8 | canceled: False
7 | Acrylic Painting Workshop | 2026-12-22 18:08 | spots: 10/10 | canceled: False
8 | Jewelry Making Basics | 2026-12-26 20:08 | spots: 10/10 | canceled: False
```

Notes: output timestamps/dates depend on when the demo data is generated; the key behaviors are capacity tracking, simulated checkout/receipt/email confirmation, cancellation/restored seats, and JSON persistence.

## Integration Testing Results and Screenshots

Integration testing was performed to verify that the application
components work together correctly.

### Workshop Availability

Verified that available workshops and workshop details are displayed.

![Workshop Availability](screenshots/browse.png)

### Workshop Registration

Entered customer information and successfully registered for
Watercolor Landscapes.

![Registration](screenshots/registration.png)

### Registration Receipt

Verified that a receipt was generated following simulated payment.

![Receipt](screenshots/receipt.png)

### Email Confirmation

Verified that a simulated email confirmation was generated.

![Email Confirmation](screenshots/email_confirmation.png)

### Workshop Enrollment

Verified that enrollment updated to 8/8 and the workshop
was marked full.

![Full Enrollment](screenshots/enrollment_full.png)

### Updated Workshop Availability

Verified that the full workshop was removed from the Browse tab.

![Full Workshop](screenshots/browse_full.png)

### Payment Records

Verified that the new payment was recorded and the total updated.

![Payment](screenshots/payment.png)

### Registered Participants

Verified that the newly registered participant appeared
in the participant list.

![Participants](screenshots/participants.png)

### Data Persistence

Verified that registration information remained saved after
closing and restarting the application.

![Data Persistence](screenshots/persistence.png)

### Registration Cancellation

Successfully canceled the registration.

![Cancellation](screenshots/cancellation.png)

### Updated Enrollment

Verified that enrollment returned to 7/8 following cancellation.

![Updated Enrollment](screenshots/enrollment_updated.png)

### Payment Refund

Verified that the payment status changed to refunded
and the payment total updated.

![Refund](screenshots/refund.png)

### Restored Workshop Availability

Verified that the workshop reappeared in the Browse tab
following cancellation.

![Restored Availability](screenshots/browse_updated.png)

### Automated Test Results

All 58 automated tests passed.

![Automated Tests](screenshots/automated_tests.png)

### Conclusion

All integration testing scenarios produced the expected results.
The application successfully updated workshop availability,
registrations, enrollment, participant records, and payments
across the system.