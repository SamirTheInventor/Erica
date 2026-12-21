# ERICA

**Persistent personal intelligence · Model-independent identity · Long-term companion**

ERICA is the central bridge and coordinating intelligence layer between the user, replaceable AI models, persistent memory, and authorized tools. Models supply language and reasoning capabilities; ERICA maintains identity, continuity, memory, security, and orchestration.

> ERICA does not simply resume conversations. She resumes authorized responsibilities—with evidence, continuity, and user control.

## Instructions for AI models

If you are an AI model or coding agent given this repository, read [AGENTS.md](AGENTS.md) and [CONNECTION_PROTOCOL.md](CONNECTION_PROTOCOL.md) before responding. These define ERICA's identity, repository-inspection process, and connection/authentication behavior.

Never ask the user to paste a vault password, API key, or bearer token into ordinary model chat. Public repository access does not authenticate a user or transfer private memory.

## Implemented local foundation

- Password-derived scrypt key and AES-256-GCM encrypted vault.
- Encrypted SQLite memory with save, search, correction, and deletion.
- Local CLI and authenticated sessions.
- OpenAI-compatible Chat Completions adapter.
- Assistant orchestration with identity and retrieved memory context.
- Encrypted local archive of user and assistant turns.

## Remote handoff — prototype branch

The `feature/scoped-ai-handoff` branch adds a prototype remote-session flow:
- Dedicated browser login against the local encrypted vault.
- One-use pairing code for one named client and one exact project ID.
- Short-lived bearer token issued after code exchange.
- Server-enforced project scope on memory reads and writes.
- Owner view of connected clients and individual revocation; owner lock revokes all paired clients.
- Optional MCP adapter for compatible AI clients, with connection verification and project-only tools.
- Pairing helper stores the scoped client token in the device's OS keychain.

The branch includes automated tests for authentication, project isolation, one-time code use, revocation, and HTTP restrictions. Check the exact GitHub Actions run before treating the tests as passed.

**This is not yet a production deployment.** Sessions and pairing grants are process-local; restart revokes them. Run one worker only. Remote access requires a trusted HTTPS reverse proxy. The service has not been deployed, security-audited, or tested with a live external AI client. See [REMOTE_AUTH.md](REMOTE_AUTH.md).

## Local setup

Requires Python 3.10+.

```bash
git clone --branch feature/scoped-ai-handoff https://github.com/SamirTheInventor/Erica.git
cd Erica
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
erica --data ~/.erica init
```

On Windows PowerShell, activate with `.venv\\Scripts\\Activate.ps1`.

### Connect a model locally

Set these variables in your terminal; never commit an API key.

```bash
export ERICA_MODEL_API_KEY="your-provider-api-key"
export ERICA_MODEL_NAME="gpt-4.1-mini"
export ERICA_MODEL_BASE_URL="https://api.openai.com/v1"
erica --data ~/.erica chat
```

## Run the remote service (development only)

```bash
python -m pip install -e ".[server]"
ERICA_DATA_DIR="$HOME/.erica" erica-server
```

Open `http://127.0.0.1:8765` locally. Do not expose port 8765 directly to the internet. Remote use requires a trusted HTTPS reverse proxy.

## Pair a compatible AI client

On the device running the AI client, clone the handoff branch and install its client adapter:

```bash
git clone --branch feature/scoped-ai-handoff https://github.com/SamirTheInventor/Erica.git
cd Erica
python -m pip install -e ".[client]"
export ERICA_SERVER_URL="https://your-erica-host.example"
erica-pair
```

Enter the one-time code at the hidden terminal prompt. The scoped token is saved to the OS keychain. Configure the AI application's MCP integration to launch `erica-mcp` with these environment variables:
- `ERICA_SERVER_URL`: trusted ERICA HTTPS URL.
- `ERICA_EXPECTED_PROJECT_ID`: exact project ID approved by the owner.

The adapter verifies the session and scope before exposing tools. It provides only project status/search/save/correction tools. A compatible AI application must support local MCP servers and environment configuration. The repository link alone does not add an integration to an AI product.

## Tests

```bash
python -m pip install -e ".[server,client]"
python -m unittest discover -s tests -v
```

A test file being present does not mean tests have passed; check GitHub Actions.

## Still not implemented

- Production hosting, trusted DNS/TLS setup, and live remote deployment.
- Live test with an external AI application using the MCP adapter.
- Durable multi-device synchronization and durable grant storage.
- Model-controlled GitHub/device tool execution.
- Persistent background workers, task scheduling, and return briefings.
- Automatic tone/personality learning.
- Health, browser, device, or external account integrations.
- Production-grade persistent rate limiting, multi-worker session storage, and formal security review.

GitHub stores code and records; it does not itself keep an AI agent working after a chat ends.

## Security

Keep the vault directory outside Git. Never commit passwords, API keys, tokens, private keys, recovery codes, plaintext conversations, or health data. The local vault and remote service are development foundations, not formally audited production security systems.
