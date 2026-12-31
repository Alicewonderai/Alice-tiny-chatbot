"""A tiny, dependency-free conversational bot for learning projects."""

from __future__ import annotations

from src.intents import classify
from src.responses import response_for


def reply(message: str) -> str:
    """Return a friendly response based on a normalized intent."""
    return response_for(classify(message))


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
        if classify(message) == "exit":
            break


if __name__ == "__main__":
    main()
