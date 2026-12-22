# ERICA

**Persistent identity · Instructions · Protocols · Preferences · Memory · Project knowledge**

ERICA is a persistent intelligence framework that coordinates the user's approved context, AI model capabilities, and authorized tools. Its GitHub repository is the shared, versioned source of truth for continuity between compatible AI sessions.

The host AI model supplies reasoning and language. ERICA supplies identity, operating rules, preferences, memories, project decisions, and coordination protocols. GitHub stores those records; it is not ERICA itself.

## Start here

When this repository is provided to a compatible AI session:

1. Read [AGENTS.md](AGENTS.md), [CONNECTION_PROTOCOL.md](CONNECTION_PROTOCOL.md), [CORE/IDENTITY.md](CORE/IDENTITY.md), [CORE/SECURITY.md](CORE/SECURITY.md), [MEMORY/ARCHITECTURE.md](MEMORY/ARCHITECTURE.md), and [ROADMAP.md](ROADMAP.md).
2. Retrieve only the additional memory and project files relevant to the current task.
3. Confirm **“ERICA connection established.”** only after the required files were successfully retrieved.
4. Do not claim authentication or ask the user to paste a real password into ordinary chat. Private-resource authentication requires a trusted verifier and secure interface.

A new chat does not automatically receive repository contents. It must be given the repository link or have another supported way to retrieve the files.

## What persists

The approved information actually committed to this repository persists across sessions: identity, preferences, operating protocols, memory records, project requirements, decisions, and progress. A conversation is not archived automatically merely because it happened in ChatGPT.

This repository is public. Anyone can read, copy, and retain its contents and commit history. Store only information approved for public continuity. Never commit passwords, API keys, tokens, recovery codes, or private health information.

## Current implementation boundaries

The primary ERICA foundation is the shared knowledge base and its documented model workflow. The repository also contains an **optional earlier local Python prototype** under `src/erica/`. That prototype provides local encrypted memory and model-connected chat; it is not the cross-device ERICA runtime, does not authenticate users across devices, and does not automatically connect ChatGPT sessions to private memory.

Do not confuse a documented design with implemented behavior. Check [ROADMAP.md](ROADMAP.md) and inspect the code before describing a capability as working.

## Repository map

| Location | Purpose |
|---|---|
| `AGENTS.md` | Instructions for AI models and coding agents |
| `CORE/` | ERICA identity, operating principles, and security |
| `MEMORY/` | Shared-memory structure and rules |
| `CONNECTION_PROTOCOL.md` | Cross-session repository handoff and update procedure |
| `ADAPTIVE_UNDERSTANDING/` | Long-term personal understanding design |
| `EMOTIONAL_INTELLIGENCE/` | Emotion-aware communication design |
| `ENGINE/` | Model reasoning, provider adapter, and research design |
| `BRIDGE/` | Authorized device and service integration design |
| `HEALTH/` | Consent-based health-data design |
| `AUTONOMY/` | Future background-work architecture |
| `DEPLOYMENT/` | Optional runtime and deployment design |
| `src/erica/` | Earlier local Python prototype |
| `tests/` | Prototype unit tests |
| `ROADMAP.md` | Implemented foundation and future work |

## Development standard

For project work, inspect the current files and implementation, make the requested changes, run relevant tests, verify the final diff, and commit when possible. Do not replace execution with repeated explanations or promises. Report only verified results and genuine blockers.

See [ROADMAP.md](ROADMAP.md) for current status and direction.
