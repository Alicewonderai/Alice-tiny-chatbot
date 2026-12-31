import unittest

from src.intents import classify


class IntentTests(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(classify(" HELLO "), "greeting")

    def test_help(self):
        self.assertEqual(classify("can you help me"), "help")

    def test_identity(self):
        self.assertEqual(classify("what is your name"), "identity")
        self.assertEqual(classify("who are you?"), "identity")

    def test_wellbeing(self):
        self.assertEqual(classify("HOW ARE YOU?"), "wellbeing")

    def test_exit(self):
        self.assertEqual(classify("quit"), "exit")
        self.assertEqual(classify("  goodbye  "), "exit")

    def test_empty_and_unknown(self):
        self.assertEqual(classify("  "), "empty")
        self.assertEqual(classify("weather tomorrow"), "unknown")


if __name__ == "__main__":
    unittest.main()
