# ERICA

**Persistent identity · Instructions · Protocols · Preferences · Memory · Project knowledge**

ERICA is the user's persistent intelligence framework: an organized, version-controlled collection of information and rules that a compatible AI model can consult to guide its reasoning and responses.

## The basic idea

The AI model (for example, ChatGPT) remains the reasoning engine. ERICA supplies the persistent context: who the user is, how they prefer decisions to be made, the protocols they establish, what they want remembered, and the current state of their projects.

GitHub is the source of truth for these framework files. The model reads the relevant files when ERICA context is needed and updates them when the user asks it to save or correct information.

**Reading and editing repository files do not, by themselves, require a separate AI model, API, MCP server, remote ERICA service, or custom chat application.** Those may be separate future options for capabilities that direct repository access cannot provide.

## Instructions for AI models

When the user provides this repository or asks to continue work that depends on ERICA, read [AGENTS.md](AGENTS.md), [CORE/IDENTITY.md](CORE/IDENTITY.md), [CORE/SECURITY.md](CORE/SECURITY.md), and [CONNECTION_PROTOCOL.md](CONNECTION_PROTOCOL.md). Then retrieve only the relevant project, preference, or memory files.

Use current repository contents rather than assuming old conversation summaries are current. Make targeted edits when the user asks to save or correct information, and verify every GitHub write before confirming it.

A future chat needs a way to identify and retrieve this repository (for example, the user provides its link or the host has an enabled GitHub integration). The repository does not automatically load itself into every conversation.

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
- Public GitHub files are not a private vault. Never commit passwords, API keys, tokens, or sensitive private records.
- Reading a repository does not authenticate a user or grant access to accounts, devices, or private services.
- Repository access does not automatically archive every conversation or run background tasks.
- A feature is not implemented merely because it appears in documentation.

## Existing code

The repository also contains an earlier local application prototype, including a local encrypted vault, SQLite memory, CLI, and model adapter. These are separate implementation components; they are not required for the basic GitHub-based instruction and memory workflow. Their status must be verified from source and tests before making claims about functionality.

## Development principle

Build the simplest supported mechanism that satisfies the user's actual requirement. Do not introduce infrastructure, APIs, model adapters, or services without a demonstrated need. Keep implementation status, planned work, and verified behavior clearly separated.

See [ROADMAP.md](ROADMAP.md) for current development direction.
