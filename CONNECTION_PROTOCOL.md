# ERICA Connection Protocol

## Phase A — Public bootstrap

1. Read `AGENTS.md`, `README.md`, this file, `CORE/IDENTITY.md`, `CORE/SECURITY.md`, `DEPLOYMENT/ARCHITECTURE.md`, and `ROADMAP.md`.
2. Inspect source and tests before making implementation claims.
3. Report repository status separately from private session status.
4. The public repository link does not authenticate a person or transfer private memory.

## Phase B — Owner authentication

Never ask for a vault password, provider key, or bearer token in ordinary model chat. Authentication happens in ERICA's trusted login interface over HTTPS. Models must not handle the password.

## Phase C — Project-scoped client pairing

The `feature/scoped-ai-handoff` branch provides a prototype flow:

1. Owner opens the trusted ERICA service URL and signs in through its browser interface.
2. Owner enters an exact project ID and descriptive client label.
3. ERICA creates a cryptographically random, one-use pairing code that expires after five minutes.
4. Owner gives that code only to the intended compatible client through its secure connection/configuration interface.
5. On the second device, run `erica-pair`; enter the code at the hidden terminal prompt. The helper exchanges it over HTTPS and stores the scoped token in the device OS keychain.
6. Configure the AI application's MCP integration to launch `erica-mcp`, with `ERICA_SERVER_URL` and `ERICA_EXPECTED_PROJECT_ID` in its environment.
7. The adapter verifies `GET /v1/session` before exposing tools. It requires `authenticated=true`, `access="project"`, and an exact `project_id` match.
8. Only after that verification may the client report Connected.

The MCP adapter exposes only project status, project-memory search/save, and version-preserving project-memory correction. Server-side authorization enforces the project boundary on every memory request. A client cannot create pairings or manage other clients.

## Phase D — Revocation and expiry

- Owner lists clients at `GET /v1/clients` and revokes an individual client at `DELETE /v1/clients/{session_id}`.
- Locking the owner session revokes all paired clients and pending pairing codes.
- Pairing codes are one-use and expire after five minutes.
- Sessions expire after 30 minutes or when the owner session ends.
- Restarting the service revokes all sessions and pending codes.

## Current implementation and limits

The development branch includes the local encrypted vault/memory foundation, FastAPI owner login, browser page, one-time project-scoped pairing, project-filtered memory API, client revocation, and an optional MCP client adapter with OS-keychain token retrieval.

The service is not deployed or security-audited. Sessions and pairing grants are process-local; restart invalidates them. Run one worker only. Remote access requires a trusted HTTPS reverse proxy. The MCP adapter requires an AI application that supports local MCP servers and environment configuration; it does not automatically integrate with every chat product.

Until deployment and a real external-client test are complete, do not tell the user that remote connection is available. If any step fails, remain unauthenticated and report the failure. Never improvise a password workaround.
