def cancel_registration(registration):
    if registration.registration_status.lower() != "confirmed":
        return False

    registration.registration_status = "canceled"
    return True