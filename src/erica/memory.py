"""Encrypted SQLite memory store. Record contents are encrypted at rest."""
from __future__ import annotations

import json
import os
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

from .vault import Vault, VaultLocked

_AAD_PREFIX = b"ERICA-MEMORY-v1:"


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


class MemoryStore:
    def __init__(self, database: str | Path, vault: Vault):
        if not vault.is_unlocked:
            raise VaultLocked("Unlock ERICA before opening private memory.")
        self.path = Path(database)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        existed = self.path.exists()
        self._vault = vault
        self._db = sqlite3.connect(self.path)
        self._db.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                id TEXT PRIMARY KEY,
                created_at TEXT NOT NULL,
                nonce BLOB NOT NULL,
                ciphertext BLOB NOT NULL
            )
        """)
        self._db.commit()
        if not existed:
            try:
                os.chmod(self.path, 0o600)
            except OSError:
                pass

    def add(
        self,
        content: str,
        *,
        category: str = "general",
        source: str = "user",
        confidence: float = 1.0,
        sensitivity: str = "normal",
    ) -> str:
        if not content.strip():
            raise ValueError("Memory content cannot be empty.")
        if not 0.0 <= confidence <= 1.0:
            raise ValueError("Confidence must be between 0 and 1.")
        record_id = str(uuid.uuid4())
        created_at = _now()
        payload: dict[str, Any] = {
            "content": content,
            "category": category,
            "source": source,
            "confidence": confidence,
            "sensitivity": sensitivity,
        }
        aad = _AAD_PREFIX + record_id.encode("ascii")
        nonce, ciphertext = self._vault.encrypt(
            json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            associated_data=aad,
        )
        with self._db:
            self._db.execute(
                "INSERT INTO memories(id, created_at, nonce, ciphertext) VALUES (?, ?, ?, ?)",
                (record_id, created_at, nonce, ciphertext),
            )
        return record_id

    def _decode(self, row: tuple[Any, ...]) -> dict[str, Any]:
        record_id, created_at, nonce, ciphertext = row
        aad = _AAD_PREFIX + record_id.encode("ascii")
        raw = self._vault.decrypt(nonce, ciphertext, associated_data=aad)
        payload = json.loads(raw.decode("utf-8"))
        return {"id": record_id, "created_at": created_at, **payload}

    def list(self, *, category: str | None = None, limit: int = 100) -> list[dict[str, Any]]:
        rows: Iterable[tuple[Any, ...]] = self._db.execute(
            "SELECT id, created_at, nonce, ciphertext FROM memories ORDER BY created_at DESC"
        ).fetchall()
        results = [self._decode(row) for row in rows]
        if category:
            results = [item for item in results if item["category"] == category]
        return results[:max(0, limit)]

    def search(self, query: str, *, limit: int = 20) -> list[dict[str, Any]]:
        needle = query.casefold().strip()
        if not needle:
            return []
        matches = [
            item for item in self.list(limit=10000)
            if needle in item["content"].casefold()
        ]
        return matches[:max(0, limit)]

    def close(self) -> None:
        self._db.close()

    def __enter__(self) -> "MemoryStore":
        return self

    def __exit__(self, *_: object) -> None:
        self.close()
