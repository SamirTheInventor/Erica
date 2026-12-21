# ERICA Remote Handoff — Scoped Pairing

This is a development API and optional MCP client adapter, not a hosted ERICA instance.

## Owner flow

1. Start the service on a trusted host behind a correctly configured HTTPS reverse proxy.
2. Open the ERICA page at the trusted HTTPS address and enter the vault password there, never in model chat.
3. Enter the exact project ID and client label; create a one-use pairing code.
4. On the second device, clone the `feature/scoped-ai-handoff` branch and install `python -m pip install -e ".[client]"`.
5. Set `ERICA_SERVER_URL` to the trusted HTTPS address and run `erica-pair`. Enter the one-time code at the hidden terminal prompt. The scoped token is stored in the device OS keychain.
6. Configure the AI application's MCP client to launch `erica-mcp`, with `ERICA_SERVER_URL` and `ERICA_EXPECTED_PROJECT_ID` in its environment.
7. The adapter verifies the session and exact project scope before exposing tools.
8. Review connected clients in ERICA. Revoke one client or use **Lock all** to revoke the owner session and all paired clients.

## MCP tools

- `erica_connection_status` — confirms the live scoped session and project ID.
- `erica_search_project_memory(query, limit)` — searches only the authorized project.
- `erica_save_project_memory(content, category)` — saves only to the authorized project.
- `erica_correct_project_memory(record_id, content)` — adds a corrected version and marks the old record superseded.

The adapter does not expose arbitrary file access, shell execution, GitHub write access, owner memory, health data, or administrative controls.

## Important boundaries

- Public GitHub access does not connect a model.
- The MCP adapter works only with AI applications that support local MCP servers and environment configuration.
- The service remains loopback-bound by default and must not be exposed directly to the internet.
- Sessions and pairing grants are process-local; restart revokes them. One worker only.
- Client sessions end when the owner session expires or is revoked.
- No production host, DNS name, TLS configuration, durable grant store, or formal security review is included.
- No live external AI client test has been completed.
- Do not use this development service for real private or health information until deployment and security review are complete.
