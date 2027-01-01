from pathlib import Path

import pytest

from oura_desktop.app.key_file import create_key, load_key, save_key


def test_creates_16_byte_key() -> None:
    assert len(create_key()) == 16


def test_key_round_trip(tmp_path: Path) -> None:
    key = create_key()
    path = tmp_path / "first.txt"
    save_key(path, key)
    assert key == load_key(path)


def test_rejects_wrong_key_length(tmp_path: Path) -> None:
    key = create_key(5)
    path = tmp_path / "first.txt"
    save_key(path, key)
    with pytest.raises(ValueError, match="Expected 16"):
        load_key(path)
