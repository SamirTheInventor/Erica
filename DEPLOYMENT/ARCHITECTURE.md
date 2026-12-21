# ERICA DEPLOYMENT — Portability and Optional Runtime

## Goal

Make ERICA's shared knowledge framework available across compatible devices and AI sessions, while keeping optional private/runtime capabilities clearly separate.

## Basic GitHub-based handoff

The basic ERICA workflow does not require installing an application or deploying a server:

1. The user provides the canonical GitHub repository link to a compatible AI session.
2. The model retrieves the current bootstrap files and relevant memory/project records.
3. After successful retrieval, the model confirms **“ERICA connection established.”**
4. The model then prompts **“Enter your ERICA password to continue.”**
5. The model must accurately disclose that this prompt is not secure authentication unless a trusted verifier is available and has actually checked the credential.

The public repository is the shared continuity source. It contains only information the user has approved for public storage. Public repository access does not grant access to private data, accounts, devices, or privileged tools.

## Authentication boundary

The current repository-based workflow does not implement secure cross-device password verification. Do not store a password or any recoverable representation of it in public files. A model's comparison of chat text is not a trusted verifier.

If real authentication is later required, use a trusted runtime or service with a non-public credential store and a secure authentication interface. Authenticate and authorize before exposing private memory or privileged tools. This is an optional extension, not a prerequisite for public repository handoff.

## Optional device/runtime deployment

When a local ERICA runtime is explicitly deployed, it may:
1. Check host compatibility and dependencies.
2. Load public bootstrap configuration.
3. Verify runtime/module integrity.
4. Authenticate through a trusted mechanism if private resources are requested.
5. Retrieve only authorized private data.
6. Initialize the core and supported model/tool integrations.
7. Restore project/task state that was actually persisted.
8. Report real connection and readiness checks.

Do not imply these runtime steps occur during ordinary ChatGPT repository reading.

## Compatibility and truthful status

Check model context limits, tool support, modalities, network access, and execution constraints. Degrade gracefully when a host lacks a capability. Never claim a module is active when it is only configured or planned.

## Shutdown and removal

For an installed runtime, provide a clean shutdown procedure. Remove temporary runtime files and processes created by ERICA only when authorized. Do not erase unrelated user data, conceal execution, or bypass host security.
