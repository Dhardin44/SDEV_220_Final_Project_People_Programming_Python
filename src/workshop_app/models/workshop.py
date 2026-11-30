class Workshop:
    def __init__(
        self,
        workshop_id: int,
        title: str,
        category: str,
        price: float,
        description: str,
        capacity: int | None = None,
        enrolled_count: int = 0,
    ):
        self.workshop_id = workshop_id
        self.title = title
        self.category = category
        self.price = price
        self.description = description
        self.capacity = capacity
        self.enrolled_count = enrolled_count

    def has_available_spaces(self) -> bool:
        if self.capacity is None:
            return True
        if self.capacity <= 0:
            return False
        return self.enrolled_count < self.capacity
