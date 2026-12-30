import pytest

from oura_desktop.protocol.allowlist import CommandNotAllowedError, check_allowed
from oura_desktop.protocol.commands import (
    auth_nonce_request,
    authenticate_request,
    battery_request,
    set_auth_key_request,
)


def test_allows_battery() -> None:
    check_allowed(battery_request())


def test_refuses_160102() -> None:
    with pytest.raises(CommandNotAllowedError):
        check_allowed(bytes.fromhex("160102"))


def test_allows_auth_nonce() -> None:
    check_allowed(auth_nonce_request())


def test_refuses_empty_message() -> None:
    with pytest.raises(CommandNotAllowedError):
        check_allowed(b"")


def test_allows_login_answer() -> None:
    check_allowed(authenticate_request(bytes(16)))


def test_refuses_short_login_answer() -> None:
    with pytest.raises(CommandNotAllowedError):
        check_allowed(authenticate_request(bytes(16))[:-1])


def test_refuses_long_login_answer() -> None:
    with pytest.raises(CommandNotAllowedError):
        check_allowed(authenticate_request(bytes(16)) + b"\x00")


def test_refuses_set_auth_key() -> None:
    with pytest.raises(CommandNotAllowedError):
        check_allowed(set_auth_key_request(bytes(16)))
