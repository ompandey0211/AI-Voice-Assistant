import unittest

from document_chat import build_document_context_prompt, extract_text_from_bytes


class DocumentChatTests(unittest.TestCase):
    def test_document_context_prompt_includes_document_summary(self):
        prompt = build_document_context_prompt("Quarterly report", "Customer onboarding guide")
        self.assertIn("Quarterly report", prompt)
        self.assertIn("Customer onboarding guide", prompt)

    def test_extract_text_from_bytes_handles_plain_text(self):
        text = extract_text_from_bytes(b"Alpha\nBeta\nGamma", "txt")
        self.assertIn("Alpha", text)
        self.assertIn("Gamma", text)


if __name__ == "__main__":
    unittest.main()
