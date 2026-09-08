from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any


class ConversationStore:
    """Persistent conversation storage for a simple company-ready chat app."""

    def __init__(self, storage_dir: str | None = None):
        self.storage_dir = Path(storage_dir or os.path.join(os.getcwd(), "data"))
        self.storage_dir.mkdir(parents=True, exist_ok=True)

    def _user_file(self, username: str) -> Path:
        safe_name = (username or "guest").replace("/", "_").replace("\\", "_")
        return self.storage_dir / f"{safe_name}.json"

    def save_messages(self, username: str, messages: list[dict[str, Any]]) -> None:
        file_path = self._user_file(username)
        with open(file_path, "w", encoding="utf-8") as fh:
            json.dump(messages, fh, ensure_ascii=False, indent=2)

    def load_messages(self, username: str) -> list[dict[str, Any]]:
        file_path = self._user_file(username)
        if not file_path.exists():
            return []
        try:
            with open(file_path, "r", encoding="utf-8") as fh:
                content = json.load(fh)
                return content if isinstance(content, list) else []
        except (json.JSONDecodeError, OSError):
            return []

    def clear_messages(self, username: str) -> None:
        file_path = self._user_file(username)
        if file_path.exists():
            file_path.unlink()
