import unittest

from src.context import ConversationContext, ConversationTurn


class ConversationContextTests(unittest.TestCase):
    def test_keeps_recent_turns_only(self):
        context = ConversationContext(max_turns=2)
        context.add_turn(" first ", " reply one ")
        context.add_turn("second", "reply two")
        context.add_turn("third", "reply three")

        self.assertEqual(
            context.history,
            (
                ConversationTurn("second", "reply two"),
                ConversationTurn("third", "reply three"),
            ),
        )

    def test_history_is_an_immutable_snapshot(self):
        context = ConversationContext()
        context.add_turn("hello", "hi")

        history = context.history
        context.add_turn("how are you?", "well")

        self.assertEqual(len(history), 1)
        self.assertEqual(len(context.history), 2)
        self.assertIsInstance(history, tuple)

    def test_clear_removes_all_turns(self):
        context = ConversationContext()
        context.add_turn("hello", "hi")
        context.clear()

        self.assertEqual(context.history, ())

    def test_requires_a_positive_integer_limit(self):
        for invalid_limit in (0, -1, True, 1.5):
            with self.subTest(invalid_limit=invalid_limit):
                with self.assertRaises(ValueError):
                    ConversationContext(max_turns=invalid_limit)

    def test_rejects_empty_messages(self):
        context = ConversationContext()
        with self.assertRaises(ValueError):
            context.add_turn("   ", "reply")
        with self.assertRaises(ValueError):
            context.add_turn("hello", " ")

    def test_reports_its_limit(self):
        context = ConversationContext(max_turns=4)
        self.assertEqual(context.max_turns, 4)


if __name__ == "__main__":
    unittest.main()
