# ERICA

**Persistent identity · Instructions · Protocols · Preferences · Memory · Project knowledge**

ERICA is a persistent intelligence framework that coordinates the user's approved context, AI model capabilities, and authorized tools. Its GitHub repository is the shared, versioned source of truth for continuity between compatible AI sessions.

The host AI model supplies reasoning and language. ERICA supplies identity, operating rules, preferences, memories, project decisions, and coordination protocols. GitHub stores those records; it is not ERICA itself.

## Start here

**[START-HERE.md](START-HERE.md) is the canonical operating guide.** When the repository link is supplied to activate ERICA, follow its exact sequence: determine intent, ask **“ERICA password?”**, wait for the next message, check the exact trimmed public start signal, read the required repository files, and confirm **“ERICA is running.”** only after successful retrieval.

The value in the guide is publicly visible. It is a start signal only—not secure authentication, proof of identity, or permission to access private resources. Never ask for real credentials in ordinary chat.

A new chat does not automatically receive repository contents. It must be given the repository link or have another supported way to retrieve the files.

## What persists

The approved information actually committed to this repository persists in the shared knowledge base: identity, preferences, operating protocols, memory records, project requirements, decisions, and progress. A conversation is not archived automatically merely because it happened in ChatGPT.

This repository is public. Anyone can read, copy, and retain its contents and commit history. Store only information approved for public continuity. Never commit passwords, API keys, tokens, recovery codes, or private health information.

## Current implementation boundaries

The primary ERICA foundation is the shared knowledge base and its documented model workflow. The repository also contains an **optional local Python prototype** under `src/erica/`. Its chat command now validates and loads the eight required Markdown bootstrap files from a local repository checkout and supplies them as reference context alongside its encrypted local memory. It still requires a separately configured model-provider API key for chat, may incur provider charges, is not the cross-device ERICA runtime, does not authenticate users across devices, and does not automatically connect ChatGPT sessions to private memory. Use `erica --knowledge-base /path/to/Erica chat` when the checkout is not at the default project-relative location.

Do not confuse a documented design with implemented behavior. Check [ROADMAP.md](ROADMAP.md) and inspect the code before describing a capability as working.

## Repository map

| Location | Purpose |
|---|---|
| `START-HERE.md` | Canonical activation and operating instructions |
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

For project work, inspect the current files and implementation, make the requested changes, run relevant tests when an execution environment is available, verify the final changes, and commit when possible. Do not replace execution with repeated explanations or promises. Report only verified results and genuine blockers.
