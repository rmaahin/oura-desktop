import argparse
import asyncio

from bleak.exc import BleakBluetoothNotAvailableError

from oura_desktop.ble.scan import scan_for_rings


def read_command(argv: list[str] | None = None) -> str:
    parser = argparse.ArgumentParser(prog="oura-desktop")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("scan", help="Look for a ring nearby.")
    args = parser.parse_args(argv)
    return args.command


def describe_ring(name: str | None, signal: int) -> str:
    if name is None:
        return f"Unnamed ring found, signal {signal} dBm"
    else:
        return f"Found {name}, signal {signal} dBm"


def run_scan() -> None:
    print("Scanning for 10 seconds...")
    try:
        rings_found = asyncio.run(scan_for_rings())
    except BleakBluetoothNotAvailableError:
        print("Bluetooth might be turned off. Check and try again!")
        return

    except TimeoutError:
        print("Scan timed out. Try again!")
        return

    if not rings_found:
        print("No ring found")
    for device, advert in rings_found:
        print(describe_ring(device.name, advert.rssi))


def main() -> None:
    command = read_command()

    if command == "scan":
        run_scan()
