"""Securely exchange a one-time ERICA pairing code and store its token in OS keychain."""
from __future__ import annotations

import getpass
import os

import httpx
import keyring


def main() -> None:
    base_url = os.environ.get("ERICA_SERVER_URL", "").rstrip("/")
    if not base_url:
        base_url = input("ERICA HTTPS service URL: ").strip().rstrip("/")
    if not base_url.startswith("https://"):
        raise SystemExit("Use the trusted ERICA HTTPS URL. Plain HTTP is not accepted.")
    code = getpass.getpass("One-time ERICA pairing code: ").strip()
    if not code:
        raise SystemExit("No pairing code entered.")
    try:
        response = httpx.post(f"{base_url}/v1/pairings/exchange", json={"code": code}, timeout=20.0)
        response.raise_for_status()
        result = response.json()
    except Exception:
        raise SystemExit("Pairing failed. Check the service URL and whether the code is still valid.") from None
    token = result.get("access_token")
    project_id = result.get("project_id")
    if not token or not project_id:
        raise SystemExit("ERICA returned an incomplete pairing response.")
    try:
        keyring.set_password("ERICA", f"{base_url}|{project_id}", token)
    except Exception:
        raise SystemExit("The OS keychain is unavailable. No token was saved.") from None
    print(f"Paired successfully with project: {project_id}")
    print("The scoped token was stored in this device's OS keychain.")
    print("Configure the MCP client with ERICA_SERVER_URL and ERICA_EXPECTED_PROJECT_ID.")
    print("Do not copy the token into a prompt, chat, URL, or repository.")


if __name__ == "__main__":
    main()
