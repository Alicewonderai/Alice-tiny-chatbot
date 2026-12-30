# Response design

This first version is intentionally rule-based: it demonstrates input normalization, ordered conditions, and a safe fallback without requiring an API key or external service.

## Current intents

| Intent | Example | Behaviour |
|---|---|---|
| Greeting | `hello` | Friendly greeting |
| Identity | `your name` | Explains the bot |
| Help | `help` | Lists example prompts |
| Status | `how are you` | Returns a simple status |
| Exit | `quit` | Ends the interactive loop |
| Unknown | anything else | Gives a helpful fallback |

## Design notes

- Normalize whitespace and case before matching.
- Keep response logic in `reply` so it can be tested without interactive input.
- Do not pretend to understand unsupported messages.
- Keep the command-line loop separate from the response function.

## Next experiments

Add a small intent table, then compare it with the current conditional approach. Keep tests for every new intent.
