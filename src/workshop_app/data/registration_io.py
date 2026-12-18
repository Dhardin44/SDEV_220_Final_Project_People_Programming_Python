from __future__ import annotations

import json
from pathlib import Path

from workshop_app.models.registration import Registration


def load_registrations(path: str | Path) -> list[Registration]:
    p = Path(path)
    if not p.exists():
        return []
    data = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("Registration data must be a list.")
    regs: list[Registration] = []
    for item in data:
        if not isinstance(item, dict):
            continue
        # tolerate older records without session_id
        if "session_id" not in item:
            item["session_id"] = None
        regs.append(Registration(**item))
    return regs


def save_registrations(path: str | Path, registrations: list[Registration]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    data = [r.to_dict() for r in registrations]
    p.write_text(json.dumps(data, indent=2), encoding="utf-8")
