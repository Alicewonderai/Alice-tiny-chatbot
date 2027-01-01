"""Bounded, in-memory conversation history for the chatbot.

This module does not write messages to disk or send them to a model.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ConversationTurn:
    """One completed user/assistant exchange."""

    user_message: str
    assistant_message: str


class ConversationContext:
    """Keep only the most recent completed turns in process memory."""

    def __init__(self, max_turns: int = 10) -> None:
        if isinstance(max_turns, bool) or not isinstance(max_turns, int) or max_turns < 1:
            raise ValueError("max_turns must be a positive integer")

        self._max_turns = max_turns
        self._turns: deque[ConversationTurn] = deque(maxlen=max_turns)

    @property
    def max_turns(self) -> int:
        """Maximum number of completed exchanges retained."""
        return self._max_turns

    @property
    def history(self) -> tuple[ConversationTurn, ...]:
        """Return an immutable snapshot of the current conversation history."""
        return tuple(self._turns)

    def add_turn(self, user_message: str, assistant_message: str) -> None:
        """Append a non-empty exchange, dropping the oldest when at capacity."""
        if not isinstance(user_message, str) or not user_message.strip():
            raise ValueError("user_message must be a non-empty string")
        if not isinstance(assistant_message, str) or not assistant_message.strip():
            raise ValueError("assistant_message must be a non-empty string")

        self._turns.append(
            ConversationTurn(
                user_message=user_message.strip(),
                assistant_message=assistant_message.strip(),
            )
        )

    def clear(self) -> None:
        """Forget all in-memory conversation turns."""
        self._turns.clear()
