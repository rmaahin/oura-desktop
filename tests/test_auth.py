import pytest

from oura_desktop.protocol.auth import encrypt_nonce

# Published example from open_oura's auth.rs (known_answer_vector). This is not a real user's key.
EXAMPLE_KEY = bytes.fromhex("4431967d8bacc2659743142b68391d9a")
EXAMPLE_NONCE = bytes.fromhex("0e2d6a0a08c99b4365f458e6e97382")
EXAMPLE_ANSWER = bytes.fromhex("a38a8772d3acb6db5c2b516dd56987c8")


def test_published_login_example() -> None:
    assert encrypt_nonce(EXAMPLE_KEY, EXAMPLE_NONCE) == EXAMPLE_ANSWER


@pytest.mark.parametrize("length", [0, 15, 17, 32])
def test_rejects_wrong_key_length(length: int) -> None:
    with pytest.raises(ValueError, match="key must be 16 bytes"):
        encrypt_nonce(bytes(length), EXAMPLE_NONCE)


@pytest.mark.parametrize("length", [0, 14, 16])
def test_rejects_wrong_nonce_length(length: int) -> None:
    with pytest.raises(ValueError, match="nonce must be 15 bytes"):
        encrypt_nonce(EXAMPLE_KEY, bytes(length))


def test_error_does_not_reveal_key() -> None:
    short_key = EXAMPLE_KEY[:-1]
    with pytest.raises(ValueError) as error:
        encrypt_nonce(short_key, EXAMPLE_NONCE)
    assert short_key.hex() not in str(error.value)
    assert repr(short_key) not in str(error.value)
