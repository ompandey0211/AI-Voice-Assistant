import os
import tempfile
import unittest

from conversation_store import ConversationStore


class ConversationStoreTests(unittest.TestCase):
    def test_save_and_load_round_trip(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            store = ConversationStore(storage_dir=temp_dir)
            messages = [
                {"role": "user", "content": "Hello"},
                {"role": "assistant", "content": "Hi there"},
            ]
            store.save_messages("demo-user", messages)
            loaded = store.load_messages("demo-user")
            self.assertEqual(loaded, messages)

    def test_missing_user_returns_empty_history(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            store = ConversationStore(storage_dir=temp_dir)
            self.assertEqual(store.load_messages("missing-user"), [])

    def test_clear_history_removes_user_data(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            store = ConversationStore(storage_dir=temp_dir)
            store.save_messages("demo-user", [{"role": "user", "content": "Hello"}])
            store.clear_messages("demo-user")
            self.assertEqual(store.load_messages("demo-user"), [])


if __name__ == "__main__":
    unittest.main()
