from bleak.backends.device import BLEDevice
from bleak.backends.scanner import AdvertisementData

from oura_desktop.ble.scan import pick_rings


def fake_device(name: str, company_id: int) -> tuple[BLEDevice, AdvertisementData]:
    device = BLEDevice(address="fake", name=name, details=None)
    advert = AdvertisementData(
        local_name=name,
        manufacturer_data={company_id: b"\x04"},
        service_data={},
        service_uuids=[],
        tx_power=None,
        rssi=-50,
        platform_data=(),
    )
    return (device, advert)


def test_picks_only_the_ring() -> None:
    ring = fake_device("Ring", 0x02B2)
    phone = fake_device("Phone", 0x004C)
    devices = {"a": ring, "b": phone}

    assert [ring] == pick_rings(devices)


def test_nothing_nearby() -> None:
    assert not pick_rings({})
