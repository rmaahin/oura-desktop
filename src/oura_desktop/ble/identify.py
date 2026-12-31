SERVICE_ID = "98ed0001-a541-11e4-b6a0-0002a5d5c51b"
OURA_COMPANY_ID = 0x02B2


def is_oura_ring(service_uuids: list[str], manufacturer_data: dict[int, bytes]) -> bool:
    return SERVICE_ID in service_uuids or OURA_COMPANY_ID in manufacturer_data
