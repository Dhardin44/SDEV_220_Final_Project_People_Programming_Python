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
        is_canceled: bool = False,
    ):
        self.workshop_id = workshop_id
        self.title = title
        self.category = category
        self.price = price
        self.description = description
        self.capacity = capacity
        self.enrolled_count = enrolled_count
        self.is_canceled = is_canceled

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
