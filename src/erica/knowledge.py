"""Load ERICA's canonical public knowledge files for the local prototype."""
from __future__ import annotations

from pathlib import Path


REQUIRED_FILES = (
    "START-HERE.md",
    "AGENTS.md",
    "README.md",
    "CONNECTION_PROTOCOL.md",
    "CORE/IDENTITY.md",
    "CORE/SECURITY.md",
    "MEMORY/ARCHITECTURE.md",
    "ROADMAP.md",
)


class KnowledgeBaseError(RuntimeError):
    """The configured ERICA knowledge base is incomplete or unreadable."""


class EricaKnowledgeBase:
    """Validated snapshot of the required ERICA repository documents."""

    def __init__(self, repository: str | Path):
        self.repository = Path(repository).expanduser().resolve()
        if not self.repository.is_dir():
            raise KnowledgeBaseError(
                f"ERICA knowledge-base directory does not exist: {self.repository}"
            )

        self.documents: dict[str, str] = {}
        failures: list[str] = []
        for relative_path in REQUIRED_FILES:
            path = self.repository / relative_path
            try:
                content = path.read_text(encoding="utf-8").strip()
            except (OSError, UnicodeError):
                failures.append(relative_path)
                continue
            if not content:
                failures.append(relative_path)
                continue
            self.documents[relative_path] = content

        if failures:
            missing = ", ".join(failures)
            raise KnowledgeBaseError(
                "ERICA knowledge base is incomplete; missing, empty, or unreadable: "
                + missing
            )

    @property
    def context(self) -> str:
        """Return the validated documents as clearly delimited reference material."""
        sections = []
        for relative_path in REQUIRED_FILES:
            sections.append(
                f"===== ERICA REFERENCE: {relative_path} =====\n"
                f"{self.documents[relative_path]}"
            )
        return "\n\n".join(sections)
