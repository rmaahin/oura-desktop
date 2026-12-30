"""Login encryption for the ring.

Ported from open_oura (MIT), crates/oura-protocol/src/auth.rs at ef5d6c3.
See THIRD_PARTY_NOTICES.md.
"""

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.padding import PKCS7

KEY_LENGTH = 16
NONCE_LENGTH = 15


def encrypt_nonce(key: bytes, nonce: bytes) -> bytes:
    """Encrypt the ring's 15-byte login challenge into the 16-byte answer.

    ECB is the mode the ring requires. It isn't a good choice for encrypting other data.
    """
    # Error messages give lengths only, so the key can never end up in a log.
    if len(key) != KEY_LENGTH:
        raise ValueError(f"key must be {KEY_LENGTH} bytes, got {len(key)}")
    if len(nonce) != NONCE_LENGTH:
        raise ValueError(f"nonce must be {NONCE_LENGTH} bytes, got {len(nonce)}")

    padder = PKCS7(algorithms.AES128.block_size).padder()
    block = padder.update(nonce) + padder.finalize()

    encryptor = Cipher(algorithms.AES128(key), modes.ECB()).encryptor()
    return encryptor.update(block) + encryptor.finalize()
