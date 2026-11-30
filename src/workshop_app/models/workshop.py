class Workshop:
    def __init__(
        self,
        workshop_id: int,
        title: str,
        category: str,
        price: float,
        description: str,
        store_materials: list[str] | None = None,
        customer_materials: list[str] | None = None,
        instructor_name: str = "",
        instructor_email: str = "",
        capacity: int | None = None,
        enrolled_count: int = 0,
    ):
        self.workshop_id = workshop_id
        self.title = title
        self.category = category
        self.price = price
        self.description = description
        self.store_materials: list[str] = list(store_materials) if store_materials else []
        self.customer_materials: list[str] = list(customer_materials) if customer_materials else []
        self.instructor_name = instructor_name
        self.instructor_email = instructor_email
        self.capacity = capacity
        self.enrolled_count = enrolled_count

    def has_available_spaces(self) -> bool:
        if self.capacity is None:
            return True
        if self.capacity <= 0:
            return False
        return self.enrolled_count < self.capacity

    def format_materials_and_instructor(self) -> str:
        store_items = ", ".join(self.store_materials) if self.store_materials else "None"
        customer_items = ", ".join(self.customer_materials) if self.customer_materials else "None"
        instructor_display = self.instructor_name or "TBD"
        email_display = self.instructor_email or "N/A"

        return (
            f"Store Provided Materials: {store_items}\n"
            f"Customer Materials Needed: {customer_items}\n"
            f"Instructor: {instructor_display} ({email_display})"
        )
