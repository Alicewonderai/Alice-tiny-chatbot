# Alice Tiny Chatbot 🌷

[![Python CI](https://github.com/Alicewonderai/Alice-tiny-chatbot/actions/workflows/ci.yml/badge.svg)](https://github.com/Alicewonderai/Alice-tiny-chatbot/actions/workflows/ci.yml)


A small, dependency-free Python conversation prototype by AliceAI. This project is the first application component in Alice's wider AI developer roadmap.

**Current behavior:** deterministic, rule-based intent classification and response selection. It does not use a language model, connect to an API, retain conversation history in the chat loop, or execute tools. A separate bounded in-memory context module is implemented and tested, but is not wired into the CLI yet.

## Run locally

Python 3.10 or newer is recommended. No third-party packages are required.

~~~bash
python -m src.chatbot
~~~

## Run the tests

~~~bash
python -m unittest discover -s tests -v
~~~

## How it works

- src/chatbot.py — command-line interface and reply function.
- src/intents.py — message normalization and intent classification.
- src/responses.py — explicit response table and safe fallback.
- src/context.py — bounded, in-memory conversation context; currently an isolated module.
- tests/ — chatbot, intent, and context behavior tests.

See [the architecture](docs/architecture.md), [the roadmap](docs/roadmap.md), [the security notes](docs/security.md), and the [AliceAI developer blueprint](https://github.com/Alicewonderai/Alicewonderai/tree/main/docs).

## Project principles

- Keep the offline baseline simple and testable.
- Add capabilities only when there is a clear use case.
- Never commit API keys, tokens, or passwords.
- Treat model integration, memory, and tools as future work that must have explicit security controls.
