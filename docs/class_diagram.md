# Class Diagram (Mermaid)

```mermaid
classDiagram
    class Workshop {
        +int workshop_id
        +str title
        +str category
        +float price
        +str description
        +list~str~ store_materials
        +list~str~ customer_materials
        +str instructor_name
        +str instructor_email
        +int capacity
        +int enrolled_count
        +bool is_canceled
        +remaining_spaces() int
        +has_available_spaces() bool
        +format_materials_and_instructor() str
    }

    class Session {
        +int session_id
        +Workshop workshop
        +datetime start_time
        +int max_capacity
        +int registered_count
        +bool is_canceled
        +int duration_minutes
        +str location
        +available_spaces int
        +is_fully_booked bool
        +is_upcoming bool
        +set_max_capacity(new_capacity) bool
    }

    class Registration {
        +str registration_id
        +int workshop_id
        +str workshop_title
        +str customer_name
        +str customer_email
        +str customer_phone
        +float payment_amount
        +str payment_date
        +str transaction_id
        +str payment_status
        +str registration_status
        +int spots_reserved
        +int session_id
        +to_dict() dict
    }

    Session --> Workshop : has a
    Registration --> Workshop : for workshop_id
    Registration --> Session : optional session_id
```

## Notes
- `Workshop` holds workshop details and materials (lists) and instructor info.
- `Session` wraps a `Workshop` with a scheduled time/location/capacity and availability state.
- `Registration` stores customer/payment/confirmation data and can be persisted to JSON.
- Service modules (`booking_service`, `availability_service`, `enrollment_service`, `payment_service`, `registration_service`, `workshop_service`) operate on these models; the Tkinter UI in `ui/` calls the services.
