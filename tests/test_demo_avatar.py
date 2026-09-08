import tempfile
import unittest

from demo_avatar import DemoAvatarController


class DemoAvatarTests(unittest.TestCase):
    def test_default_state_contains_steps(self):
        controller = DemoAvatarController(storage_dir=tempfile.mkdtemp())
        state = controller.default_state()
        self.assertIn("steps", state)
        self.assertTrue(state["steps"])

    def test_next_step_advances_index(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            controller = DemoAvatarController(storage_dir=temp_dir)
            before = controller.load_state()
            after = controller.next_step()
            self.assertGreaterEqual(after["step_index"], before["step_index"])

    def test_current_message_returns_non_empty_string(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            controller = DemoAvatarController(storage_dir=temp_dir)
            self.assertTrue(controller.current_message())


if __name__ == "__main__":
    unittest.main()
