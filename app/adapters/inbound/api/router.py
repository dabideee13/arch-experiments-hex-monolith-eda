from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.db import get_session
from app.adapters.outbound.persistence.repositories import SQLDeviceRepository, SQLWeightRepository
from app.application.use_cases.create_device import CreateDevice
from app.application.use_cases.record_weight import RecordWeight

router = APIRouter(prefix="/api")

class DeviceIn(BaseModel):
    name: str

class DeviceOut(BaseModel):
    id: UUID
    name: str

class WeightIn(BaseModel):
    device_id: UUID
    item_tag: str
    grams: float

class WeightOut(BaseModel):
    id: UUID
    device_id: UUID
    item_tag: str
    grams: float

@router.post("/devices", response_model=DeviceOut)
async def create_device(body: DeviceIn, session: AsyncSession = Depends(get_session)):
    uc = CreateDevice(SQLDeviceRepository(session))
    d = await uc(name=body.name)
    await session.commit()
    return DeviceOut(id=d.id, name=d.name)

@router.post("/weights", response_model=WeightOut)
async def record_weight(body: WeightIn, session: AsyncSession = Depends(get_session)):
    uc = RecordWeight(SQLDeviceRepository(session), SQLWeightRepository(session))
    try:
        w = await uc(device_id=body.device_id, item_tag=body.item_tag, grams=body.grams)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    await session.commit()
    return WeightOut(id=w.id, device_id=w.device_id, item_tag=w.item_tag, grams=w.grams)