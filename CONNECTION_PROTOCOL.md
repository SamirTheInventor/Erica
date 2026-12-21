# ERICA Repository Use Protocol

## Purpose

This protocol explains how an AI model (including ChatGPT) should read and update ERICA's persistent framework in the GitHub repository.

Repository: https://github.com/SamirTheInventor/Erica

## Basic model

The host AI model remains the reasoning engine. ERICA is the versioned collection of identity, instructions, protocols, preferences, approved memory, and project knowledge that the model consults to guide its reasoning and responses.

For ordinary repository reading and editing, use GitHub's supported repository access directly. Do not require a separate ERICA API, MCP server, remote login service, model adapter, or second AI merely to read or update text files.

## Read workflow

1. Retrieve the current repository contents.
2. Read `AGENTS.md`, `README.md`, and this protocol.
3. Read `CORE/IDENTITY.md` and `CORE/SECURITY.md`.
4. Retrieve only the relevant preference, memory, or project files for the task.
5. Apply the latest confirmed records and corrections.
6. If a file cannot be accessed, disclose that limitation and do not guess its contents.

## Update workflow

When the user asks to remember, save, correct, or incorporate information:

1. Identify the correct category and destination file.
2. Check the current file contents and latest revision before editing.
3. Make a targeted edit. Preserve unrelated content and existing decisions.
4. Do not convert uncertain interpretations into confirmed facts.
5. Do not store credentials, secrets, or sensitive information in public repository files.
6. Commit the change using a clear, specific commit message.
7. Verify the resulting commit and reread the changed file.
8. Confirm the save only after the write and verification succeed. If write access is unavailable or rejected, say so plainly.

## Where information belongs

- Global identity and durable operating principles: `CORE/IDENTITY.md`.
- Security, privacy, permissions, and confirmation rules: `CORE/SECURITY.md`.
- General preferences and approved user context: the designated profile/memory documentation.
- Project decisions, specifications, constraints, and progress: the corresponding project documentation.
- Repository-use procedures: this file and `AGENTS.md`.

Keep global preferences separate from project-specific requirements. A correction to one project should not silently rewrite global identity.

## Future conversation behavior

A future conversation can use ERICA when it can identify and retrieve this repository, such as when the user provides the repository link or the host environment has an enabled GitHub integration. The repository does not automatically inject itself into every new chat. Do not claim automatic loading or universal conversation capture.

For a new conversation that depends on ERICA, retrieve the latest relevant files before claiming continuity. If the repository is not available in that chat, explain that it has not been consulted.

## Authentication and private information

Public repository access is not private-vault authentication. Do not claim that reading public files unlocks private data, authenticates the user, or grants access to external accounts or devices.

Never ask the user to paste passwords, API keys, access tokens, recovery codes, or other secrets into ordinary chat or commit them to GitHub. Private or sensitive records belong only in an appropriately access-controlled storage location.

## Separate runtime capabilities

Remote services, MCP, APIs, background workers, cross-device synchronization, and automatic conversation capture are separate optional capabilities. They must not be treated as prerequisites for the basic read-and-update workflow described here. Build them only when the user requests a capability that genuinely requires them, and verify compatibility with the actual host platform before implementation.
