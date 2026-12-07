# workshop class and registration class 

class Workshop:

    def __init__(self, workshop_id, title, category, price, description, supply_list):
        self.workshop_id = workshop_id
        self.title = title
        self.category = category
        self.price = price
        self.description = description
        self.supply_list = supply_list

class Session:
    def init(self, session_id, workshop_id, instructor_name, date_time, capacity):
        self.session_id = session_id
        self.workshop_id = workshop_id
        self.instructor_name = instructor_name
        self.date_time = date_time
        self.capacity = capacity
        self.enrolled_count = 0  # track signups

class Registration:
    def init(self, registration_id, session_id, customer_name, payment_status="Pending"):
        self.registration_id = registration_id
        self.session_id = session_id
        self.customer_name = customer_name
        self.payment_status = payment_status