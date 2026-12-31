"""Response selection for the dependency-free chatbot."""

from __future__ import annotations

RESPONSES: dict[str, str] = {
    "empty": "Say something and I'll do my best!",
    "greeting": "Hello! I'm Alice's tiny chatbot. 🌷",
    "identity": "I'm a tiny rule-based chatbot.",
    "wellbeing": "I'm running happily. Thanks for asking!",
    "help": "Try saying hello, asking my name, or asking how I'm doing.",
    "exit": "Goodbye! Keep learning one small step at a time.",
    "unknown": "I'm still learning. Try 'help' to see what I understand.",
}


def response_for(intent: str) -> str:
    """Return the response for an intent, falling back safely when unknown."""
    return RESPONSES.get(intent, RESPONSES["unknown"])
