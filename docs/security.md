# Security Notes

## Current security scope

This project is a local, dependency-free, rule-based command-line prototype.

- It does not call a remote model or API.
- It does not store messages or user data.
- It does not read or write user files.
- It does not invoke shell commands or external tools.
- It has no credentials or secrets requirement.

These statements describe the current implementation only.

## Safe development rules

- Do not commit credentials, tokens, private data, or real conversation logs.
- Keep dependencies minimal and review them before adding them.
- Validate message size and input assumptions as the application grows.
- Keep tests for empty, unexpected, and malformed input.
- Review code changes before merging them.

## Before adding model access or tools

1. Store credentials outside source control.
2. Put provider calls behind a small interface with timeouts and bounded retries.
3. Treat model output and retrieved content as untrusted data.
4. Never execute generated code or shell commands directly.
5. Start tool integrations as read-only and use explicit allowlists.
6. Require user approval before file writes or external side effects.
7. Add prompt-injection, authorization, and data-leakage tests.
8. Record minimal, redacted audit information.

This project is educational and does not claim to be a production-ready AI assistant or a security-certified system.
