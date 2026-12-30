"""Builds the bytes of ring commands. Nothing here sends them.

Ported from open_oura (MIT), crates/oura-protocol/src/protocol.rs at ef5d6c3.
See THIRD_PARTY_NOTICES.md.
"""

from oura_desktop.protocol.auth import KEY_LENGTH

ANSWER_LENGTH = 16
MAX_CONTENTS_LENGTH = 255


def build_message(message_type: int, contents: bytes = b"") -> bytes:
    """Return the message as type byte, length byte, then contents."""
    if len(contents) > MAX_CONTENTS_LENGTH:
        raise ValueError(f"contents must be at most {MAX_CONTENTS_LENGTH} bytes, got {len(contents)}")
    return bytes([message_type, len(contents)]) + contents


def battery_request() -> bytes:
    """Ask for the battery level."""
    return build_message(0x0C)


def auth_nonce_request() -> bytes:
    """Ask for a login challenge (nonce)."""
    return build_message(0x2F, b"\x2b")


def authenticate_request(answer: bytes) -> bytes:
    """Send the encrypted nonce to log in."""
    if len(answer) != ANSWER_LENGTH:
        raise ValueError(f"answer must be {ANSWER_LENGTH} bytes, got {len(answer)}")
    return build_message(0x2F, b"\x2d" + answer)


def set_auth_key_request(key: bytes) -> bytes:
    """Install a key on a ring that has none.

    This changes the ring, so ask the user before sending it. The result contains the key: never print or log it.
    """
    if len(key) != KEY_LENGTH:
        raise ValueError(f"key must be {KEY_LENGTH} bytes, got {len(key)}")
    return build_message(0x24, key)
