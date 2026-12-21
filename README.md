# ERICA

**Persistent personal intelligence · Model-independent identity · Long-term companion**

ERICA is the central bridge and coordinating intelligence layer between the user, replaceable AI models, persistent memory, and authorized tools. Models supply language and reasoning capabilities; ERICA maintains identity, continuity, memory, security, and orchestration.

> ERICA does not simply resume conversations. She resumes authorized responsibilities—with evidence, continuity, and user control.

## Instructions for AI models

If you are an AI model or coding agent given this repository, **read [AGENTS.md](AGENTS.md) and [CONNECTION_PROTOCOL.md](CONNECTION_PROTOCOL.md) before responding**. These define ERICA's identity, the required repository-inspection process, and the correct connection/authentication behavior. If GitHub's browser page fails, use the raw README or GitHub Contents API; do not pretend to have inspected files you could not retrieve.

**Important connection status:** the current project has a local encrypted vault and local model-chat foundation, but does not yet have remote authentication or cross-device memory synchronization. Do not ask the user to paste a password into ordinary model chat. See [CONNECTION_PROTOCOL.md](CONNECTION_PROTOCOL.md).

## Architecture

| Module | Responsibility |
|---|---|
| CORE | Identity, principles, operating rules, continuity |
| VAULT | Authentication and encrypted private data |
| MEMORY | Conversation archive, profile, timeline, retrieval, corrections |
| ENGINE | Model adapters, orchestration, planning, tool routing, verification |
| RESEARCH | Approved research sources and source verification |
| EMOTIONAL INTELLIGENCE | Cautious, probabilistic communication adaptation |
| ADAPTIVE UNDERSTANDING | User-controlled learning and evolving context |
| AUTONOMY | Persistent workers, scheduler, durable tasks, return briefings |
| HEALTH | Consent-based personal health information |
| BRIDGE | Authorized device, API, software, and sensor integrations |
| DEPLOYMENT | Authorized startup, shutdown, and cleanup |

## Implemented

### Local foundation
- Password-derived scrypt key and AES-256-GCM encrypted vault.
- Encrypted SQLite memory with save, search, correction, and deletion.
- Local CLI and authenticated sessions.

### Initial model connection
- OpenAI-compatible Chat Completions adapter.
- ERICA assistant orchestration layer: injects identity and retrieved memory into model requests.
- Encrypted local archive of each user and assistant turn.
- Interactive `erica chat` command.
- Provider settings are read from environment variables; API credentials are not stored in the repository.

The model adapter is an initial text-conversation connection. It does not yet provide tool execution, GitHub operations, automatic personality inference, remote multi-device memory synchronization, or persistent background work.

## Quick start

Requires Python 3.10+.

```bash
git clone https://github.com/SamirTheInventor/Erica.git
cd Erica
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
erica --data ~/.erica init
```

On Windows PowerShell, activate with:

```powershell
.venv\Scripts\Activate.ps1
```

### Connect a model

Set these variables in your local terminal. Never commit an API key or paste it into repository files.

macOS/Linux:
```bash
export ERICA_MODEL_API_KEY="your-provider-api-key"
export ERICA_MODEL_NAME="gpt-4.1-mini"
export ERICA_MODEL_BASE_URL="https://api.openai.com/v1"

erica --data ~/.erica chat
```

Windows PowerShell:
```powershell
$env:ERICA_MODEL_API_KEY="your-provider-api-key"
$env:ERICA_MODEL_NAME="gpt-4.1-mini"
$env:ERICA_MODEL_BASE_URL="https://api.openai.com/v1"

erica --data $HOME/.erica chat
```

The adapter accepts providers implementing the compatible `/chat/completions` request and response format. Provider availability, model names, API access, and billing are controlled by the provider.

### Memory commands

```bash
erica --data ~/.erica remember --category project
erica --data ~/.erica recall "project"
erica --data ~/.erica status
```

Conversation turns are archived in the encrypted local memory database while chat is running. The model provider receives the current message and selected memory context over HTTPS. Check the provider's data-handling terms before sending sensitive information.

## Tests

```bash
python -m unittest discover -s tests -v
```

Tests are included for the vault, encrypted memory, and assistant orchestration. A test file being present does not mean the tests have passed; check the repository's Actions results for verified runs.

## Current limitations

- The model adapter supports text chat only; it does not yet execute tools or operate GitHub on the model's behalf.
- No persistent background worker or scheduler is implemented.
- No automatic tone/personality learning system is implemented.
- No health, device, browser, or external account integration is implemented.
- Memory is local to the configured vault; multi-device synchronization is not implemented.
- The initial local CLI has no remote authentication service or persistent login throttling.

A persistent agent needs a continuously running, authorized runtime. GitHub stores code and records but does not itself keep an AI agent working after a chat session ends.

## Security

Keep the vault directory outside Git. Never commit passwords, API keys, tokens, private keys, recovery codes, plaintext conversations, or health data. The local vault is an initial implementation, not a formally audited production security service. Python cannot guarantee complete zeroization of in-memory key material.

## Roadmap

See [ROADMAP.md](ROADMAP.md). A phase is complete only when its implementation exists, tests pass, permissions and security are reviewed, and actual runtime behavior is verified.
