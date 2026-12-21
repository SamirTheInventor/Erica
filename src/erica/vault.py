"""Password-derived encryption for ERICA's local private data.

The password is never written to disk. The derived AES key exists only in
memory while a Vault instance is unlocked. Keep the vault directory out of
version control and back it up securely.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import secrets
from pathlib import Path
from typing import Any

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

_FORMAT_VERSION = 1
_DEFAULT_SCRYPT_N = 2**15
_SCRYPT_R = 8
_SCRYPT_P = 1
_SCRYPT_MAXMEM = 128 * 1024 * 1024
_KEY_LENGTH = 32
_AAD = b"ERICA-VAULT-CHECK-v1"


class VaultError(Exception):
    """Base class for vault failures."""


class VaultAlreadyExists(VaultError):
    pass


class VaultLocked(VaultError):
    pass


class InvalidPassword(VaultError):
    pass


def _b64(data: bytes) -> str:
    return base64.b64encode(data).decode("ascii")


def _unb64(value: str) -> bytes:
    return base64.b64decode(value.encode("ascii"), validate=True)


def _derive_key(password: str, salt: bytes, n: int, r: int, p: int) -> bytes:
    """Derive a key with explicit resource limits for consistent runtime behavior."""
    return hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=n,
        r=r,
        p=p,
        maxmem=_SCRYPT_MAXMEM,
        dklen=_KEY_LENGTH,
    )


class Vault:
    """An unlocked AES-256-GCM vault; never serialize or log its key."""

    def __init__(self, key: bytes):
        if len(key) != _KEY_LENGTH:
            raise ValueError("Invalid vault key length")
        self._key: bytes | None = key

    @classmethod
    def create(cls, directory: str | Path, password: str) -> "Vault":
        if len(password) < 12:
            raise ValueError("Use a unique password with at least 12 characters.")
        root = Path(directory)
        root.mkdir(parents=True, exist_ok=True)
        metadata_path = root / "vault.json"
        if metadata_path.exists():
            raise VaultAlreadyExists("A vault already exists at this location.")
        salt = secrets.token_bytes(16)
        key = _derive_key(password, salt, _DEFAULT_SCRYPT_N, _SCRYPT_R, _SCRYPT_P)
        nonce = secrets.token_bytes(12)
        check = AESGCM(key).encrypt(nonce, b"ERICA-VAULT-UNLOCKED-v1", _AAD)
        metadata: dict[str, Any] = {
            "format_version": _FORMAT_VERSION,
            "kdf": "scrypt",
            "n": _DEFAULT_SCRYPT_N,
            "r": _SCRYPT_R,
            "p": _SCRYPT_P,
            "salt": _b64(salt),
            "check_nonce": _b64(nonce),
            "check_ciphertext": _b64(check),
        }
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
        fd = os.open(metadata_path, flags, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(metadata, handle, indent=2)
            handle.write("\n")
        return cls(key)

    @classmethod
    def unlock(cls, directory: str | Path, password: str) -> "Vault":
        metadata_path = Path(directory) / "vault.json"
        try:
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
            if metadata["format_version"] != _FORMAT_VERSION or metadata["kdf"] != "scrypt":
                raise VaultError("Unsupported vault format.")
            n, r, p = int(metadata["n"]), int(metadata["r"]), int(metadata["p"])
            # Reject hostile or accidental parameters before doing expensive KDF work.
            if n < 2**14 or n > 2**16 or n & (n - 1) or not 1 <= r <= 8 or not 1 <= p <= 2:
                raise VaultError("Vault KDF parameters are outside supported safety limits.")
            salt = _unb64(metadata["salt"])
            nonce = _unb64(metadata["check_nonce"])
            ciphertext = _unb64(metadata["check_ciphertext"])
            if len(salt) != 16 or len(nonce) != 12 or len(ciphertext) < 16:
                raise VaultError("Vault metadata is missing or invalid.")
            key = _derive_key(password, salt, n, r, p)
            AESGCM(key).decrypt(nonce, ciphertext, _AAD)
        except (FileNotFoundError, KeyError, ValueError, TypeError, json.JSONDecodeError):
            raise VaultError("Vault metadata is missing or invalid.") from None
        except Exception as exc:
            # InvalidTag and malformed encrypted data are deliberately generic.
            if exc.__class__.__name__ == "InvalidTag":
                raise InvalidPassword("Authentication failed.") from None
            if isinstance(exc, VaultError):
                raise
            raise VaultError("Unable to unlock the vault.") from None
        return cls(key)

    @property
    def is_unlocked(self) -> bool:
        return self._key is not None

    def encrypt(self, plaintext: bytes, *, associated_data: bytes) -> tuple[bytes, bytes]:
        if self._key is None:
            raise VaultLocked("Unlock ERICA before accessing private memory.")
        nonce = secrets.token_bytes(12)
        ciphertext = AESGCM(self._key).encrypt(nonce, plaintext, associated_data)
        return nonce, ciphertext

    def decrypt(self, nonce: bytes, ciphertext: bytes, *, associated_data: bytes) -> bytes:
        if self._key is None:
            raise VaultLocked("Unlock ERICA before accessing private memory.")
        try:
            return AESGCM(self._key).decrypt(nonce, ciphertext, associated_data)
        except Exception:
            raise VaultError("Encrypted data failed authentication.") from None

    def lock(self) -> None:
        # Python cannot guarantee zeroization of immutable bytes; dropping the
        # reference limits lifetime but is not a hardware-backed secure erase.
        self._key = None
