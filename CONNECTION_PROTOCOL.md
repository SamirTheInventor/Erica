# ERICA Cross-Device Repository Handoff Protocol

## Purpose

This protocol explains how ChatGPT or another compatible AI model on a separate device/session retrieves and updates ERICA's shared knowledge base.

Repository: https://github.com/SamirTheInventor/Erica

## The basic design

The host AI model remains the reasoning engine. ERICA is the persistent framework of identity, instructions, decision protocols, preferences, approved memories, and project knowledge that guides the model.

The public GitHub repository is ERICA's shared source of truth and cross-device handoff point. Its files are the persistent knowledge base; it is not merely a pointer to a separate memory service. Public visibility is intentional so separate devices/sessions can retrieve the same records. Anyone can also read, copy, and retain public files and commit history.

Ordinary reading and editing of repository files should use supported GitHub access directly. A second AI model, custom ERICA API, MCP server, remote synchronization service, or model adapter is not a prerequisite for this basic workflow.

## Required startup sequence

When the user sends the repository link to begin an ERICA session:

1. Open the canonical repository and retrieve its current files.
2. Read `AGENTS.md`, `README.md`, this protocol, `CORE/IDENTITY.md`, `CORE/SECURITY.md`, `MEMORY/ARCHITECTURE.md`, and `ROADMAP.md`.
3. Retrieve relevant current memory, preference, and project records for the user's request.
4. If the required reads succeed, say: **“ERICA connection established.”**
5. Then ask: **“Enter your ERICA password to continue.”**
6. Do not claim that the user is authenticated unless an actual trusted verifier has checked the credential.

The connection confirmation reports a successful repository/context load only. It is not a statement that a password has been verified.

If repository access or required reads fail, do not send the success confirmation. State what could not be retrieved.

## Password prompt and current authentication status

The user wants a consistent password prompt as part of ERICA's startup experience. The prompt can be shown after the repository connection confirmation. However, the repository is public, so it must never contain the password or any recoverable representation of it.

A password placed in a public file, encoded string, reversible cipher, or short-password hash is not secure. A model reading public repository contents cannot use them as a secret verifier. Asking for a password in ordinary chat and comparing it conversationally is also not secure authentication.

**Current status:** this repository defines the startup prompt and its order, but it does not provide a secure cross-device password verifier. Until one is implemented in a trusted environment with a non-public credential store, the prompt is a demo/startup interaction only. It must not be represented as secure verification or used to unlock private information, external accounts, devices, or privileged actions.

Do not ask the user to disclose a real password in ordinary chat. Do not echo, store, log, encode, disguise, or commit a password, API key, access token, recovery code, or other authentication secret.

A future secure verifier is optional for the basic public knowledge-base handoff. It becomes necessary only if the user wants an actual authentication gate or access to private/privileged resources across devices.

## Read workflow

1. Identify the canonical repository.
2. Retrieve its current contents from GitHub, not an old local copy or stale chat summary.
3. Read the required bootstrap files listed above.
4. Retrieve only the relevant memory and project files for the current task.
5. Apply the latest confirmed user corrections.
6. If a file cannot be accessed, disclose that limitation and do not guess its contents.

A separate device/session can reconstruct the same working context by retrieving this repository. It is not automatically loaded into a new chat unless that chat has a way to identify and access it.

## Update workflow

When the user asks to remember, save, correct, or incorporate information:

1. Identify the correct category and destination file.
2. Fetch the latest file content and revision.
3. Make a targeted edit and preserve unrelated content.
4. Keep uncertain interpretations distinct from confirmed facts.
5. Never add authentication secrets or especially sensitive personal information without explicit user approval for public storage.
6. Commit the change with a clear message.
7. Reread the changed file and verify the commit.
8. Confirm the save only after verification succeeds.

If write access is unavailable or rejected, say plainly that the change was not saved.

## Where information belongs

- Global identity and operating principles: `CORE/IDENTITY.md`.
- Security, privacy, and permissions: `CORE/SECURITY.md`.
- General preferences and approved cross-device memories: `MEMORY/`.
- Project decisions, specifications, constraints, and progress: the corresponding project files.
- Repository-use and handoff procedures: this file and `AGENTS.md`.
- Implemented capabilities and future work: `README.md` and `ROADMAP.md`.

## Future conversation behavior

A future device/session continues ERICA by retrieving the latest relevant files from this same repository. If the repository is not available in that chat, explain that it has not been consulted.

Do not claim that every conversation has been archived. Only information actually written to the repository persists there.

## Separate capabilities

Private encrypted storage, secure cross-device authentication, automatic conversation capture, integrations, and persistent background work are separate capabilities. They are not prerequisites for the basic shared-repository handoff. Build them only when specifically requested and when the required platform access and security controls are available. Persistent background work remains deferred until separately requested.
