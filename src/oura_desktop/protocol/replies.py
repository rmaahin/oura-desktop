"""Turns the ring's replies into typed values.

Ported from open_oura (MIT), crates/oura-protocol/src/protocol.rs, auth.rs and device.rs at ef5d6c3.
See THIRD_PARTY_NOTICES.md.

Each read_* function returns None if the message is a different kind of reply, and raises ValueError if it's the
right kind but damaged.
"""

from dataclasses import dataclass
from enum import Enum

from oura_desktop.protocol.auth import NONCE_LENGTH

HEADER_LENGTH = 2


class LoginResult(Enum):
    """The ring's verdict on a login answer."""

    SUCCESS = 0x00
    WRONG_ANSWER = 0x01
    NO_KEY_INSTALLED = 0x02
    NOT_ORIGINAL_DEVICE = 0x03


@dataclass(frozen=True)
class Message:
    """One message from the ring, without its length byte."""

    message_type: int
    contents: bytes


@dataclass(frozen=True)
class Battery:
    """The ring's battery state. Only the percentage's meaning is well understood."""

    percent: int
    charging_progress: int
    charging_recommended: int


def split_messages(data: bytes) -> list[Message]:
    """Split received bytes into messages, because the ring can send several at once.

    Leftover bytes too short to be a message are ignored, because rings sometimes add padding.
    """
    messages = []
    start = 0
    while start + HEADER_LENGTH <= len(data):
        contents_start = start + HEADER_LENGTH
        end = contents_start + data[start + 1]
        if end > len(data):
            break
        messages.append(Message(data[start], data[contents_start:end]))
        start = end
    if not messages:
        raise ValueError(f"no complete message in {len(data)} bytes")
    return messages


def read_nonce(message: Message) -> bytes | None:
    """Return the 15-byte login challenge."""
    if message.message_type != 0x2F or message.contents[:1] != b"\x2c":
        return None
    nonce = message.contents[1:]
    if len(nonce) != NONCE_LENGTH:
        raise ValueError(f"nonce must be {NONCE_LENGTH} bytes, got {len(nonce)}")
    return nonce


def read_login_result(message: Message) -> LoginResult | None:
    """Return the ring's verdict on our login answer."""
    if message.message_type != 0x2F or message.contents[:1] != b"\x2e":
        return None
    if len(message.contents) < 2:
        raise ValueError("login reply has no result byte")
    return LoginResult(message.contents[1])


def is_login_required(message: Message) -> bool:
    """Return whether the ring refused a command because we aren't logged in."""
    return message == Message(0x2F, b"\x2f\x01")


def read_key_installed(message: Message) -> bool | None:
    """Return whether the ring accepted a new key."""
    if message.message_type != 0x25:
        return None
    if not message.contents:
        raise ValueError("key reply has no status byte")
    return message.contents[0] == 0x00


def read_battery(message: Message) -> Battery | None:
    """Return the battery state."""
    if message.message_type != 0x0D:
        return None
    if len(message.contents) < 3:
        raise ValueError(f"battery reply must have at least 3 bytes, got {len(message.contents)}")
    percent, charging_progress, charging_recommended = message.contents[:3]
    if percent > 100:
        raise ValueError(f"battery percentage must be at most 100, got {percent}")
    return Battery(percent, charging_progress, charging_recommended)
