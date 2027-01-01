import secrets
from pathlib import Path

from oura_desktop.protocol.auth import KEY_LENGTH


def create_key(nbytes: int = KEY_LENGTH) -> bytes:
    return secrets.token_bytes(nbytes)


def save_key(path: Path, key: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x") as file:
        file.write(key.hex())


def load_key(path: Path) -> bytes:
    key = bytes.fromhex(path.read_text())
    if len(key) != KEY_LENGTH:
        raise ValueError(f"Key length is {len(key)}. Expected {KEY_LENGTH}.")

    return key
