import pytest

from oura_desktop.app.cli import describe_ring, read_command


def test_reads_scan() -> None:
    assert read_command(["scan"]) == "scan"


def test_refuses_missing_command() -> None:
    with pytest.raises(SystemExit):
        read_command([])


def test_describes_named_ring() -> None:
    assert describe_ring("Oura", -50) == "Found Oura, signal -50 dBm"


def test_describes_unnamed_ring() -> None:
    assert describe_ring(None, -65) == "Unnamed ring found, signal -65 dBm"
