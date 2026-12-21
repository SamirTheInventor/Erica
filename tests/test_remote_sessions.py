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

    def test_private_memory_requires_authentication(self):
        response = self.client.get("/v1/memory")
        self.assertEqual(response.status_code, 401)

    def test_login_save_read_and_logout(self):
        login = self.client.post("/v1/session", json={"password":"correct-horse-battery-staple"})
        self.assertEqual(login.status_code, 201)
        token = login.json()["access_token"]
        headers = {"Authorization":f"Bearer {token}"}
        self.assertTrue(self.client.get("/v1/session", headers=headers).json()["authenticated"])
        saved = self.client.post("/v1/memory", headers=headers,
            json={"content":"ERICA remote session test", "category":"project"})
        self.assertEqual(saved.status_code, 201)
        found = self.client.get("/v1/memory?query=remote%20session", headers=headers).json()["items"]
        self.assertEqual(len(found), 1)
        self.assertEqual(self.client.delete("/v1/session", headers=headers).status_code, 204)
        self.assertEqual(self.client.get("/v1/memory", headers=headers).status_code, 401)

    def test_wrong_password_is_rejected(self):
        response = self.client.post("/v1/session", json={"password":"wrong-password-long"})
        self.assertEqual(response.status_code, 401)

    def test_non_local_http_is_rejected(self):
        client = TestClient(create_app(Path(self.temp.name)), base_url="http://remote.example")
        self.assertEqual(client.get("/health").status_code, 400)
        client.close()


if __name__ == "__main__":
    unittest.main()
