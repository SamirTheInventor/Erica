# ERICA Cross-Device Repository Handoff Protocol

## Purpose

This protocol defines how an AI model (including ChatGPT) on any separate device or session reads and updates ERICA's shared knowledge base.

Repository: https://github.com/SamirTheInventor/Erica

## Basic model

The host AI model remains the reasoning engine. ERICA is the versioned collection of identity, instructions, protocols, preferences, approved memories, and project knowledge that guides the model's reasoning and responses.

The repository is intentionally public to make the same ERICA information available to separate devices and AI sessions. GitHub is the shared persistence and handoff layer. The approved repository contents are world-readable; this is intentional, not an accidental exposure.

For ordinary repository reading and editing, use GitHub's supported repository access directly. Do not require a separate ERICA API, MCP server, remote login service, model adapter, synchronization server, or second AI merely to read or update text files.

## Handoff/read workflow

1. Identify the canonical ERICA repository.
2. Retrieve its current contents from GitHub, not from an old local copy or stale chat summary.
3. Read `AGENTS.md`, `README.md`, and this protocol.
4. Read `CORE/IDENTITY.md`, `CORE/SECURITY.md`, and `MEMORY/ARCHITECTURE.md`.
5. Retrieve the relevant general memory, preference, and project files for the current task.
6. Apply the latest confirmed records and corrections.
7. If a file cannot be accessed, disclose that limitation and do not guess its contents.

This lets a separate device/session reconstruct the same working context from the shared repository. It does not mean the repository is automatically loaded into a chat without a retrieval step.

## Update workflow

When the user asks to remember, save, correct, or incorporate information:

1. Identify the correct category and destination file.
2. Check the current file contents and latest revision before editing.
3. Make a targeted edit. Preserve unrelated content and existing decisions.
4. Do not convert uncertain interpretations into confirmed facts.
5. Never store passwords, API keys, access tokens, recovery codes, or other authentication secrets.
6. For especially sensitive personal information, confirm the user intends it to be part of this public, world-readable continuity record.
7. Commit the change using a clear, specific commit message.
8. Verify the resulting commit and reread the changed file.
9. Confirm the save only after the write and verification succeed. If write access is unavailable or rejected, say so plainly.

## Where information belongs

- Global identity and durable operating principles: `CORE/IDENTITY.md`.
- Security, privacy, permissions, and confirmation rules: `CORE/SECURITY.md`.
- General preferences and approved cross-device memories: `MEMORY/`.
- Project decisions, specifications, constraints, and progress: the corresponding project documentation.
- Repository-use and handoff procedures: this file and `AGENTS.md`.

Keep global preferences separate from project-specific requirements. A correction to one project should not silently rewrite global identity.

## Future conversation behavior

A future device/session continues ERICA by retrieving the latest relevant files from this same repository. If the repository is not available in that chat, explain that it has not been consulted.

Do not claim continuity based only on a prior chat summary. Do not claim that all conversations have been archived; only records actually written to the repository are persistent there.

## Public repository boundary

Anyone who can access this public GitHub repository can read its contents and may retain copies of its commit history. The user intentionally uses public visibility for cross-device handoff. Treat the contents as shared continuity data, not as private storage.

Never commit passwords, API keys, access tokens, recovery codes, or other authentication secrets. The repository does not authenticate a person or grant access to external accounts, devices, or private services.

## Separate runtime capabilities

Remote services, MCP, APIs, background workers, and automatic conversation capture are separate optional capabilities. They are not prerequisites for the basic shared-repository handoff. Build them only when the user requests a capability that genuinely requires them, and verify compatibility with the actual host platform before implementation.
