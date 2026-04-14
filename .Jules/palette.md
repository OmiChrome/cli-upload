## 2025-04-14 - Mask API key input
**Learning:** Security fields like API key inputs in CLI apps should be masked for better UX and security.
**Action:** Used `rich.prompt.Prompt.ask` with `password=True` to replace standard `input()` for API key entry, hiding the characters as the user types.
