"""ERICA CORE session: identity and private memory behind an unlocked vault."""
from __future__ import annotations

from pathlib import Path

from .memory import MemoryStore
from .vault import Vault


class EricaCore:
    IDENTITY = "ERICA — persistent personal intelligence"

    def __init__(self, data_directory: str | Path, vault: Vault):
        self.data_directory = Path(data_directory)
        self.vault = vault
        self.memory = MemoryStore(self.data_directory / "memory.sqlite3", vault)

    @classmethod
    def authenticate(cls, data_directory: str | Path, password: str) -> "EricaCore":
        vault = Vault.unlock(data_directory, password)
        return cls(data_directory, vault)

    def status(self) -> dict[str, str]:
        return {
            "identity": self.IDENTITY,
            "authorization": "verified",
            "memory": "unlocked",
            "runtime": "local-foundation",
        }

    def remember(self, content: str, **metadata: object) -> str:
        return self.memory.add(content, **metadata)

    def recall(self, query: str) -> list[dict[str, object]]:
        return self.memory.search(query)

    def correct(self, record_id: str, content: str) -> bool:
        return self.memory.update(record_id, content=content)

    def forget(self, record_id: str) -> bool:
        return self.memory.delete(record_id)

    def close(self) -> None:
        self.memory.close()
        self.vault.lock()

    def __enter__(self) -> "EricaCore":
        return self

    def __exit__(self, *_: object) -> None:
        self.close()
