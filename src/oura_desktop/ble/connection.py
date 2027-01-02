import asyncio

from bleak import BleakClient
from bleak.backends.characteristic import BleakGATTCharacteristic

NOTIFY_UUID = "98ed0003-a541-11e4-b6a0-0002a5d5c51b"


class RingConnection:
    def __init__(self, client: BleakClient) -> None:
        self.client = client
        self.queue = asyncio.Queue[bytes]()

    def _on_notify(self, sender: BleakGATTCharacteristic, data: bytearray) -> None:
        data_bytes = bytes(data)
        self.queue.put_nowait(data_bytes)

    async def start(self, seconds: float = 10) -> None:
        async with asyncio.timeout(seconds):
            await self.client.start_notify(char_specifier=NOTIFY_UUID, callback=self._on_notify)
