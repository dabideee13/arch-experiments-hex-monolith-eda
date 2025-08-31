from app.domain.entities import Device
from app.domain.ports.repositories import DeviceRepository

class CreateDevice:
    def __init__(self, devices: DeviceRepository):
        self.devices = devices

    async def __call__(self, *, name: str) -> Device:
        d = Device.create(name)
        await self.devices.add(d)
        return d