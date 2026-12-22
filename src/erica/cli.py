"""Local CLI for ERICA's encrypted memory and model-connected assistant."""
from __future__ import annotations

import argparse
import getpass
from pathlib import Path

from .assistant import EricaAssistant
from .core import EricaCore
from .knowledge import EricaKnowledgeBase, KnowledgeBaseError
from .provider import ModelConfig, ProviderError
from .vault import Vault, VaultAlreadyExists, VaultError

DEFAULT_DATA = Path.home() / ".erica"
DEFAULT_KNOWLEDGE_BASE = Path(__file__).resolve().parents[2]


def main() -> int:
    parser = argparse.ArgumentParser(prog="erica", description="ERICA personal intelligence bridge")
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA, help="Private data directory (default: ~/.erica)")
    parser.add_argument(
        "--knowledge-base",
        type=Path,
        default=DEFAULT_KNOWLEDGE_BASE,
        help="ERICA repository checkout containing the required Markdown files",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("init", help="Create a new encrypted local vault")
    add = commands.add_parser("remember", help="Store a private memory")
    add.add_argument("--category", default="general")
    search = commands.add_parser("recall", help="Search decrypted memories after authentication")
    search.add_argument("query")
    forget = commands.add_parser("forget", help="Permanently delete one memory record")
    forget.add_argument("record_id")
    correct = commands.add_parser("correct", help="Replace the content of one memory record")
    correct.add_argument("record_id")
    commands.add_parser("status", help="Authenticate and show local ERICA status")
    commands.add_parser("chat", help="Start an interactive conversation through a configured AI model")
    args = parser.parse_args()

    try:
        if args.command == "init":
            password = getpass.getpass("Create a unique vault password (12+ characters): ")
            confirmation = getpass.getpass("Confirm password: ")
            if password != confirmation:
                print("Passwords did not match.")
                return 2
            vault = Vault.create(args.data, password)
            vault.lock()
            print("ERICA vault created. Keep the password safe; it cannot be recovered by ERICA.")
            print(f"Private data directory: {args.data}")
            return 0

        password = getpass.getpass("ERICA vault password: ")
        with EricaCore.authenticate(args.data, password) as erica:
            if args.command == "status":
                for key, value in erica.status().items():
                    print(f"{key}: {value}")
            elif args.command == "remember":
                content = input("Memory to save: ").strip()
                record_id = erica.remember(content, category=args.category, source="user")
                print(f"Memory saved: {record_id}")
            elif args.command == "recall":
                results = erica.recall(args.query)
                if not results:
                    print("No matching memories.")
                for item in results:
                    print(f"[{item['created_at']}] ({item['category']}) {item['content']}")
            elif args.command == "forget":
                print("Memory deleted." if erica.forget(args.record_id) else "Memory not found.")
            elif args.command == "correct":
                content = input("Corrected memory text: ").strip()
                print("Memory updated." if erica.correct(args.record_id, content) else "Memory not found.")
            elif args.command == "chat":
                # Validate the complete public ERICA bootstrap before contacting a model.
                knowledge_base = EricaKnowledgeBase(args.knowledge_base)
                config = ModelConfig.from_environment()
                assistant = EricaAssistant(erica, config, knowledge_base=knowledge_base)
                print(f"ERICA connected to model: {config.model}")
                print(f"Loaded {len(knowledge_base.documents)} required ERICA reference files.")
                print("Type /exit to end this session. Conversation turns are encrypted in local memory.")
                while True:
                    try:
                        message = input("\nYou: ").strip()
                    except EOFError:
                        break
                    if message.casefold() in {"/exit", "/quit"}:
                        break
                    if not message:
                        continue
                    try:
                        print(f"\nERICA: {assistant.reply(message)}")
                    except ProviderError as exc:
                        print(f"ERICA connection error: {exc}")
                print("ERICA session ended.")
        return 0
    except (VaultAlreadyExists, VaultError, ProviderError, KnowledgeBaseError) as exc:
        print(str(exc))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
