import unittest

from src.chatbot import reply


class ReplyTests(unittest.TestCase):
    def test_greeting_is_case_insensitive(self):
        self.assertIn("Hello", reply("HELLO"))

    def test_whitespace_is_normalized(self):
        self.assertIn("tiny rule-based", reply("  your   name? "))

    def test_empty_message_gets_prompt(self):
        self.assertIn("Say something", reply("   "))

    def test_help_lists_supported_actions(self):
        self.assertIn("hello", reply("help"))

    def test_unknown_message_has_fallback(self):
        self.assertIn("still learning", reply("tell me a secret"))


if __name__ == "__main__":
    unittest.main()
