# Architecture

The chatbot is intentionally small, deterministic, and dependency-free.

## Current flow

1. The command-line loop in src/chatbot.py receives a message.
2. src/intents.py normalizes the message and classifies it into a stable intent.
3. src/responses.py maps that intent to a response.
4. tests/ verifies classification and response behavior without a live model or network connection.

The intent classifier and response table are separate so either can be extended and tested without changing the command-line interface.

## Current boundaries

- No online model or external API is called.
- No conversation history is retained.
- No files are read or written by the chatbot.
- No shell commands or tools are available to the chatbot.
- Unknown input receives a fixed fallback response.

## Future direction

Keep the offline behavior as a reliable baseline. Before adding a model provider, memory, or tools, define interfaces, configuration, tests, and security checks.

See the [AliceAI system architecture](https://github.com/Alicewonderai/Alicewonderai/blob/main/docs/architecture.md) and [security principles](https://github.com/Alicewonderai/Alicewonderai/blob/main/docs/security-principles.md) for the ecosystem-wide design.
