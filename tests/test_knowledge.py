import tempfile
import unittest
from pathlib import Path

from erica.knowledge import EricaKnowledgeBase, KnowledgeBaseError, REQUIRED_FILES


class EricaKnowledgeBaseTests(unittest.TestCase):
    def test_loads_all_required_documents_in_canonical_order(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for relative_path in REQUIRED_FILES:
                path = root / relative_path
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(f"Content for {relative_path}", encoding="utf-8")

            knowledge = EricaKnowledgeBase(root)

            self.assertEqual(tuple(knowledge.documents), REQUIRED_FILES)
            self.assertEqual(len(knowledge.documents), 8)
            self.assertIn("Content for START-HERE.md", knowledge.context)
            self.assertIn("ERICA REFERENCE: ROADMAP.md", knowledge.context)

    def test_rejects_missing_required_document(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for relative_path in REQUIRED_FILES[:-1]:
                path = root / relative_path
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("present", encoding="utf-8")

            with self.assertRaisesRegex(KnowledgeBaseError, "ROADMAP.md"):
                EricaKnowledgeBase(root)

    def test_rejects_empty_required_document(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for relative_path in REQUIRED_FILES:
                path = root / relative_path
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("" if relative_path == "README.md" else "present", encoding="utf-8")

            with self.assertRaisesRegex(KnowledgeBaseError, "README.md"):
                EricaKnowledgeBase(root)


if __name__ == "__main__":
    unittest.main()
