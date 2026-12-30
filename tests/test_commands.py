import pytest

from oura_desktop.protocol.commands import (
    auth_nonce_request,
    authenticate_request,
    battery_request,
    build_message,
    set_auth_key_request,
)

# Expected bytes come from open_oura's docs/horizon-ring3-protocol-cheatsheet.md.
# The key and answer are open_oura's published login example, not a real user's.
EXAMPLE_KEY = bytes.fromhex("4431967d8bacc2659743142b68391d9a")
EXAMPLE_ANSWER = bytes.fromhex("a38a8772d3acb6db5c2b516dd56987c8")


def test_battery_request() -> None:
    assert battery_request() == bytes.fromhex("0c00")


def test_auth_nonce_request() -> None:
    assert auth_nonce_request() == bytes.fromhex("2f012b")


def test_authenticate_request() -> None:
    assert authenticate_request(EXAMPLE_ANSWER) == bytes.fromhex("2f112d") + EXAMPLE_ANSWER


def test_set_auth_key_request() -> None:
    assert set_auth_key_request(EXAMPLE_KEY) == bytes.fromhex("2410") + EXAMPLE_KEY


@pytest.mark.parametrize("length", [0, 15, 17])
def test_rejects_wrong_answer_length(length: int) -> None:
    with pytest.raises(ValueError, match="answer must be 16 bytes"):
        authenticate_request(bytes(length))


@pytest.mark.parametrize("length", [0, 15, 17])
def test_rejects_wrong_key_length(length: int) -> None:
    with pytest.raises(ValueError, match="key must be 16 bytes"):
        set_auth_key_request(bytes(length))


def test_message_contents_can_be_255_bytes() -> None:
    assert build_message(0x01, bytes(255))[:2] == bytes([0x01, 0xFF])


def test_rejects_contents_too_long_for_length_byte() -> None:
    with pytest.raises(ValueError, match="at most 255 bytes"):
        build_message(0x01, bytes(256))
