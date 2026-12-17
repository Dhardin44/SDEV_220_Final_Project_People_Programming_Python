from __future__ import annotations

from datetime import datetime
from workshop_app.models.workshop import Workshop


class Session:
    def __init__(
        self,
        session_id: int,
        workshop: Workshop,
        start_time: datetime,
        max_capacity: int,
        is_canceled: bool = False,
        duration_minutes: int | None = None,
        location: str = "",
    ):
        self.session_id = session_id
        self.workshop = workshop
        self.start_time = start_time
        self.max_capacity = max_capacity
        self.registered_count = 0  # Will be updated by registrations
        self.is_canceled = is_canceled
        self.is_cancelled = is_canceled  # compatibility alias
        self.duration_minutes = duration_minutes
        self.duration = duration_minutes
        self.location = location

    @property
    def available_spaces(self) -> int:
        return max(0, self.max_capacity - self.registered_count)

    @property
    def is_fully_booked(self) -> bool:
        return self.available_spaces == 0

    @property
    def is_upcoming(self) -> bool:
        return self.start_time > datetime.now()

    def set_max_capacity(self, new_capacity: int) -> bool:
        try:
            new_capacity = int(new_capacity)
        except (ValueError, TypeError):
            return False

        if new_capacity < 1:
            return False

        # Can't go lower than the number of people already registered
        if new_capacity < self.registered_count:
            return False

        self.max_capacity = new_capacity
        return True
