# Manual test cases

Run `python -m src.chatbot`, then try these cases.

| Input | Expected behaviour |
|---|---|
| `hello` | Friendly greeting |
| `  HELLO  ` | Greeting still recognized |
| `help` | Shows supported examples |
| `how are you?` | Status response |
| `what is quantum computing` | Honest fallback |
| `quit` | Prints goodbye and exits |
| Ctrl+C | Exits cleanly with goodbye |

The automated tests cover the core response function. These manual checks cover the interactive loop and terminal behaviour.
