import asyncio
from collections.abc import Callable

from oura_desktop.ble.connection import NOTIFY_UUID, RingConnection


class FakeClient:
    """Stands in for BleakClient and remembers what start_notify was given."""

    async def start_notify(self, char_specifier: str, callback: Callable[..., None]) -> None:
        self.char_specifier = char_specifier
        self.callback = callback


def test_notification_reaches_queue() -> None:
    client = FakeClient()
    connection = RingConnection(client)

    asyncio.run(connection.start())
    assert client.char_specifier == NOTIFY_UUID

    client.callback(None, bytearray(b"\x0d\x01"))
    assert connection.queue.get_nowait() == b"\x0d\x01"
