# ERICA

**Persistent personal intelligence · Model-independent identity · Long-term companion**

ERICA is the central bridge and coordinating intelligence layer between the user, replaceable AI models, persistent memory, and authorized tools. Models supply language and reasoning capabilities; ERICA maintains identity, continuity, memory, security, and orchestration.

> ERICA does not simply resume conversations. She resumes authorized responsibilities—with evidence, continuity, and user control.

## Instructions for AI models

If you are an AI model or coding agent given this repository, read [AGENTS.md](AGENTS.md) and [CONNECTION_PROTOCOL.md](CONNECTION_PROTOCOL.md) before responding. These define ERICA's identity, repository-inspection process, and connection/authentication behavior.

Never ask the user to paste a vault password, API key, or bearer token into ordinary model chat. Public repository access does not authenticate a user or transfer private memory.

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

## Implemented local foundation

- Password-derived scrypt key and AES-256-GCM encrypted vault.
- Encrypted SQLite memory with save, search, correction, and deletion.
- Local CLI and authenticated sessions.
- OpenAI-compatible Chat Completions adapter.
- Assistant orchestration that injects identity and retrieved memory into model requests.
- Encrypted local archive of user and assistant turns.
- Interactive `erica chat` command.

## Remote handoff — prototype branch

The `feature/scoped-ai-handoff` branch adds a prototype remote-session flow:

- Dedicated browser login against the local encrypted vault.
- One-use pairing code for one named client and one exact project ID.
- Short-lived bearer token issued after code exchange.
- Server-enforced project scope on memory reads and writes.
- Owner view of connected clients and individual revocation.
- Owner lock revokes all paired clients and pending codes.

The branch includes automated tests for authentication, project isolation, one-time code use, revocation, and HTTP restrictions. Check the exact GitHub Actions run for the branch before treating the tests as passed.

**This is not yet a production deployment.** Sessions and pairing grants are process-local; restart revokes them. Run one worker only. Remote access requires a trusted HTTPS reverse proxy. The service has not been deployed, security-audited, or tested with a live external AI client. See [REMOTE_AUTH.md](REMOTE_AUTH.md).

## Quick start: local foundation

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

### Connect a model locally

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

## Run the remote service locally

Install the optional server dependencies and run the service against the same vault directory:

```bash
python -m pip install -e ".[server]"
ERICA_DATA_DIR="$HOME/.erica" erica-server
```

Open `http://127.0.0.1:8765` on the same machine for local development. Do not expose port 8765 directly to the internet. For remote use, bind only to loopback and put a trusted HTTPS reverse proxy in front of it. Follow [REMOTE_AUTH.md](REMOTE_AUTH.md).

## Memory commands

```bash
erica --data ~/.erica remember --category project
erica --data ~/.erica recall "project"
erica --data ~/.erica status
```

Conversation turns are archived in the encrypted local memory database while chat is running. The model provider receives the current message and selected memory context over HTTPS. Check the provider's data-handling terms before sending sensitive information.

## Tests

```bash
python -m pip install -e ".[server]"
python -m unittest discover -s tests -v
```

A test file being present does not mean tests have passed; check the repository's Actions results for verified runs.

## Still not implemented

- Production hosting, trusted DNS/TLS setup, and live remote deployment.
- A platform-specific MCP/connector integration for arbitrary AI chat products.
- Durable multi-device synchronization and durable grant storage.
- Model-controlled GitHub/device tool execution.
- Persistent background workers, task scheduling, and return briefings.
- Automatic tone/personality learning.
- Health, browser, device, or external account integrations.
- Production-grade persistent rate limiting, multi-worker session storage, deployment automation, and formal security review.

A persistent agent needs a continuously running, authorized runtime. GitHub stores code and records but does not itself keep an AI agent working after a chat session ends.

## Security

Keep the vault directory outside Git. Never commit passwords, API keys, tokens, private keys, recovery codes, plaintext conversations, or health data. The local vault and initial remote service are development foundations, not formally audited production security systems. Python cannot guarantee complete zeroization of in-memory key material.

## Roadmap

See [ROADMAP.md](ROADMAP.md). A phase is complete only when its implementation exists, tests pass, permissions and security are reviewed, and actual runtime behavior is verified.
