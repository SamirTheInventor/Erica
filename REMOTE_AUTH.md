# ERICA Remote Authentication — Initial Milestone

This branch introduces the first remote-session service. It is a development milestone, not a production deployment.

## Intended flow

1. Open the ERICA secure login page on the trusted service over HTTPS.
2. Enter the local vault password only into that page.
3. The service unlocks the existing encrypted vault and issues a random, short-lived bearer session.
4. Authenticated clients can read and write encrypted memory through the API.
5. Locking the session revokes the bearer token and closes the in-memory vault handle.

Never send the vault password, bearer token, or provider API key in ordinary model chat or commit them to Git.

## Runtime boundary

The service is process-local and sessions are held in memory. Restarting the service invalidates sessions. It must run as a single process for this initial implementation. The default listener binds only to loopback (`127.0.0.1:8765`). Put a trusted HTTPS reverse proxy in front of it for remote access; do not expose the application port directly to the internet. The proxy must forward the original HTTPS scheme so the application can reject remote plaintext HTTP.

The initial in-process login throttle resets on process restart. A production deployment still needs persistent rate limiting, a reviewed proxy configuration, monitoring, backups/recovery, security review, and multi-worker-safe session storage.

## Run locally

Install the optional service dependencies:

```bash
python -m pip install -e ".[server]"
```

Create or use an existing vault, then run:

```bash
erica-server
```

Open `http://127.0.0.1:8765` locally. Localhost is permitted for development only. Remote access must use HTTPS through a trusted reverse proxy.

## API

- `GET /health` — public service status only.
- `POST /v1/session` — authenticate through the dedicated interface; returns a short-lived bearer token.
- `GET /v1/session` — verify the current session.
- `DELETE /v1/session` — revoke the current session and lock its vault handle.
- `GET /v1/memory` — list or search authorized memories.
- `POST /v1/memory` — save an authorized memory.

All private routes require a bearer token. The web interface stores the token in session storage and clears it on logout or expiry. This initial service does not yet provide multi-device sync, a background worker, or model tool execution.
