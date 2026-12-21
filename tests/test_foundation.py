import json
import tempfile
import unittest
from pathlib import Path

from erica.core import EricaCore
from erica.vault import InvalidPassword, Vault, VaultAlreadyExists, VaultError


class EricaFoundationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_vault_create_unlock_and_wrong_password(self):
        vault = Vault.create(self.root, "correct-horse-battery-staple")
        self.assertTrue(vault.is_unlocked)
        vault.lock()
        with self.assertRaises(InvalidPassword):
            Vault.unlock(self.root, "wrong-password")
        reopened = Vault.unlock(self.root, "correct-horse-battery-staple")
        self.assertTrue(reopened.is_unlocked)

    def test_reject_unsafe_scrypt_parameters_before_derivation(self):
        Vault.create(self.root, "correct-horse-battery-staple").lock()
        metadata_path = self.root / "vault.json"
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        metadata["n"] = 2**40
        metadata_path.write_text(json.dumps(metadata), encoding="utf-8")
        with self.assertRaises(VaultError):
            Vault.unlock(self.root, "correct-horse-battery-staple")

    def test_prevent_overwriting_existing_vault(self):
        Vault.create(self.root, "correct-horse-battery-staple").lock()
        with self.assertRaises(VaultAlreadyExists):
            Vault.create(self.root, "another-secure-password")

    def test_memory_round_trip_search_correction_and_deletion(self):
        vault = Vault.create(self.root, "correct-horse-battery-staple")
        with EricaCore(self.root, vault) as erica:
            record_id = erica.remember(
                "User is developing the ERICA project.",
                category="project",
            )
            results = erica.recall("ERICA")
            self.assertEqual(len(results), 1)
            self.assertEqual(results[0]["id"], record_id)
            self.assertEqual(results[0]["category"], "project")
            self.assertTrue(erica.correct(record_id, "ERICA has a persistent memory foundation."))
            self.assertEqual(len(erica.recall("developing")), 0)
            self.assertEqual(len(erica.recall("persistent memory")), 1)
            self.assertTrue(erica.forget(record_id))
            self.assertEqual(erica.recall("persistent memory"), [])

    def test_memory_database_does_not_contain_plaintext(self):
        vault = Vault.create(self.root, "correct-horse-battery-staple")
        with EricaCore(self.root, vault) as erica:
            erica.remember("private phrase: violet comet", category="private")
        raw = (self.root / "memory.sqlite3").read_bytes()
        self.assertNotIn(b"violet comet", raw)


if __name__ == "__main__":
    unittest.main()
