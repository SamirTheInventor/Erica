# ERICA Connection Protocol

## Purpose

This document defines how a model/runtime should inspect ERICA and how a user authenticates through the trusted ERICA service.

Repository: https://github.com/SamirTheInventor/Erica

## Phase A — Public bootstrap

1. Read `AGENTS.md`, `README.md`, this file, `CORE/IDENTITY.md`, `CORE/SECURITY.md`, `DEPLOYMENT/ARCHITECTURE.md`, and `ROADMAP.md`.
2. Inspect relevant source and tests before making implementation claims.
3. Report public repository status separately from private session status.
4. The public repository link does not authenticate a person, unlock a vault, create a session, or transfer private memory.

## Phase B — Trusted authentication

Never ask the user to send a vault password, provider key, or bearer token in ordinary model chat. Authentication must happen in the dedicated ERICA login interface or another trusted client. The service must receive the password only over HTTPS, verify it against the local vault, and return a short-lived scoped session result. Models must not handle the password.

## Current implementation status

The local foundation includes:
- Password-derived scrypt key and AES-256-GCM encrypted vault.
- Encrypted local SQLite memory.
- Local CLI and authenticated sessions.
- OpenAI-compatible text model adapter and assistant orchestration.
- Encrypted local conversation archive.

The `feature/remote-session-service` development branch adds:
- FastAPI session service and dedicated browser login page.
- Vault authentication through the service.
- Short-lived random bearer tokens, with token digests stored in the process-local session index.
- Authenticated memory list/search and write endpoints.
- Logout/revocation and periodic expiration cleanup.
- Loopback-only default listener and rejection of remote plaintext HTTP.

## Important deployment limitation

The remote service is source code on a development branch. It has not yet been deployed to a trusted host or verified against a live remote client. Sessions and login throttling are process-local; a process restart invalidates sessions and resets the throttle. The initial service must run as one worker. Remote access requires a trusted HTTPS reverse proxy configured to preserve the original HTTPS scheme. Do not expose the app port directly to the internet.

Therefore, until the service is deployed and its end-to-end authentication flow is tested, do not tell the user that remote connection is available. The local CLI remains the verified path for private memory on the machine holding the vault.

## Future connection sequence

1. Runtime reads public bootstrap instructions and verifies the supported ERICA version.
2. User opens the trusted ERICA login page, not an AI chat.
3. User enters the vault password into that page over HTTPS.
4. ERICA verifies the credential and issues a scoped session.
5. Runtime receives the session result and only the authorized context/tools.
6. ERICA reports exactly what was authenticated and what data is available.
7. Logout, expiry, or service shutdown revokes the session and locks the vault handle.

If any step fails, report the exact failure and remain unauthenticated. Never improvise a password-based workaround.
