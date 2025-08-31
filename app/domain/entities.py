from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime
from uuid import UUID, uuid4

@dataclass(frozen=True)
class Device:
    id: UUID
    name: str
    created_at: datetime

    @staticmethod
    def create(name: str) -> "Device":
        return Device(id=uuid4(), name=name, created_at=datetime.utcnow())

@dataclass(frozen=True)
class Weight:
    id: UUID
    device_id: UUID
    item_tag: str
    grams: float
    created_at: datetime

    @staticmethod
    def new(device_id, item_tag: str, grams: float) -> "Weight":
        return Weight(id=uuid4(), device_id=device_id, item_tag=item_tag, grams=grams, created_at=datetime.utcnow())