"""Small, transparent intent classification for the chatbot."""

from __future__ import annotations


def classify(message: str) -> str:
    """Return a stable intent label for a plain-text message."""
    text = " ".join(message.casefold().split())

    if not text:
        return "empty"
    if text in {"hi", "hello", "hey"}:
        return "greeting"
    if text in {"bye", "goodbye", "quit", "exit"}:
        return "exit"
    if "your name" in text or "who are you" in text:
        return "identity"
    if "how are you" in text:
        return "wellbeing"
    if "help" in text:
        return "help"
    return "unknown"
