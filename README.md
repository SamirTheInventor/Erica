# ERICA

**Persistent identity · Instructions · Protocols · Preferences · Memory · Project knowledge**

ERICA is the user's persistent intelligence framework: an organized, version-controlled collection of information and rules that a compatible AI model can consult to guide its reasoning and responses.

## The basic idea

The AI model (for example, ChatGPT) remains the reasoning engine. ERICA supplies the persistent context: who the user is, how they prefer decisions to be made, the protocols they establish, what they want remembered, and the current state of their projects.

GitHub is the shared source of truth and handoff point between separate devices and AI sessions. The repository is intentionally public so another device/session can read the same ERICA instructions, identity, approved memories, preferences, protocols, and project records and continue from that shared state.

The repository is not merely documentation about ERICA. Its organized files are ERICA's persistent knowledge base.

**Reading and editing repository files do not, by themselves, require a separate AI model, API, MCP server, remote ERICA service, or custom chat application.** Those may be separate future options only for capabilities that direct repository access cannot provide.

## Instructions for AI models

When the user provides this repository or asks to continue work that depends on ERICA, read [AGENTS.md](AGENTS.md), [CORE/IDENTITY.md](CORE/IDENTITY.md), [CORE/SECURITY.md](CORE/SECURITY.md), and [CONNECTION_PROTOCOL.md](CONNECTION_PROTOCOL.md). Then retrieve the relevant memory and project files.

At startup, the model must first retrieve and load the required ERICA files. After a successful load, it confirms the connection and then asks the user for the ERICA password. It must not claim that authentication succeeded unless a real verifier checked the password. See [the startup protocol](CONNECTION_PROTOCOL.md#startup-and-password-prompt-sequence).

Use current repository contents rather than assuming old conversation summaries are current. Make targeted edits when the user asks to save or correct information, and verify every GitHub write before confirming it.

A separate device/session can continue from ERICA by retrieving this same repository. A new chat still needs a way to identify and retrieve it (for example, the repository link or an enabled GitHub integration); GitHub does not automatically inject files into every chat without retrieval.

## Public repository and privacy

The repository is public intentionally to make cross-device handoff possible without a separate synchronization service. Its approved continuity contents are therefore readable by anyone, not just the user or their devices. The user chooses what information belongs in this shared knowledge base.

Never store passwords, API keys, access tokens, recovery codes, or other authentication secrets in GitHub. Before adding especially sensitive personal information, confirm that the user intends it to be part of this public shared record. Public commits and history may remain copied even after a later edit.

## Organization

| Area | Purpose |
|---|---|
| `CORE/` | Identity, operating principles, security, and global rules |
| `MEMORY/` | Approved durable personal context and remembered decisions |
| Project folders | Project specifications, decisions, constraints, and progress |
| `CONNECTION_PROTOCOL.md` | How models read and update ERICA |
| `ROADMAP.md` | Implemented capabilities and future work |
| `DEPLOYMENT/` | Optional runtime and deployment documentation |

## Important boundaries

- The model reasons; ERICA provides persistent context and protocols.
- Public repository contents are shared with anyone who can access GitHub; they are not private.
- Reading a repository does not authenticate a user or grant access to accounts, devices, or private services.
- Repository access does not automatically archive every conversation or run background tasks.
- A feature is not implemented merely because it appears in documentation.

## Existing code

The repository also contains an earlier local application prototype, including a local encrypted vault, SQLite memory, CLI, and model adapter. These are separate implementation components; they are not required for the basic GitHub-based instruction and memory workflow. Their status must be verified from source and tests before making claims about functionality.

## Development principle

Build the simplest supported mechanism that satisfies the user's actual requirement. Do not introduce infrastructure, APIs, model adapters, or services without a demonstrated need. Keep implementation status, planned work, and verified behavior clearly separated.

See [ROADMAP.md](ROADMAP.md) for current development direction.
