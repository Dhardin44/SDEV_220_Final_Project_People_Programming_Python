from __future__ import annotations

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
        is_canceled: bool = False,
        # compatibility fields used by merged branches
        supply_list: list[str] | None = None,
        experience_level: str = "",
        what_youll_make: str = "",
        activities: list[str] | None = None,
        supplies: list[str] | None = None,
        start_time=None,
    ):
        self.workshop_id = workshop_id
        self.title = title
        self.category = category
        self.price = price
        self.description = description
        # Issue-12/13 naming (canonical)
        self.store_materials: list[str] = list(store_materials) if store_materials else []
        self.customer_materials: list[str] = list(customer_materials) if customer_materials else []
        # compatibility with save-edit-workshops / display-available branches
        if supply_list:
            if not self.store_materials:
                self.store_materials = list(supply_list)
            self.supply_list = list(supply_list)
        else:
            self.supply_list = list(self.store_materials)
        self.instructor_name = instructor_name
        self.instructor_email = instructor_email
        self.capacity = capacity
        self.enrolled_count = enrolled_count
        self.is_canceled = is_canceled
        # extra browse/display fields (keep optional to avoid breaking others)
        self.experience_level = experience_level
        self.what_youll_make = what_youll_make
        self.activities = list(activities) if activities else []
        self.supplies = list(supplies) if supplies else (list(self.customer_materials) if self.customer_materials else [])
        self.start_time = start_time

    def remaining_spaces(self) -> int | None:
        if self.capacity is None:
            return None
        return max(0, self.capacity - self.enrolled_count)

    def has_available_spaces(self) -> bool:
        if self.is_canceled:
            return False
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
