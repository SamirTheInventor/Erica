import json
import tempfile
import unittest
from pathlib import Path

from erica.assistant import EricaAssistant
from erica.core import EricaCore
from erica.vault import Vault


class FakeProvider:
    def __init__(self, answer="ERICA test response"):
        self.answer = answer
        self.messages = None

    def complete(self, messages):
        self.messages = messages
        return self.answer


class EricaAssistantTests(unittest.TestCase):
    def test_reply_uses_memory_and_archives_both_sides(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            vault = Vault.create(root, "correct-horse-battery-staple")
            with EricaCore(root, vault) as core:
                core.remember("The user's project is ERICA.", category="project")
                provider = FakeProvider()
                assistant = EricaAssistant(core, provider, conversation_id="test-session")
                answer = assistant.reply("Continue my project.")
                self.assertEqual(answer, "ERICA test response")
                prompt = provider.messages[0]["content"]
                self.assertIn("The user's project is ERICA.", prompt)
                records = [r for r in core.memory.list(limit=20) if r["category"] == "conversation"]
                decoded = [json.loads(r["content"]) for r in records]
                self.assertEqual({r["role"] for r in decoded}, {"user", "assistant"})
                self.assertTrue(all(r["conversation_id"] == "test-session" for r in decoded))


if __name__ == "__main__":
    unittest.main()
