import pytest

from oura_desktop import main


def test_main_prints_app_name(capsys: pytest.CaptureFixture[str]) -> None:
    main()

    captured = capsys.readouterr()
    assert "oura-desktop" in captured.out


def test_battery_command_length() -> None:
    num_bytes = bytes.fromhex("0c00")
    assert len(num_bytes) == 2
