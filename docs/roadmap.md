# Roadmap

## Completed

- [x] Add a friendly command-line conversation loop.
- [x] Cover common responses with unit tests.
- [x] Separate a small intent classifier.
- [x] Route classified intents through an explicit response table.
- [x] Cover greetings, identity, help, wellbeing, exit, empty, and unknown input.
- [x] Keep the baseline dependency-free and offline.

## Next milestones

- [ ] Add configurable assistant settings, including a display name.
- [ ] Define typed request and response objects.
- [ ] Add bounded in-memory conversation context with tests.
- [ ] Add optional model-provider integration behind a small interface.
- [ ] Keep offline mode working if a provider is unavailable.
- [ ] Add CI checks for every push and pull request.
- [ ] Add security and prompt-injection tests before exposing tools.

Do not add memory, network access, or tools until their data handling, permissions, and failure behavior are documented and tested.
