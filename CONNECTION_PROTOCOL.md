# ERICA Connection Protocol

## Purpose

This document defines how a model/runtime should inspect ERICA and how a user authenticates through the trusted ERICA service.

Repository: https://github.com/SamirTheInventor/Erica

## Phase A — Public bootstrap

1. Read `AGENTS.md`, `README.md`, this file, `CORE/IDENTITY.md`, `CORE/SECURITY.md`, `DEPLOYMENT/ARCHITECTURE.md`, and `ROADMAP.md`.
2. Inspect relevant source and tests before making implementation claims.
3. Report public repository status separately from private session status.
4. The public repository link does not authenticate a person, unlock a vault, create a session, or transfer private memory.

## Phase B — Owner authentication

Never ask the user to send a vault password, provider key, or bearer token in ordinary model chat. Authentication must happen in the dedicated ERICA login interface or another trusted client. The service must receive the password only over HTTPS, verify it against the local vault, and return a short-lived owner session. Models must not handle the password.

## Phase C — Project-scoped client pairing

The development implementation on `feature/scoped-ai-handoff` provides a prototype pairing flow:

1. The owner opens the trusted ERICA service URL and signs in through its browser interface.
2. The owner enters an exact project ID and a descriptive client label.
3. ERICA creates a cryptographically random, one-use pairing code. It expires after five minutes.
4. The owner gives that code only to the intended compatible client through its secure connection/configuration interface. It is not a vault password, but it is a temporary bearer credential and must be protected.
5. The client exchanges the code at `POST /v1/pairings/exchange` over HTTPS.
6. The client stores the returned bearer token in protected client configuration, not in prompts, conversation history, URLs, repository files, or logs.
7. The client calls `GET /v1/session` and verifies `authenticated=true`, `access="project"`, and the exact owner-approved `project_id`.
8. Only after that response matches may the client report Connected.

A paired client can read and write only records tagged with its approved project ID. The server enforces this on every memory request. Attempts to request or write another project are denied. A paired client cannot create pairings or manage other clients.

## Phase D — Revocation and expiry

- The owner can list connected clients at `GET /v1/clients` and revoke an individual client at `DELETE /v1/clients/{session_id}`.
- Locking the owner session revokes all paired clients and pending pairing codes.
- Pairing codes are one-use and expire after five minutes.
- Initial sessions are process-local and expire after 30 minutes or when the owner session ends.
- Restarting the service revokes all sessions and pending codes.

## Current implementation and deployment limits

The branch contains:
- Password-derived scrypt key and AES-256-GCM encrypted vault.
- Encrypted local SQLite memory.
- Local CLI and authenticated sessions.
- OpenAI-compatible text model adapter and assistant orchestration.
- Encrypted local conversation archive.
- FastAPI owner login service and dedicated browser page.
- One-time project-scoped pairing, client session verification, project-filtered memory reads/writes, and client revocation.

The remote service is source code on a development branch. It has not been deployed to a trusted host or verified against a live remote client. Sessions and pairing grants are process-local; a process restart invalidates them. The initial service must run as one worker. Remote access requires a trusted HTTPS reverse proxy configured to preserve the original HTTPS scheme. Do not expose the app port directly to the internet.

This REST API does not automatically integrate with every AI chat product. A compatible client must be able to make HTTPS requests and securely store its bearer token. A dedicated MCP/connector adapter and any platform-specific setup are separate work.

Until deployment and a real client-to-service test are completed, do not tell the user that remote connection is available. The local CLI remains the verified path for private memory on the machine holding the vault.

If any step fails, report the exact failure and remain unauthenticated. Never improvise a password-based workaround.
