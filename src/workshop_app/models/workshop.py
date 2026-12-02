# Workshop class and relating functions to that class

# Makes sure there's no circular import between workshop.py and person.py
from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .person import Person, Instructor

from datetime import datetime

class Workshop:
    def __init__(self, name: str, craft_category: str, description: str, instructor: Instructor, participants: list[Person] | None = None, start_time: datetime | None = None, end_time: datetime | None = None, exp_lvl: int = 0, price: float = 0.0, ptp_limit: int = 10):
        self.name = name
        self.craft_category = craft_category
        self.description = description
        self.instructor = instructor
        self.participants = participants
        self.set_time(start_time , end_time)
        self.exp_lvl = exp_lvl
        self.price = price
        self.ptp_limit = ptp_limit

    # Makes start_time only accessible in this class
    @property
    def start_time(self) -> datetime | None:
        return self._start_time

    # Makes end_time only accessible in this class
    @property
    def end_time(self) -> datetime | None:
        return self._end_time

    def set_time(self, start: datetime | None = None, end: datetime | None = None) -> None:

        if start is not None and end is not None:
            if end <= start:
                raise ValueError("End time must come after the start time of the workshop.")

        self._start_time = start
        self._end_time = end