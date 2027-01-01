import pytest

from oura_desktop.protocol.replies import (
    Battery,
    LoginResult,
    Message,
    is_login_required,
    read_battery,
    read_key_installed,
    read_login_result,
    read_nonce,
    split_messages,
)


def from_hex(text: str) -> Message:
    """Turn hex text holding exactly one message into a Message."""
    messages = split_messages(bytes.fromhex(text))
    assert len(messages) == 1
    return messages[0]


# Published examples from open_oura's Rust tests and Gen 3 notes.


def test_splits_two_messages() -> None:
    assert split_messages(bytes.fromhex("0d0639000000360f290100")) == [
        Message(0x0D, bytes.fromhex("39000000360f")),
        Message(0x29, b"\x00"),
    ]


def test_reads_battery() -> None:
    assert read_battery(from_hex("0d0659000001f00f")) == Battery(89, 0, 0)


def test_reads_key_installed() -> None:
    assert read_key_installed(from_hex("250100")) is True


def test_reads_login_required() -> None:
    assert is_login_required(from_hex("2f022f01"))


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("2f022e00", LoginResult.SUCCESS),
        ("2f022e01", LoginResult.WRONG_ANSWER),
        ("2f022e02", LoginResult.NO_KEY_INSTALLED),
        ("2f022e03", LoginResult.NOT_ORIGINAL_DEVICE),
    ],
)
def test_reads_login_result(text: str, expected: LoginResult) -> None:
    assert read_login_result(from_hex(text)) is expected


# Our own made-up examples.


def test_reads_nonce() -> None:
    assert read_nonce(from_hex("2f102c0e2d6a0a08c99b4365f458e6e97382")) == bytes.fromhex(
        "0e2d6a0a08c99b4365f458e6e97382"
    )


def test_reads_key_refused() -> None:
    assert read_key_installed(from_hex("250101")) is False


def test_ignores_padding_after_a_message() -> None:
    assert split_messages(bytes.fromhex("25010000")) == [Message(0x25, b"\x00")]


@pytest.mark.parametrize("text", ["", "0d", "0d0659"])
def test_refuses_incomplete_message(text: str) -> None:
    with pytest.raises(ValueError, match="no complete message"):
        split_messages(bytes.fromhex(text))


def test_other_replies_give_none() -> None:
    battery = from_hex("0d0659000001f00f")
    login = from_hex("2f022e00")
    assert read_nonce(login) is None
    assert read_nonce(battery) is None
    assert read_login_result(battery) is None
    assert read_key_installed(battery) is None
    assert read_battery(login) is None
    assert not is_login_required(login)


def test_refuses_damaged_replies() -> None:
    with pytest.raises(ValueError, match="nonce must be 15 bytes"):
        read_nonce(from_hex("2f022c00"))
    with pytest.raises(ValueError, match="no result byte"):
        read_login_result(from_hex("2f012e"))
    with pytest.raises(ValueError, match="7 is not a valid LoginResult"):
        read_login_result(from_hex("2f022e07"))
    with pytest.raises(ValueError, match="no status byte"):
        read_key_installed(from_hex("2500"))
    with pytest.raises(ValueError, match="at least 3 bytes"):
        read_battery(from_hex("0d0159"))
    with pytest.raises(ValueError, match="at most 100"):
        read_battery(from_hex("0d03ff0000"))
