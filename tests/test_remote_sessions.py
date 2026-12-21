import tempfile
import unittest
from pathlib import Path

from fastapi.testclient import TestClient

from erica.server import create_app
from erica.vault import Vault


class RemoteSessionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        root = Path(self.temp.name)
        Vault.create(root, "correct-horse-battery-staple").lock()
        self.client = TestClient(create_app(root), base_url="https://testserver")

    def tearDown(self):
        self.client.close()
        self.temp.cleanup()

    def login_owner(self):
        response = self.client.post(
            "/v1/session",
            json={"password": "correct-horse-battery-staple"},
        )
        self.assertEqual(response.status_code, 201)
        return response.json()["access_token"]

    def test_private_memory_requires_authentication(self):
        self.assertEqual(self.client.get("/v1/memory").status_code, 401)

    def test_owner_login_save_read_and_logout(self):
        token = self.login_owner()
        headers = {"Authorization": f"Bearer {token}"}
        self.assertTrue(self.client.get("/v1/session", headers=headers).json()["authenticated"])
        saved = self.client.post(
            "/v1/memory",
            headers=headers,
            json={"content": "owner-only record", "category": "private"},
        )
        self.assertEqual(saved.status_code, 201)
        self.assertEqual(len(self.client.get("/v1/memory", headers=headers).json()["items"]), 1)
        self.assertEqual(self.client.delete("/v1/session", headers=headers).status_code, 204)
        self.assertEqual(self.client.get("/v1/memory", headers=headers).status_code, 401)

    def test_project_pairing_is_one_time_and_scoped(self):
        owner = self.login_owner()
        owner_headers = {"Authorization": f"Bearer {owner}"}
        for project_id, content in [
            ("atlas", "Atlas decision: SQLite for local tests"),
            ("birch", "Birch private decision"),
        ]:
            response = self.client.post(
                "/v1/memory",
                headers=owner_headers,
                json={"content": content, "category": "project", "project_id": project_id},
            )
            self.assertEqual(response.status_code, 201)

        pairing = self.client.post(
            "/v1/pairings",
            headers=owner_headers,
            json={"project_id": "atlas", "client_label": "Second device"},
        )
        self.assertEqual(pairing.status_code, 201)
        code = pairing.json()["pairing_code"]
        exchange = self.client.post("/v1/pairings/exchange", json={"code": code})
        self.assertEqual(exchange.status_code, 201)
        client_token = exchange.json()["access_token"]
        client_headers = {"Authorization": f"Bearer {client_token}"}

        visible = self.client.get("/v1/memory", headers=client_headers).json()["items"]
        self.assertEqual([item["content"] for item in visible], ["Atlas decision: SQLite for local tests"])
        denied = self.client.get("/v1/memory?project_id=birch", headers=client_headers)
        self.assertEqual(denied.status_code, 403)
        denied_write = self.client.post(
            "/v1/memory",
            headers=client_headers,
            json={"content": "wrong project", "project_id": "birch"},
        )
        self.assertEqual(denied_write.status_code, 403)
        saved = self.client.post(
            "/v1/memory",
            headers=client_headers,
            json={"content": "Atlas corrected decision", "category": "project"},
        )
        self.assertEqual(saved.status_code, 201)
        self.assertEqual(saved.json()["project_id"], "atlas")

        corrected = self.client.post(
            f"/v1/memory/{saved.json()['id']}/correct",
            headers=client_headers,
            json={"content": "Atlas final decision after review"},
        )
        self.assertEqual(corrected.status_code, 201)
        current = self.client.get(
            "/v1/memory?query=Atlas%20final",
            headers=client_headers,
        ).json()["items"]
        self.assertEqual(len(current), 1)
        self.assertEqual(current[0]["content"], "Atlas final decision after review")
        history = self.client.get(
            "/v1/memory?query=Atlas%20corrected&include_superseded=true",
            headers=client_headers,
        ).json()["items"]
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["status"], "superseded")
        self.assertEqual(history[0]["superseded_by"], corrected.json()["current_id"])

        self.assertEqual(
            self.client.post("/v1/pairings/exchange", json={"code": code}).status_code,
            401,
        )

        clients = self.client.get("/v1/clients", headers=owner_headers).json()["clients"]
        self.assertEqual(len(clients), 1)
        self.assertEqual(clients[0]["project_id"], "atlas")
        self.assertEqual(
            self.client.delete(f"/v1/clients/{clients[0]['session_id']}", headers=owner_headers).status_code,
            204,
        )
        self.assertEqual(self.client.get("/v1/memory", headers=client_headers).status_code, 401)
        self.assertEqual(self.client.get("/v1/memory", headers=owner_headers).status_code, 200)

    def test_pairing_expires_and_owner_logout_revokes_clients(self):
        owner = self.login_owner()
        owner_headers = {"Authorization": f"Bearer {owner}"}
        pairing = self.client.post(
            "/v1/pairings",
            headers=owner_headers,
            json={"project_id": "atlas", "client_label": "Laptop"},
        )
        code = pairing.json()["pairing_code"]
        manager = self.client.app.state.session_manager
        manager._pairings[manager._digest(code)].expires_at = 0
        self.assertEqual(self.client.post("/v1/pairings/exchange", json={"code": code}).status_code, 401)

        pairing = self.client.post(
            "/v1/pairings",
            headers=owner_headers,
            json={"project_id": "atlas", "client_label": "Laptop"},
        )
        client_token = self.client.post(
            "/v1/pairings/exchange",
            json={"code": pairing.json()["pairing_code"]},
        ).json()["access_token"]
        self.client.delete("/v1/session", headers=owner_headers)
        self.assertEqual(
            self.client.get("/v1/memory", headers={"Authorization": f"Bearer {client_token}"}).status_code,
            401,
        )

    def test_wrong_password_is_rejected(self):
        response = self.client.post("/v1/session", json={"password": "wrong-password-long"})
        self.assertEqual(response.status_code, 401)

    def test_non_local_http_is_rejected(self):
        client = TestClient(create_app(Path(self.temp.name)), base_url="http://remote.example")
        self.assertEqual(client.get("/health").status_code, 400)
        client.close()


if __name__ == "__main__":
    unittest.main()
