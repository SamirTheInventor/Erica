# ERICA Remote Handoff — Scoped Pairing

This is a development API for a controlled, one-project handoff. It is not a hosted ERICA instance.

## Owner flow

1. Start the service on a trusted host and expose it only through a correctly configured HTTPS reverse proxy.
2. Open the ERICA page at the service's trusted HTTPS address.
3. Enter the vault password in the ERICA page, never in model chat.
4. Enter the exact project ID and a descriptive client label, then create a one-time pairing code.
5. Give that code only to the intended client through its secure connection/configuration interface. It expires after five minutes and can be used once.
6. Review connected clients in ERICA. Revoke an individual client or use **Lock all** to revoke the owner session and every paired client.

## Client exchange

The client exchanges the owner-issued code:

```http
POST /v1/pairings/exchange
Content-Type: application/json

{"code":"<one-time-code>"}
```

It receives a short-lived bearer token limited to the named project. The client must store that token in its own secret store, not in conversation history, prompts, URLs, or logs.

Verify the session:

```http
GET /v1/session
Authorization: Bearer <scoped-token>
```

A successful response identifies `access: "project"` and the exact `project_id`. The client must not report Connected until this response succeeds and matches the owner-approved scope.

Read or search only that project:

```http
GET /v1/memory?limit=50
Authorization: Bearer <scoped-token>
```

Save a project record; the server assigns the token's project scope even if the client omits `project_id`:

```http
POST /v1/memory
Authorization: Bearer <scoped-token>
Content-Type: application/json

{"content":"Updated project decision","category":"project"}
```

A scoped client receives 403 if it asks for another project. It cannot create pairings, list clients, revoke other clients, or use owner-only operations.

## Important boundaries

- Reading the public GitHub repository does not connect a model.
- This REST API does not automatically integrate with every AI chat product. A compatible client must be able to make HTTPS requests and keep its bearer token in protected configuration. A supported MCP/connector adapter is a separate integration.
- The service remains loopback-bound by default and must not be exposed directly to the internet.
- The current session index and pairing grants are process-local. Restart revokes all sessions and pairing codes.
- Client sessions end when the owner session expires or is revoked. The initial service is single-process only.
- There is no production host, DNS name, TLS configuration, external AI connector, durable grant store, or formal security review included here.
- Do not use this development service for real private or health information until deployment and security review are complete.
