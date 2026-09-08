import unittest

from chatbot import build_system_prompt, list_supported_providers, normalize_provider


class ChatbotProviderTests(unittest.TestCase):
    def test_build_system_prompt_mentions_company_and_use_case(self):
        prompt = build_system_prompt("Acme Corp", "internal operations assistant")
        self.assertIn("Acme Corp", prompt)
        self.assertIn("internal operations assistant", prompt)

    def test_supported_providers_includes_all_primary_ai_services(self):
        providers = list_supported_providers()
        self.assertIn("groq", providers)
        self.assertIn("openai", providers)
        self.assertIn("gemini", providers)

    def test_provider_names_are_normalized(self):
        self.assertEqual(normalize_provider("  Groq  "), "groq")
        self.assertEqual(normalize_provider("GEMINI"), "gemini")
        self.assertEqual(normalize_provider("OpenAI"), "openai")


if __name__ == "__main__":
    unittest.main()
