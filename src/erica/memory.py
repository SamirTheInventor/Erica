"""Encrypted SQLite memory store. Record contents are encrypted at rest."""
from __future__ import annotations

import json
import os
import sqlite3
import threading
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
        self._lock = threading.RLock()
        # A remote session can authenticate in one request thread and use the
        # same unlocked store in another. Serialize access through this lock.
        self._db = sqlite3.connect(self.path, check_same_thread=False)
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

    def _encode(self, record_id: str, payload: dict[str, Any]) -> tuple[bytes, bytes]:
        aad = _AAD_PREFIX + record_id.encode("ascii")
        return self._vault.encrypt(
            json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            associated_data=aad,
        )

    def add(
        self,
        content: str,
        *,
        category: str = "general",
        source: str = "user",
        confidence: float = 1.0,
        sensitivity: str = "normal",
        project_id: str | None = None,
        status: str = "current",
        superseded_by: str | None = None,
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
            "project_id": project_id,
            "status": status,
            "superseded_by": superseded_by,
        }
        nonce, ciphertext = self._encode(record_id, payload)
        with self._lock, self._db:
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
        payload.setdefault("project_id", None)
        payload.setdefault("status", "current")
        payload.setdefault("superseded_by", None)
        return {"id": record_id, "created_at": created_at, **payload}

    def get(self, record_id: str) -> dict[str, Any] | None:
        with self._lock:
            row = self._db.execute(
                "SELECT id, created_at, nonce, ciphertext FROM memories WHERE id = ?",
                (record_id,),
            ).fetchone()
            return self._decode(row) if row else None

    def update(
        self,
        record_id: str,
        *,
        content: str | None = None,
        category: str | None = None,
        source: str | None = None,
        confidence: float | None = None,
        sensitivity: str | None = None,
        project_id: str | None = None,
        status: str | None = None,
        superseded_by: str | None = None,
    ) -> bool:
        with self._lock:
            row = self._db.execute(
                "SELECT id, created_at, nonce, ciphertext FROM memories WHERE id = ?",
                (record_id,),
            ).fetchone()
            if row is None:
                return False
            current = self._decode(row)
            if content is not None:
                if not content.strip():
                    raise ValueError("Memory content cannot be empty.")
                current["content"] = content
            if category is not None:
                current["category"] = category
            if source is not None:
                current["source"] = source
            if confidence is not None:
                if not 0.0 <= confidence <= 1.0:
                    raise ValueError("Confidence must be between 0 and 1.")
                current["confidence"] = confidence
            if sensitivity is not None:
                current["sensitivity"] = sensitivity
            if project_id is not None:
                current["project_id"] = project_id
            if status is not None:
                current["status"] = status
            if superseded_by is not None:
                current["superseded_by"] = superseded_by
            payload = {
                key: current[key]
                for key in ("content", "category", "source", "confidence", "sensitivity",
                            "project_id", "status", "superseded_by")
            }
            nonce, ciphertext = self._encode(record_id, payload)
            with self._db:
                self._db.execute(
                    "UPDATE memories SET nonce = ?, ciphertext = ? WHERE id = ?",
                    (nonce, ciphertext, record_id),
                )
            return True

    def delete(self, record_id: str) -> bool:
        with self._lock, self._db:
            cursor = self._db.execute("DELETE FROM memories WHERE id = ?", (record_id,))
            return cursor.rowcount > 0

    def list(
        self,
        *,
        category: str | None = None,
        limit: int = 100,
        project_id: str | None = None,
        include_superseded: bool = True,
    ) -> list[dict[str, Any]]:
        with self._lock:
            rows: Iterable[tuple[Any, ...]] = self._db.execute(
                "SELECT id, created_at, nonce, ciphertext FROM memories ORDER BY created_at DESC"
            ).fetchall()
            results = [self._decode(row) for row in rows]
            if category:
                results = [item for item in results if item["category"] == category]
            if project_id is not None:
                results = [item for item in results if item.get("project_id") == project_id]
            if not include_superseded:
                results = [item for item in results if item.get("status") != "superseded"]
            return results[:max(0, limit)]

    def search(
        self,
        query: str,
        *,
        limit: int = 20,
        project_id: str | None = None,
        include_superseded: bool = False,
    ) -> list[dict[str, Any]]:
        needle = query.casefold().strip()
        if not needle:
            return []
        matches = [
            item for item in self.list(limit=10000, project_id=project_id,
                                       include_superseded=include_superseded)
            if needle in item["content"].casefold()
        ]
        return matches[:max(0, limit)]

    def close(self) -> None:
        with self._lock:
            self._db.close()

    def __enter__(self) -> "MemoryStore":
        return self

    def __exit__(self, *_: object) -> None:
        self.close()
