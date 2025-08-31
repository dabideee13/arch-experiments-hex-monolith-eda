from __future__ import annotations
from typing import Protocol, Sequence
from uuid import UUID
from app.domain.entities import Device, Weight

class DeviceRepository(Protocol):
    async def add(self, d: Device) -> None: ...
    async def get(self, device_id: UUID) -> Device | None: ...

class WeightRepository(Protocol):
    async def add(self, w: Weight) -> None: ...
