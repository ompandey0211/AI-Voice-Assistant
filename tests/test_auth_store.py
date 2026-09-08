import tempfile
import unittest

from auth_store import AuthStore


class AuthStoreTests(unittest.TestCase):
    def test_register_and_validate_user(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            store = AuthStore(storage_dir=temp_dir)
            self.assertTrue(store.register_user("alice", "secret123"))
            result = store.validate_user("alice", "secret123")
            self.assertIsNotNone(result)
            self.assertEqual(result["username"], "alice")

    def test_duplicate_registration_fails(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            store = AuthStore(storage_dir=temp_dir)
            self.assertTrue(store.register_user("alice", "secret123"))
            self.assertFalse(store.register_user("alice", "secret123"))

    def test_invalid_password_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            store = AuthStore(storage_dir=temp_dir)
            store.register_user("alice", "secret123")
            self.assertIsNone(store.validate_user("alice", "wrongpass"))


if __name__ == "__main__":
    unittest.main()
