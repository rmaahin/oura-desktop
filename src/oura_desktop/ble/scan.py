import asyncio

from bleak import BleakScanner
from bleak.backends.device import BLEDevice
from bleak.backends.scanner import AdvertisementData

from oura_desktop.ble.identify import is_oura_ring


def pick_rings(found: dict[str, tuple[BLEDevice, AdvertisementData]]) -> list[tuple[BLEDevice, AdvertisementData]]:
    oura_ring_list = []
    for device, advert in found.values():
        if is_oura_ring(advert.service_uuids, advert.manufacturer_data):
            oura_ring_list.append((device, advert))

    return oura_ring_list


async def scan_for_rings(seconds: float = 10) -> list[tuple[BLEDevice, AdvertisementData]]:
    async with asyncio.timeout(seconds + 5.0):
        devices = await BleakScanner.discover(timeout=seconds, return_adv=True)
    rings_found = pick_rings(devices)

    return rings_found
