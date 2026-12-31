def test_battery_command_length() -> None:
    num_bytes = bytes.fromhex("0c00")
    assert len(num_bytes) == 2
