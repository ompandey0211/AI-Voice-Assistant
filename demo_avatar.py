from __future__ import annotations

import json
import os
from pathlib import Path


class DemoAvatarController:
    """Simple local controller for demo avatar behavior and onboarding steps."""

    def __init__(self, storage_dir: str | None = None):
        self.storage_dir = Path(storage_dir or os.path.join(os.getcwd(), "data"))
        self.storage_dir.mkdir(parents=True, exist_ok=True)
        self.file_path = self.storage_dir / "demo_avatar.json"

    def default_state(self) -> dict:
        return {
            "speaking": False,
            "mouth_open": False,
            "step_index": 0,
            "steps": [
                "Welcome. I am PINKAI, your business AI assistant.",
                "I can answer questions, summarize documents, and help your team work faster.",
                "Upload a document, ask a question, and I will use the file as context.",
                "Switch AI providers, check saved memory, and explore company-ready workflows.",
            ],
        }

    def load_state(self) -> dict:
        if not self.file_path.exists():
            return self.default_state()
        try:
            with open(self.file_path, "r", encoding="utf-8") as fh:
                content = json.load(fh)
                state = self.default_state()
                state.update(content)
                return state
        except (json.JSONDecodeError, OSError):
            return self.default_state()

    def save_state(self, state: dict) -> None:
        with open(self.file_path, "w", encoding="utf-8") as fh:
            json.dump(state, fh, ensure_ascii=False, indent=2)

    def next_step(self) -> dict:
        state = self.load_state()
        state["speaking"] = True
        state["mouth_open"] = True
        state["step_index"] = min(state.get("step_index", 0) + 1, len(state.get("steps", [])) - 1)
        self.save_state(state)
        return state

    def set_speaking(self, speaking: bool) -> dict:
        state = self.load_state()
        state["speaking"] = bool(speaking)
        state["mouth_open"] = bool(speaking)
        self.save_state(state)
        return state

    def current_message(self) -> str:
        state = self.load_state()
        steps = state.get("steps", [])
        index = min(state.get("step_index", 0), max(len(steps) - 1, 0))
        return steps[index] if steps else "Hello. I am PINKAI."
