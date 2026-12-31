"""Small, transparent intent classification for the chatbot."""

def classify(message: str) -> str:
    text = " ".join(message.casefold().split())
    if not text:
        return "empty"
    if text in {"hi", "hello", "hey"}:
        return "greeting"
    if "help" in text:
        return "help"
    if "your name" in text:
        return "identity"
    if text in {"bye", "goodbye", "quit", "exit"}:
        return "exit"
    return "unknown"
