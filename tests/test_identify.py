from oura_desktop.ble.identify import is_oura_ring


def test_service_id_is_enough() -> None:
    assert is_oura_ring(["98ed0001-a541-11e4-b6a0-0002a5d5c51b"], {})


def test_manufacturer_data_is_enough() -> None:
    assert is_oura_ring([], {0x02B2: b"\x04"})


def test_manufacturer_data_is_not_the_ring() -> None:
    assert not is_oura_ring([], {0x004C: b"\x04"})


def test_no_service_id_or_manufacturer_data() -> None:
    assert not is_oura_ring([], {})
