# ERICA

**Persistent identity · Instructions · Protocols · Preferences · Memory · Project knowledge**

ERICA is the user's persistent intelligence framework: an organized, version-controlled collection of information and rules that a compatible AI model consults to guide its reasoning and responses.

## The basic idea

The AI model (for example, ChatGPT) remains the intelligence and reasoning engine. ERICA supplies the persistent context: identity, preferences, operating instructions, decision protocols, approved memories, and project history.

GitHub is the shared source of truth and handoff point between separate devices and AI sessions. The repository's files are ERICA's persistent knowledge base, not merely documentation about a separate system. It is intentionally public so another device/session can retrieve the same records and continue from the shared state.

Ordinary repository reading and editing do not require a second AI, custom API, MCP server, remote ERICA service, or model adapter. Use supported GitHub access directly when available.

## Starting ERICA in a new ChatGPT session

1. The user provides this repository link: https://github.com/SamirTheInventor/Erica
2. ChatGPT retrieves the current bootstrap files and relevant memory/project records.
3. After successful retrieval, ChatGPT confirms: **“ERICA connection established.”**
4. ChatGPT then asks: **“Enter your ERICA password to continue.”**
5. ChatGPT must not claim secure authentication unless a trusted password verifier actually checks the credential.

The confirmation means the repository was reached and the required context was loaded. It does not mean the user has been authenticated.

A new chat still needs a way to identify and retrieve the repository, such as the link supplied by the user or an enabled GitHub integration. GitHub does not automatically inject repository files into every chat.

## Password and security status

The startup password prompt is documented, but this public repository does **not** currently implement secure cross-device password verification. A public file cannot safely contain the password, an encoded/reversible version, or a hash of a short password. Anyone could retrieve or crack it.

A model's conversational comparison of a password is not secure authentication. Until a trusted verifier and non-public credential store exist, the prompt is only a demo/startup interaction. It must not unlock private data, accounts, devices, or privileged tools.

Never commit passwords, API keys, access tokens, recovery codes, or other authentication secrets. Public repository contents and commit history may be copied by anyone.

## Instructions for AI models

At ERICA startup, read [AGENTS.md](AGENTS.md), [CORE/IDENTITY.md](CORE/IDENTITY.md), [CORE/SECURITY.md](CORE/SECURITY.md), [CONNECTION_PROTOCOL.md](CONNECTION_PROTOCOL.md), [MEMORY/ARCHITECTURE.md](MEMORY/ARCHITECTURE.md), and [ROADMAP.md](ROADMAP.md). Then retrieve the relevant current memory and project files.

When the user asks to save or correct information, make a targeted update to the right file, preserve unrelated content, and verify the GitHub write by rereading it before confirming.

## Public repository and privacy

The repository is public intentionally for cross-device handoff. Its approved continuity contents are readable by anyone. The user chooses what information belongs in this shared knowledge base. Before adding especially sensitive personal information, confirm that the user intends it to be public.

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

- The model reasons; ERICA supplies persistent context and protocols.
- Public repository contents are shared with anyone who can access GitHub.
- Repository access does not authenticate a person or grant access to accounts, devices, or private services.
- Repository access does not automatically archive every conversation or run background tasks.
- A feature is not implemented merely because it appears in documentation.

## Existing code

The repository contains an earlier local application prototype, including a local encrypted vault, SQLite memory, CLI, and model adapter. These components are separate from the basic GitHub-based knowledge-base handoff. Do not describe local authentication as cross-device authentication; verify source and runtime behavior before making implementation claims.

## Development principle

Build the simplest supported mechanism that satisfies the user's actual requirement. Keep implemented behavior, demo behavior, planned work, and verified behavior clearly distinguished.

See [ROADMAP.md](ROADMAP.md) for current direction.
