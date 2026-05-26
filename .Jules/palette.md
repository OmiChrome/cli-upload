## 2024-05-18 - Password Prompt Masking
**Learning:** Using standard `input()` for API keys in CLI tools creates a bad UX because it exposes sensitive hashes on the screen, susceptible to shoulder-surfing. The existing project already used the `rich` library.
**Action:** When working on CLI apps, always check if sensitive text input is masked. Use `rich.prompt.Prompt.ask(..., password=True)` for secure, masked input instead of `input()` when `rich` is available.
