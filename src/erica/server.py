"""Remote ERICA session API. Deploy only behind a trusted HTTPS reverse proxy."""
from __future__ import annotations

import hashlib
import hmac
import os
import secrets
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from fastapi import Depends, FastAPI, Header, HTTPException, Request, Response
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .core import EricaCore
from .vault import InvalidPassword, VaultError

SESSION_TTL_SECONDS = 30 * 60
MAX_LOGIN_FAILURES = 5
LOGIN_WINDOW_SECONDS = 15 * 60
STATIC_DIR = Path(__file__).parent / "web"


@dataclass
class ActiveSession:
    core: EricaCore
    expires_at: float


class LoginBody(BaseModel):
    password: str = Field(min_length=12, max_length=1024)


class MemoryBody(BaseModel):
    content: str = Field(min_length=1, max_length=20_000)
    category: str = Field(default="general", min_length=1, max_length=80)


class SessionManager:
    """Process-local sessions. Tokens are random; only SHA-256 digests are indexed."""

    def __init__(self, data_directory: str | Path):
        self.data_directory = Path(data_directory)
        self._sessions: dict[str, ActiveSession] = {}
        self._failures: dict[str, list[float]] = {}
        self._lock = threading.RLock()

    @staticmethod
    def _digest(token: str) -> str:
        return hashlib.sha256(token.encode("utf-8")).hexdigest()

    def _prune(self, now: float) -> None:
        expired = [key for key, session in self._sessions.items() if session.expires_at <= now]
        for key in expired:
            self._sessions.pop(key).core.close()
        for key, attempts in list(self._failures.items()):
            recent = [stamp for stamp in attempts if now - stamp < LOGIN_WINDOW_SECONDS]
            if recent:
                self._failures[key] = recent
            else:
                self._failures.pop(key, None)

    def authenticate(self, password: str, client_key: str) -> tuple[str, int]:
        now = time.time()
        with self._lock:
            self._prune(now)
            attempts = self._failures.get(client_key, [])
            if len(attempts) >= MAX_LOGIN_FAILURES:
                raise HTTPException(status_code=429, detail="Too many failed login attempts. Try again later.")
            try:
                core = EricaCore.authenticate(self.data_directory, password)
            except (InvalidPassword, VaultError, OSError):
                self._failures.setdefault(client_key, []).append(now)
                raise HTTPException(status_code=401, detail="Authentication failed.") from None
            self._failures.pop(client_key, None)
            token = secrets.token_urlsafe(32)
            self._sessions[self._digest(token)] = ActiveSession(
                core=core, expires_at=now + SESSION_TTL_SECONDS
            )
            return token, SESSION_TTL_SECONDS

    def get(self, token: str | None) -> ActiveSession:
        if not token:
            raise HTTPException(status_code=401, detail="A valid ERICA session is required.")
        now = time.time()
        key = self._digest(token)
        with self._lock:
            self._prune(now)
            session = self._sessions.get(key)
            if session is None:
                raise HTTPException(status_code=401, detail="Session is invalid or expired.")
            return session

    def revoke(self, token: str | None) -> None:
        if not token:
            return
        with self._lock:
            session = self._sessions.pop(self._digest(token), None)
            if session:
                session.core.close()


def create_app(data_directory: str | Path | None = None) -> FastAPI:
    root = Path(data_directory or os.environ.get("ERICA_DATA_DIR", Path.home() / ".erica"))
    manager = SessionManager(root)
    app = FastAPI(title="ERICA Session Service", version="0.1.0", docs_url=None, redoc_url=None)
    app.state.session_manager = manager

    @app.middleware("http")
    async def security_and_transport(request: Request, call_next):
        host = (request.url.hostname or "").lower()
        local = host in {"localhost", "127.0.0.1", "::1"}
        if request.url.scheme != "https" and not local:
            return Response("HTTPS is required.", status_code=400)
        response = await call_next(request)
        response.headers["Cache-Control"] = "no-store"
        response.headers["Pragma"] = "no-cache"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Content-Security-Policy"] = "default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'"
        return response

    def bearer(authorization: str | None = Header(default=None)) -> str | None:
        if not authorization:
            return None
        scheme, _, value = authorization.partition(" ")
        if scheme.lower() != "bearer" or not value:
            return None
        return value

    def current_session(token: str | None = Depends(bearer)) -> ActiveSession:
        return manager.get(token)

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"service": "ERICA", "status": "available", "authentication": "required"}

    @app.get("/")
    def login_page():
        return FileResponse(STATIC_DIR / "index.html")

    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

    @app.post("/v1/session", status_code=201)
    def create_session(body: LoginBody, request: Request) -> dict[str, Any]:
        # The password is accepted only by this dedicated interface/API, never model chat.
        client_key = request.client.host if request.client else "unknown"
        token, ttl = manager.authenticate(body.password, client_key)
        return {"access_token": token, "token_type": "Bearer", "expires_in": ttl}

    @app.get("/v1/session")
    def session_status(session: ActiveSession = Depends(current_session)) -> dict[str, Any]:
        return {
            "identity": session.core.IDENTITY,
            "authenticated": True,
            "memory": "unlocked",
            "expires_in": max(0, int(session.expires_at - time.time())),
        }

    @app.delete("/v1/session", status_code=204)
    def delete_session(token: str | None = Depends(bearer)) -> Response:
        manager.revoke(token)
        return Response(status_code=204)

    @app.get("/v1/memory")
    def list_memory(
        query: str | None = None,
        limit: int = 50,
        session: ActiveSession = Depends(current_session),
    ) -> dict[str, Any]:
        limit = max(1, min(limit, 100))
        records = session.core.recall(query)[:limit] if query else session.core.memory.list(limit=limit)
        return {"items": records}

    @app.post("/v1/memory", status_code=201)
    def save_memory(body: MemoryBody, session: ActiveSession = Depends(current_session)) -> dict[str, str]:
        record_id = session.core.remember(
            body.content,
            category=body.category,
            source="remote-session",
            sensitivity="private",
        )
        return {"id": record_id, "status": "saved"}

    return app


def main() -> int:
    import uvicorn

    host = os.environ.get("ERICA_SERVER_HOST", "127.0.0.1")
    port = int(os.environ.get("ERICA_SERVER_PORT", "8765"))
    data_dir = os.environ.get("ERICA_DATA_DIR", str(Path.home() / ".erica"))
    if host not in {"127.0.0.1", "::1", "localhost"}:
        raise SystemExit("For safety, ERICA binds to localhost. Put a trusted HTTPS reverse proxy in front of it.")
    uvicorn.run(create_app(data_dir), host=host, port=port, proxy_headers=True, forwarded_allow_ips="127.0.0.1")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
