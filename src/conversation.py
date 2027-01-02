"""Small immutable conversation records for the demo chatbot."""
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Turn:
    role: str
    text: str

    def __post_init__(self) -> None:
        if self.role not in {"user", "assistant"}:
            raise ValueError("role must be 'user' or 'assistant'")
        if not self.text.strip():
            raise ValueError("turn text cannot be blank")


def transcript(turns: list[Turn]) -> str:
    return "\n".join(f"{turn.role}: {turn.text}" for turn in turns)
