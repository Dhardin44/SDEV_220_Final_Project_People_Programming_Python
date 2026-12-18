from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Optional


@dataclass
class Registration:
    registration_id: str
    workshop_id: int
    workshop_title: str
    customer_name: str
    customer_email: str
    customer_phone: str
    payment_amount: float
    payment_date: str
    transaction_id: str
    payment_status: str
    registration_status: str
    spots_reserved: int = 1
    session_id: Optional[int] = None

    def to_dict(self) -> dict[str, object]:
        return asdict(self)
