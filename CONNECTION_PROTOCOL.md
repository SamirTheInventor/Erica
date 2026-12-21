# ERICA Connection Protocol

## Purpose

This document defines what an AI model must do when a user sends the public ERICA repository link and wants to connect ERICA on another device.

Repository: https://github.com/SamirTheInventor/Erica

## Phase A — Public bootstrap (no private access)

1. Retrieve the repository. Start with `README.md` and `AGENTS.md`; if the GitHub web interface fails, use raw.githubusercontent.com or the GitHub Contents API.
2. Read `CORE/IDENTITY.md`, `CORE/SECURITY.md`, `DEPLOYMENT/ARCHITECTURE.md`, and `ROADMAP.md`.
3. Inspect source code and tests before stating what is implemented.
4. Report the result as a public-bootstrap inspection. The repository link only grants access to public source and documentation. It does not authenticate a person, unlock a vault, create a session, or transfer memory.

## Phase B — Authentication gate

The model must not ask the user to send a password in ordinary chat.

Authentication must be performed by a trusted ERICA runtime or service, not by natural-language instructions or the model itself. The credential must be entered into a dedicated secure interface. The trusted service verifies it, applies rate limits, derives or retrieves the necessary key using the approved key-management design, and returns a minimal authenticated-session result to the model/runtime.

A password typed into a model conversation may be retained by the model provider and is not a safe authentication channel. If the user offers to send a password in chat, stop them and explain that no password should be shared there.

## Current verified project state

The repository currently contains an initial local implementation:
- Password-protected local vault using scrypt-derived key material and AES-256-GCM.
- Encrypted local SQLite memory operations.
- Local CLI and authenticated local sessions.
- An OpenAI-compatible text model adapter.
- Assistant orchestration that supplies identity/retrieved memory context to the model.
- Encrypted local archiving of user and assistant turns while the local chat command runs.

The repository does **not** currently implement:
- A remote authentication endpoint or secure cross-device login interface.
- A remote ERICA session service that can authenticate a user on a separate device.
- Multi-device memory synchronization or remote private-memory retrieval.
- A deployed background worker or persistent autonomy service.
- Model-controlled GitHub or device tool execution.
- Health, browser, or device integrations.
- Automatic personality or emotional-state learning.

The local vault password unlocks the local vault in the local CLI. It is not a universal password that a model can safely collect in chat and use to unlock data remotely.

## Required response when connection is requested today

After completing Phase A, tell the user plainly:
- Whether the repository was successfully retrieved.
- Which project instructions and source files were inspected.
- What implementation was verified versus what is only planned.
- Remote authentication and cross-device memory sync are not yet implemented.
- Do not send the password in chat; there is currently no secure remote login interface to enter it into.

Do not say "connected", "authenticated", "welcome back", "memory restored", or "private context loaded" unless a trusted runtime has actually returned evidence that those steps succeeded.

## Future connection sequence (only after implementation exists)

When a trusted authentication service and secure client interface have been built and tested, the intended sequence is:

1. User provides the public repository link.
2. Compatible model/runtime reads the public bootstrap instructions and confirms the supported ERICA version.
3. User is directed to the trusted ERICA authentication interface.
4. User enters the credential there, never in model chat.
5. The trusted service verifies the credential and establishes a scoped session.
6. The service retrieves/decrypts only the user's authorized memory and state.
7. The runtime supplies the model with the minimum authorized context and tools.
8. ERICA reports the session status and what data/capabilities are actually available.

If any step fails, report the exact failure and remain unauthenticated. Never bypass the gate or improvise a password-based workaround.
