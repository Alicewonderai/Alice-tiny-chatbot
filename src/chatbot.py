"""A tiny, dependency-free conversational bot for learning projects."""

from __future__ import annotations


def reply(message: str) -> str:
    """Return a friendly response to a small set of common messages."""
    cleaned = " ".join(message.strip().lower().split())
    if not cleaned:
        return "Say something and I'll do my best!"
    if cleaned in {"hi", "hello", "hey"} or cleaned.startswith(("hi ", "hello ")):
        return "Hello! I'm Alice's tiny chatbot. 🌷"
    if "your name" in cleaned:
        return "I'm a tiny rule-based chatbot."
    if "help" in cleaned:
        return "Try saying hello, asking my name, or asking how I'm doing."
    if "how are you" in cleaned:
        return "I'm running happily. Thanks for asking!"
    if cleaned in {"bye", "goodbye", "exit", "quit"}:
        return "Goodbye! Keep learning one small step at a time."
    return "I'm still learning. Try 'help' to see what I understand."


def main() -> None:
    print("Alice's tiny chatbot — type 'quit' to leave.")
    while True:
        try:
            message = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye!")
            break
        answer = reply(message)
        print(f"Bot: {answer}")
        if message.strip().lower() in {"bye", "goodbye", "exit", "quit"}:
            break


if __name__ == "__main__":
    main()
