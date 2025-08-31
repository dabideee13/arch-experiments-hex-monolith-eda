from app.domain.entities import Weight
from app.domain.ports.repositories import DeviceRepository, WeightRepository

class RecordWeight:
    def __init__(self, devices: DeviceRepository, weights: WeightRepository):
        self.devices = devices
        self.weights = weights

    async def __call__(self, *, device_id, item_tag: str, grams: float) -> Weight:
        device = await self.devices.get(device_id)
        if not device:
            raise ValueError("Device does not exist")
        w = Weight.new(device_id=device_id, item_tag=item_tag, grams=grams)
        await self.weights.add(w)
        return w