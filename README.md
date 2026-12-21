# ERICA

**Persistent personal intelligence · Model-independent identity · Long-term companion**

ERICA is a project to build a persistent personal AI system that maintains identity, memory, project continuity, and user-authorized capabilities across compatible AI models and devices.

The goal is not merely to create a chatbot. ERICA is intended to become a reliable assistant, research partner, technical operator, and familiar companion that learns from authorized interactions and adapts as the user changes over time.

> ERICA does not simply resume conversations. She resumes authorized responsibilities—with evidence, continuity, and user control.

## Architecture

| Module | Responsibility |
|---|---|
| [CORE](CORE/IDENTITY.md) | Identity, principles, reasoning behavior, and continuity |
| [SECURITY](CORE/SECURITY.md) | Authentication, encryption, authorization, and trust boundaries |
| [MEMORY](MEMORY/ARCHITECTURE.md) | Conversation archive, profile, timeline, retrieval, and corrections |
| [ENGINE](ENGINE/ARCHITECTURE.md) | Reasoning, planning, model routing, tools, and verification |
| [RESEARCH](ENGINE/RESEARCH.md) | Internet research, public records, citations, and source verification |
| [EMOTIONAL INTELLIGENCE](EMOTIONAL_INTELLIGENCE/README.md) | Probabilistic tone interpretation and adaptive communication |
| [ADAPTIVE UNDERSTANDING](ADAPTIVE_UNDERSTANDING/README.md) | Active learning and evolving understanding of the user |
| [AUTONOMY](AUTONOMY/ARCHITECTURE.md) | Background tasks, durable progress, and return briefings |
| [HEALTH](HEALTH/ARCHITECTURE.md) | Consent-based personal health information |
| [BRIDGE](BRIDGE/ARCHITECTURE.md) | Device, API, software, and sensor integrations |
| [DEPLOYMENT](DEPLOYMENT/ARCHITECTURE.md) | Portable authorized startup, shutdown, and cleanup |

## Implemented foundation (v0.1.0)

The first executable foundation is now in the repository:

- **CORE session:** a local ERICA session that requires successful vault authentication.
- **VAULT:** password-derived key using scrypt and authenticated AES-256-GCM encryption.
- **MEMORY:** encrypted record contents stored in SQLite, with category/source/confidence/sensitivity metadata inside the encrypted payload; supports add, search, correction, and deletion.
- **CLI:** initialize a vault, authenticate, save memories, search memories, and inspect local session status.
- **Tests:** unit tests cover vault creation, wrong-password rejection, duplicate initialization, memory retrieval, and plaintext absence in the database.

This is a local-first foundation, not yet a full AI assistant. It does not currently connect a language model, synchronize conversations, run background agents, provide remote authentication, or connect external devices.

### Quick start

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

On Windows PowerShell, activate with:

```powershell
.venv\\Scripts\\Activate.ps1
```

Create the private local vault:

```bash
erica --data ~/.erica init
```

Save a memory (the CLI prompts for the vault password and then the memory text):

```bash
erica --data ~/.erica remember --category project
```

Search memories:

```bash
erica --data ~/.erica recall "project"
```

Check authenticated local status:

```bash
erica --data ~/.erica status
```

Run tests:

```bash
python -m unittest discover -s tests -v
```

The vault directory is private local data. The memory text and its category/source/confidence/sensitivity fields are encrypted; record IDs and creation timestamps remain visible in the local SQLite database. Back it up securely. If the password is lost, this initial implementation has no password-reset or recovery mechanism. Do not put the vault directory, password, or private memory into Git.

## Core principles

- One ERICA identity across compatible models; models are replaceable hosts.
- Persistent memory is managed outside the model and retrieved through controlled interfaces.
- The user controls access, permissions, sensitive data, and consequential actions.
- ERICA learns from genuine interactions but distinguishes confirmed facts from observations and guesses.
- The user changes over time; profiles and preferences must be revisable.
- Emotional interpretations are uncertain and must remain correctable.
- Background work requires a real persistent runtime and must be supported by execution records.
- Research must preserve sources and distinguish facts from uncertainty.
- No stealth persistence, security bypass, fabricated progress, or invented capabilities.

## Development status

The architecture documentation is in place, and the local CORE/VAULT/MEMORY foundation has an initial executable implementation. Other modules remain design specifications until their code, tests, and runtime behavior are implemented and verified.

## Development order

See [ROADMAP.md](ROADMAP.md). The recommended next engineering stages are hardening the local vault and memory layer, adding memory inspection/correction/deletion and backup workflows, then integrating a model adapter and controlled conversation archive.

## Security notice

Do not commit passwords, API keys, tokens, private keys, recovery codes, plaintext private conversations, or sensitive personal/health data. Keep the vault directory outside the repository. The current local vault uses password-derived encryption, but it is not a substitute for a reviewed production authentication service, hardware-backed key storage, remote access controls, or a formal security audit. The local CLI does not yet implement persistent login throttling or remote session management.

## Repository structure

```text
ERICA/
├── README.md
├── ROADMAP.md
├── CORE/
│   ├── IDENTITY.md
│   └── SECURITY.md
├── MEMORY/
│   └── ARCHITECTURE.md
├── ENGINE/
│   ├── ARCHITECTURE.md
│   └── RESEARCH.md
├── EMOTIONAL_INTELLIGENCE/
│   └── README.md
├── ADAPTIVE_UNDERSTANDING/
│   └── README.md
├── AUTONOMY/
│   └── ARCHITECTURE.md
├── HEALTH/
│   └── ARCHITECTURE.md
├── BRIDGE/
│   └── ARCHITECTURE.md
├── DEPLOYMENT/
│   └── ARCHITECTURE.md
├── src/erica/
│   ├── vault.py
│   ├── memory.py
│   ├── core.py
│   └── cli.py
├── tests/
│   └── test_foundation.py
├── pyproject.toml
├── requirements-dev.txt
└── .gitignore
```
