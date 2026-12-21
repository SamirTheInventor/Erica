"""Remote ERICA session API with one-time, project-scoped client pairing."""
from __future__ import annotations

import asyncio
import hashlib
import os
import secrets
import threading
import time
import uuid
from contextlib import asynccontextmanager, suppress
from dataclasses import dataclass
from pathlib import Path

from fastapi import Depends, FastAPI, Header, HTTPException, Request, Response
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .core import EricaCore
from .vault import InvalidPassword, VaultError

SESSION_TTL_SECONDS = 30 * 60
PAIRING_TTL_SECONDS = 5 * 60
MAX_LOGIN_FAILURES = 5
LOGIN_WINDOW_SECONDS = 15 * 60
STATIC_DIR = Path(__file__).parent / "web"


@dataclass
class ActiveSession:
    core: EricaCore
    expires_at: float
    session_id: str
    owner: bool
    project_id: str | None = None
    client_label: str | None = None
    parent_key: str | None = None


@dataclass
class Pairing:
    project_id: str
    client_label: str
    expires_at: float
    parent_key: str


class LoginBody(BaseModel):
    password: str = Field(min_length=12, max_length=1024)


class PairingBody(BaseModel):
    project_id: str = Field(min_length=1, max_length=100)
    client_label: str = Field(min_length=1, max_length=80)


class ExchangeBody(BaseModel):
    code: str = Field(min_length=12, max_length=128)


class MemoryBody(BaseModel):
    content: str = Field(min_length=1, max_length=20_000)
    category: str = Field(default="general", min_length=1, max_length=80)
    project_id: str | None = Field(default=None, max_length=100)


class CorrectionBody(BaseModel):
    content: str = Field(min_length=1, max_length=20_000)


class SessionManager:
    """Process-local sessions; only hashes of bearer tokens and pairing codes are indexed."""

    def __init__(self, data_directory):
        self.data_directory = Path(data_directory)
        self._sessions: dict[str, ActiveSession] = {}
        self._pairings: dict[str, Pairing] = {}
        self._failures: dict[str, list[float]] = {}
        self._lock = threading.RLock()

    @staticmethod
    def _digest(value: str) -> str:
        return hashlib.sha256(value.encode("utf-8")).hexdigest()

    def _prune(self, now: float) -> None:
        expired_owners = []
        for key, item in list(self._sessions.items()):
            if item.expires_at <= now:
                self._sessions.pop(key, None)
                if item.owner:
                    expired_owners.append((key, item.core))
                elif item.parent_key not in self._sessions:
                    continue
        for key, core in expired_owners:
            core.close()
            for client_key, client in list(self._sessions.items()):
                if client.parent_key == key:
                    self._sessions.pop(client_key, None)
        for key, pairing in list(self._pairings.items()):
            if pairing.expires_at <= now or pairing.parent_key not in self._sessions:
                self._pairings.pop(key, None)
        for key, attempts in list(self._failures.items()):
            recent = [stamp for stamp in attempts if now - stamp < LOGIN_WINDOW_SECONDS]
            if recent:
                self._failures[key] = recent
            else:
                self._failures.pop(key, None)

    def cleanup_expired(self) -> None:
        with self._lock:
            self._prune(time.time())

    def close_all(self) -> None:
        with self._lock:
            closed = set()
            for item in self._sessions.values():
                if item.owner and item.session_id not in closed:
                    item.core.close()
                    closed.add(item.session_id)
            self._sessions.clear()
            self._pairings.clear()

    def _new_token(self) -> str:
        return secrets.token_urlsafe(32)

    def authenticate(self, password: str, client_key: str) -> str:
        now = time.time()
        with self._lock:
            self._prune(now)
            if len(self._failures.get(client_key, [])) >= MAX_LOGIN_FAILURES:
                raise HTTPException(429, "Too many failed login attempts. Try again later.")
            try:
                core = EricaCore.authenticate(self.data_directory, password)
            except (InvalidPassword, VaultError, OSError):
                self._failures.setdefault(client_key, []).append(now)
                raise HTTPException(401, "Authentication failed.") from None
            self._failures.pop(client_key, None)
            token = self._new_token()
            self._sessions[self._digest(token)] = ActiveSession(
                core=core,
                expires_at=now + SESSION_TTL_SECONDS,
                session_id=str(uuid.uuid4()),
                owner=True,
            )
            return token

    def create_pairing(self, owner: ActiveSession, code: str, project_id: str, client_label: str) -> None:
        with self._lock:
            parent_key = next(
                (key for key, value in self._sessions.items() if value is owner),
                None,
            )
            if not parent_key or not owner.owner:
                raise HTTPException(403, "Owner session required.")
            self._pairings[self._digest(code)] = Pairing(
                project_id=project_id,
                client_label=client_label,
                expires_at=time.time() + PAIRING_TTL_SECONDS,
                parent_key=parent_key,
            )

    def exchange_pairing(self, code: str) -> tuple[str, Pairing]:
        with self._lock:
            self._prune(time.time())
            pairing = self._pairings.pop(self._digest(code), None)
            if pairing is None:
                raise HTTPException(401, "Pairing code is invalid, expired, or already used.")
            owner = self._sessions.get(pairing.parent_key)
            if owner is None or not owner.owner:
                raise HTTPException(401, "Owner session is no longer active.")
            token = self._new_token()
            self._sessions[self._digest(token)] = ActiveSession(
                core=owner.core,
                expires_at=min(owner.expires_at, time.time() + SESSION_TTL_SECONDS),
                session_id=str(uuid.uuid4()),
                owner=False,
                project_id=pairing.project_id,
                client_label=pairing.client_label,
                parent_key=pairing.parent_key,
            )
            return token, pairing

    def get(self, token: str | None) -> ActiveSession:
        if not token:
            raise HTTPException(401, "A valid ERICA session is required.")
        key = self._digest(token)
        with self._lock:
            self._prune(time.time())
            item = self._sessions.get(key)
            if item is None:
                raise HTTPException(401, "Session is invalid or expired.")
            if not item.owner and item.parent_key not in self._sessions:
                self._sessions.pop(key, None)
                raise HTTPException(401, "The owner session has ended.")
            return item

    def clients(self, owner: ActiveSession) -> list[dict[str, str | int]]:
        with self._lock:
            if not owner.owner:
                raise HTTPException(403, "Owner session required.")
            owner_key = next((key for key, value in self._sessions.items() if value is owner), None)
            if owner_key is None:
                raise HTTPException(401, "Owner session is no longer active.")
            return [
                {
                    "session_id": item.session_id,
                    "client_label": item.client_label or "Unnamed client",
                    "project_id": item.project_id or "",
                    "expires_at": int(item.expires_at),
                }
                for item in self._sessions.values()
                if not item.owner and item.parent_key == owner_key
            ]

    def revoke_client(self, owner: ActiveSession, session_id: str) -> bool:
        with self._lock:
            if not owner.owner:
                raise HTTPException(403, "Owner session required.")
            owner_key = next((key for key, value in self._sessions.items() if value is owner), None)
            if owner_key is None:
                raise HTTPException(401, "Owner session is no longer active.")
            for key, item in list(self._sessions.items()):
                if not item.owner and item.session_id == session_id and item.parent_key == owner_key:
                    self._sessions.pop(key, None)
                    return True
            return False

    def revoke(self, token: str | None) -> None:
        if not token:
            return
        key = self._digest(token)
        with self._lock:
            item = self._sessions.pop(key, None)
            if item and item.owner:
                item.core.close()
                for client_key, client in list(self._sessions.items()):
                    if client.parent_key == key:
                        self._sessions.pop(client_key, None)
                for pairing_key, pairing in list(self._pairings.items()):
                    if pairing.parent_key == key:
                        self._pairings.pop(pairing_key, None)


