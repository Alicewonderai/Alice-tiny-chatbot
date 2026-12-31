# Architecture

The chatbot is split into small pieces:

- src/chatbot.py owns the interactive command-line loop and response text.
- src/intents.py classifies normalized user messages into intent labels.
- tests/ checks behaviour without requiring a live terminal session.

The intent classifier is deterministic and transparent. It does not call an online model, store conversation history, or send messages over a network.

Keep input handling, intent detection, and response generation separate as the project grows. This makes each part easier to test and replace.
