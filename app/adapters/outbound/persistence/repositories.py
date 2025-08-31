from __future__ import annotations
from uuid import UUID
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.domain.entities import Device, Weight
from app.domain.ports.repositories import DeviceRepository, WeightRepository
from .models import DeviceModel, WeightModel

class SQLDeviceRepository(DeviceRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def add(self, d: Device) -> None:
        self.session.add(DeviceModel(id=d.id, name=d.name))
        await self.session.flush()

    async def get(self, device_id: UUID) -> Device | None:
        res = await self.session.scalar(select(DeviceModel).where(DeviceModel.id == device_id))
        if not res:
            return None
        return Device(id=res.id, name=res.name, created_at=res.created_at)

class SQLWeightRepository(WeightRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def add(self, w: Weight) -> None:
        self.session.add(WeightModel(id=w.id, device_id=w.device_id, item_tag=w.item_tag, grams=w.grams))
        await self.session.flush()