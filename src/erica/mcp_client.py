"""MCP adapter for a project-scoped ERICA remote session."""
from __future__ import annotations

import os
from typing import Any

import httpx
import keyring
from mcp.server.fastmcp import FastMCP


def _configuration() -> tuple[str, str, str]:
    base_url = os.environ.get("ERICA_SERVER_URL", "").rstrip("/")
    expected_project = os.environ.get("ERICA_EXPECTED_PROJECT_ID", "")
    token = os.environ.get("ERICA_SESSION_TOKEN", "")
    if not base_url or not expected_project:
        raise SystemExit("Set ERICA_SERVER_URL and ERICA_EXPECTED_PROJECT_ID in the MCP client configuration.")
    if not token:
        token = keyring.get_password("ERICA", f"{base_url}|{expected_project}") or ""
    if not token:
        raise SystemExit("No ERICA client token found. Run erica-pair on this device first.")
    return base_url, expected_project, token


def create_mcp_client(base_url: str, expected_project: str, token: str) -> FastMCP:
    http = httpx.Client(base_url=base_url, headers={"Authorization": f"Bearer {token}"}, timeout=20.0)
    try:
        response = http.get("/v1/session")
        response.raise_for_status()
        session = response.json()
    except Exception:
        http.close()
        raise SystemExit("ERICA connection verification failed. No tools were started.") from None

    if session.get("authenticated") is not True or session.get("access") != "project" or session.get("project_id") != expected_project:
        http.close()
        raise SystemExit("ERICA scope verification failed. The expected project was not authorized.")

    mcp = FastMCP("ERICA — project-scoped memory")

    @mcp.tool()
    def erica_connection_status() -> dict[str, Any]:
        """Re-check the live ERICA session and owner-approved project scope."""
        try:
            response = http.get("/v1/session")
            response.raise_for_status()
            current = response.json()
        except Exception:
            return {
                "connected": False,
                "reason": "The ERICA session is unavailable, expired, or revoked.",
                "access": None,
                "project_id": expected_project,
            }

        if (
            current.get("authenticated") is not True
            or current.get("access") != "project"
            or current.get("project_id") != expected_project
        ):
            return {
                "connected": False,
                "reason": "The live ERICA session no longer has the approved project scope.",
                "access": current.get("access"),
                "project_id": current.get("project_id"),
            }

        return {
            "connected": True,
            "identity": current.get("identity"),
            "access": "project",
            "project_id": expected_project,
            "client_label": current.get("client_label"),
            "expires_in": current.get("expires_in"),
        }

    @mcp.tool()
    def erica_search_project_memory(query: str, limit: int = 20) -> dict[str, Any]:
        """Search only the project authorized by the ERICA owner."""
        response = http.get("/v1/memory", params={"query": query, "limit": max(1, min(limit, 100))})
        response.raise_for_status()
        result = response.json()
        if result.get("project_id") != expected_project:
            raise RuntimeError("ERICA returned a project scope mismatch.")
        return result

    @mcp.tool()
    def erica_save_project_memory(content: str, category: str = "project") -> dict[str, Any]:
        """Save a record to the owner-approved ERICA project only."""
        response = http.post("/v1/memory", json={"content": content, "category": category})
        response.raise_for_status()
        result = response.json()
        if result.get("project_id") != expected_project:
            raise RuntimeError("ERICA returned a project scope mismatch.")
        return result


    @mcp.tool()
    def erica_correct_project_memory(record_id: str, content: str) -> dict[str, Any]:
        """Correct a project record while preserving the previous version as superseded history."""
        response = http.post(
            f"/v1/memory/{record_id}/correct",
            json={"content": content},
        )
        response.raise_for_status()
        result = response.json()
        if result.get("project_id") != expected_project:
            raise RuntimeError("ERICA returned a project scope mismatch.")
        return result

    return mcp


def main() -> None:
    base_url = os.environ.get("ERICA_SERVER_URL", "").rstrip("/")
    expected_project = os.environ.get("ERICA_EXPECTED_PROJECT_ID", "")
    token = os.environ.get("ERICA_SESSION_TOKEN", "")
    if not token and base_url:
        token = keyring.get_password("ERICA", f"{base_url}|{expected_project}") or ""
    if not base_url or not expected_project or not token:
        raise SystemExit("Set ERICA_SERVER_URL and ERICA_EXPECTED_PROJECT_ID; run erica-pair first.")
    create_mcp_client(base_url, expected_project, token).run(transport="stdio")


if __name__ == "__main__":
    main()
