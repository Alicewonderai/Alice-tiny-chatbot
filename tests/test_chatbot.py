import unittest

from src.chatbot import reply


class ReplyTests(unittest.TestCase):
    def test_greeting_is_case_insensitive(self):
        self.assertEqual(reply("HELLO"), "Hello! I'm Alice's tiny chatbot. 🌷")

    def test_whitespace_is_normalized(self):
        self.assertEqual(reply("  your   name? "), "I'm a tiny rule-based chatbot.")

    def test_empty_message_gets_prompt(self):
        self.assertIn("Say something", reply("   "))

    def test_help_lists_supported_actions(self):
        self.assertIn("hello", reply("help"))

    def test_wellbeing_has_a_response(self):
        self.assertIn("running happily", reply("how are you?"))

    def test_exit_has_a_friendly_response(self):
        self.assertIn("Goodbye", reply("  goodbye  "))

    def test_unknown_message_has_fallback(self):
        self.assertIn("still learning", reply("tell me a secret"))


if __name__ == "__main__":
    unittest.main()