def create_app(data_directory=None):
    root = Path(data_directory or os.environ.get("ERICA_DATA_DIR", Path.home() / ".erica"))
    manager = SessionManager(root)

    @asynccontextmanager
    async def lifespan(app):
        async def expire_sessions():
            while True:
                await asyncio.sleep(15)
                manager.cleanup_expired()
        task = asyncio.create_task(expire_sessions())
        try:
            yield
        finally:
            task.cancel()
            with suppress(asyncio.CancelledError):
                await task
            manager.close_all()

    app = FastAPI(title="ERICA Session Service", version="0.2.0",
                  docs_url=None, redoc_url=None, lifespan=lifespan)
    app.state.session_manager = manager

    @app.middleware("http")
    async def security_headers(request: Request, call_next):
        host = (request.url.hostname or "").lower()
        local = host in {"localhost", "127.0.0.1", "::1", "testserver"}
        if request.url.scheme != "https" and not local:
            return Response("HTTPS is required.", status_code=400)
        response = await call_next(request)
        for name, value in {
            "Cache-Control": "no-store",
            "Pragma": "no-cache",
            "X-Content-Type-Options": "nosniff",
            "X-Frame-Options": "DENY",
            "Referrer-Policy": "no-referrer",
            "Content-Security-Policy": "default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'",
        }.items():
            response.headers[name] = value
        return response

    def bearer(authorization: str | None = Header(default=None)):
        if not authorization:
            return None
        scheme, _, value = authorization.partition(" ")
        return value if scheme.lower() == "bearer" and value else None

    def authorized(token=Depends(bearer)):
        return manager.get(token)

    def owner_only(session=Depends(authorized)):
        if not session.owner:
            raise HTTPException(403, "Owner session required.")
        return session

    @app.get("/health")
    def health():
        return {"service": "ERICA", "status": "available", "authentication": "required"}

    @app.get("/")
    def index():
        return FileResponse(STATIC_DIR / "index.html")

    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

    @app.post("/v1/session", status_code=201)
    def create_session(body: LoginBody, request: Request):
        client = request.client.host if request.client else "unknown"
        token = manager.authenticate(body.password, client)
        return {"access_token": token, "token_type": "Bearer", "expires_in": SESSION_TTL_SECONDS}

    @app.get("/v1/session")
    def session_status(session=Depends(authorized)):
        return {
            "identity": session.core.IDENTITY,
            "authenticated": True,
            "memory": "unlocked",
            "access": "owner" if session.owner else "project",
            "project_id": session.project_id,
            "client_label": session.client_label,
            "expires_in": max(0, int(session.expires_at - time.time())),
        }

    @app.delete("/v1/session", status_code=204)
    def delete_session(token=Depends(bearer)):
        manager.revoke(token)
        return Response(status_code=204)

    @app.post("/v1/pairings", status_code=201)
    def create_pairing(body: PairingBody, session=Depends(owner_only)):
        code = secrets.token_urlsafe(18)
        manager.create_pairing(session, code, body.project_id, body.client_label)
        return {
            "pairing_code": code,
            "project_id": body.project_id,
            "client_label": body.client_label,
            "expires_in": PAIRING_TTL_SECONDS,
            "uses": 1,
        }

    @app.post("/v1/pairings/exchange", status_code=201)
    def exchange_pairing(body: ExchangeBody):
        token, pairing = manager.exchange_pairing(body.code)
        paired_session = manager.get(token)
        return {
            "access_token": token,
            "token_type": "Bearer",
            "expires_in": max(0, int(paired_session.expires_at - time.time())),
            "access": "project",
            "project_id": pairing.project_id,
            "client_label": pairing.client_label,
        }

    @app.get("/v1/clients")
    def list_clients(session=Depends(owner_only)):
        return {"clients": manager.clients(session)}

    @app.delete("/v1/clients/{session_id}", status_code=204)
    def revoke_client(session_id: str, session=Depends(owner_only)):
        if not manager.revoke_client(session, session_id):
            raise HTTPException(404, "Client session not found.")
        return Response(status_code=204)

    @app.get("/v1/memory")
    def list_memory(query: str | None = None, limit: int = 50,
                    project_id: str | None = None, include_superseded: bool = False,
                    session=Depends(authorized)):
        limit = max(1, min(limit, 100))
        if not session.owner:
            if project_id is not None and project_id != session.project_id:
                raise HTTPException(403, "This client is not authorized for that project.")
            project_id = session.project_id
        items = (
            session.core.memory.search(query, limit=limit, project_id=project_id,
                                       include_superseded=include_superseded)
            if query
            else session.core.memory.list(limit=limit, project_id=project_id,
                                          include_superseded=include_superseded)
        )
        return {"items": items, "project_id": project_id, "access": "owner" if session.owner else "project"}

    @app.post("/v1/memory", status_code=201)
    def save_memory(body: MemoryBody, session=Depends(authorized)):
        project_id = body.project_id
        if not session.owner:
            if project_id is not None and project_id != session.project_id:
                raise HTTPException(403, "This client is not authorized for that project.")
            project_id = session.project_id
        record_id = session.core.remember(
            body.content,
            category=body.category,
            source="remote-session",
            sensitivity="private",
            project_id=project_id,
        )
        return {"id": record_id, "status": "saved", "project_id": project_id}


    @app.post("/v1/memory/{record_id}/correct", status_code=201)
    def correct_memory(record_id: str, body: CorrectionBody, session=Depends(authorized)):
        current = session.core.memory.get(record_id)
        if current is None:
            raise HTTPException(404, "Memory record not found.")
        if not session.owner and current.get("project_id") != session.project_id:
            raise HTTPException(404, "Memory record not found.")
        if current.get("status", "current") == "superseded":
            raise HTTPException(409, "This memory record has already been superseded.")
        new_id = session.core.remember(
            body.content,
            category=current.get("category", "general"),
            source="owner-correction" if session.owner else "client-correction",
            sensitivity=current.get("sensitivity", "private"),
            project_id=current.get("project_id"),
        )
        if not session.core.memory.update(
            record_id,
            status="superseded",
            superseded_by=new_id,
        ):
            session.core.memory.delete(new_id)
            raise HTTPException(409, "Memory changed during correction. Retry after refreshing.")
        return {
            "status": "corrected",
            "superseded_id": record_id,
            "current_id": new_id,
            "project_id": current.get("project_id"),
        }

    return app


def main():
    import uvicorn
    host = os.environ.get("ERICA_SERVER_HOST", "127.0.0.1")
    if host not in {"127.0.0.1", "::1", "localhost"}:
        raise SystemExit("ERICA binds to localhost only; use a trusted HTTPS reverse proxy.")
    uvicorn.run(
        create_app(),
        host=host,
        port=int(os.environ.get("ERICA_SERVER_PORT", "8765")),
        proxy_headers=True,
        forwarded_allow_ips="127.0.0.1",
    )


if __name__ == "__main__":
    raise SystemExit(main())
