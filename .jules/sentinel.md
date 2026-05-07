## 2025-05-07 - [High] Prevent Plaintext API Key Exposure in CLI Prompt
**Vulnerability:** In `uc.py`, the CLI used `input()` to prompt for the `API_KEY`. This printed the 32-character sensitive token to the console, exposing it to potential shoulder-surfing and screen capture.
**Learning:** Even simple CLI scripts need secure input mechanisms for credentials. `input()` should never be used for passwords or tokens.
**Prevention:** Always use `getpass.getpass()` for secret/credential prompts in Python CLIs.
