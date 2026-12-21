"""Remote ERICA session API. Keep behind a trusted HTTPS reverse proxy."""
from __future__ import annotations
import asyncio, hashlib, os, secrets, threading, time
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
    """Process-local sessions. Only hashes of random bearer tokens are indexed."""
    def __init__(self, data_directory):
        self.data_directory = Path(data_directory)
        self._sessions = {}
        self._failures = {}
        self._lock = threading.RLock()

    @staticmethod
    def _digest(token):
        return hashlib.sha256(token.encode("utf-8")).hexdigest()

    def _prune(self, now):
        for key, item in list(self._sessions.items()):
            if item.expires_at <= now:
                self._sessions.pop(key).core.close()
        for key, attempts in list(self._failures.items()):
            recent = [stamp for stamp in attempts if now-stamp < LOGIN_WINDOW_SECONDS]
            if recent: self._failures[key] = recent
            else: self._failures.pop(key, None)

    def cleanup_expired(self):
        with self._lock: self._prune(time.time())

    def close_all(self):
        with self._lock:
            for item in self._sessions.values(): item.core.close()
            self._sessions.clear()

    def authenticate(self, password, client_key):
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
            token = secrets.token_urlsafe(32)
            self._sessions[self._digest(token)] = ActiveSession(core, now+SESSION_TTL_SECONDS)
            return token

    def get(self, token):
        if not token: raise HTTPException(401, "A valid ERICA session is required.")
        key = self._digest(token)
        with self._lock:
            self._prune(time.time())
            item = self._sessions.get(key)
            if item is None: raise HTTPException(401, "Session is invalid or expired.")
            return item

    def revoke(self, token):
        if token:
            with self._lock:
                item = self._sessions.pop(self._digest(token), None)
                if item: item.core.close()

def create_app(data_directory=None):
    root = Path(data_directory or os.environ.get("ERICA_DATA_DIR", Path.home()/".erica"))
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
            with suppress(asyncio.CancelledError): await task
            manager.close_all()

    app = FastAPI(title="ERICA Session Service", version="0.1.0",
                  docs_url=None, redoc_url=None, lifespan=lifespan)
    app.state.session_manager = manager

    @app.middleware("http")
    async def security_headers(request: Request, call_next):
        host = (request.url.hostname or "").lower()
        local = host in {"localhost", "127.0.0.1", "::1"}
        if request.url.scheme != "https" and not local:
            return Response("HTTPS is required.", status_code=400)
        response = await call_next(request)
        for name, value in {
            "Cache-Control":"no-store", "Pragma":"no-cache",
            "X-Content-Type-Options":"nosniff", "X-Frame-Options":"DENY",
            "Referrer-Policy":"no-referrer",
            "Content-Security-Policy":"default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'"
        }.items(): response.headers[name] = value
        return response

    def bearer(authorization: str | None = Header(default=None)):
        if not authorization: return None
        scheme, _, value = authorization.partition(" ")
        return value if scheme.lower() == "bearer" and value else None

    def authorized(token=Depends(bearer)):
        return manager.get(token)

    @app.get("/health")
    def health():
        return {"service":"ERICA", "status":"available", "authentication":"required"}

    @app.get("/")
    def index(): return FileResponse(STATIC_DIR/"index.html")

    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

    @app.post("/v1/session", status_code=201)
    def create_session(body: LoginBody, request: Request):
        client = request.client.host if request.client else "unknown"
        token = manager.authenticate(body.password, client)
        return {"access_token":token, "token_type":"Bearer", "expires_in":SESSION_TTL_SECONDS}

    @app.get("/v1/session")
    def session_status(session=Depends(authorized)):
        return {"identity":session.core.IDENTITY, "authenticated":True,
                "memory":"unlocked", "expires_in":max(0,int(session.expires_at-time.time()))}

    @app.delete("/v1/session", status_code=204)
    def delete_session(token=Depends(bearer)):
        manager.revoke(token)
        return Response(status_code=204)

    @app.get("/v1/memory")
    def list_memory(query: str | None = None, limit: int = 50, session=Depends(authorized)):
        limit = max(1,min(limit,100))
        items = session.core.recall(query)[:limit] if query else session.core.memory.list(limit=limit)
        return {"items":items}

    @app.post("/v1/memory", status_code=201)
    def save_memory(body: MemoryBody, session=Depends(authorized)):
        record_id = session.core.remember(body.content, category=body.category,
            source="remote-session", sensitivity="private")
        return {"id":record_id, "status":"saved"}

    return app

def main():
    import uvicorn
    host = os.environ.get("ERICA_SERVER_HOST", "127.0.0.1")
    if host not in {"127.0.0.1", "::1", "localhost"}:
        raise SystemExit("ERICA binds to localhost only; use a trusted HTTPS reverse proxy.")
    uvicorn.run(create_app(), host=host, port=int(os.environ.get("ERICA_SERVER_PORT","8765")),
        proxy_headers=True, forwarded_allow_ips="127.0.0.1")

if __name__ == "__main__":
    raise SystemExit(main())
