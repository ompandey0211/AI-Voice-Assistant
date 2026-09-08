from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Any


class AuthStore:
    """Simple local authentication layer for a company-friendly prototype."""

    def __init__(self, storage_dir: str | None = None):
        self.storage_dir = Path(storage_dir or os.path.join(os.getcwd(), "data"))
        self.storage_dir.mkdir(parents=True, exist_ok=True)
        self.file_path = self.storage_dir / "auth.json"

    def _hash_password(self, password: str) -> str:
        return hashlib.sha256(password.encode("utf-8")).hexdigest()

    def _read_store(self) -> dict[str, Any]:
        if not self.file_path.exists():
            return {}
        try:
            with open(self.file_path, "r", encoding="utf-8") as fh:
                data = json.load(fh)
                return data if isinstance(data, dict) else {}
        except (json.JSONDecodeError, OSError):
            return {}

    def _write_store(self, data: dict[str, Any]) -> None:
        with open(self.file_path, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)

    def register_user(self, username: str, password: str, is_admin: bool = False) -> bool:
        username = (username or "").strip()
        if not username or not password:
            return False
        store = self._read_store()
        if username in store:
            return False
        store[username] = {
            "password_hash": self._hash_password(password),
            "is_admin": is_admin,
        }
        self._write_store(store)
        return True

    def validate_user(self, username: str, password: str) -> dict[str, Any] | None:
        username = (username or "").strip()
        if not username or not password:
            return None
        store = self._read_store()
        user = store.get(username)
        if not user:
            return None
        if user.get("password_hash") == self._hash_password(password):
            return {"username": username, "is_admin": bool(user.get("is_admin"))}
        return None

    def list_users(self) -> list[str]:
        return sorted(self._read_store().keys())

    def set_admin(self, username: str, is_admin: bool) -> bool:
        username = (username or "").strip()
        if not username:
            return False
        store = self._read_store()
        if username not in store:
            return False
        store[username]["is_admin"] = bool(is_admin)
        self._write_store(store)
        return True
