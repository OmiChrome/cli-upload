## 2024-05-23 - Protect CLI Inputs and Show Status
**Learning:** For CLI tools, exposing sensitive values (like API keys) during input can cause accidental leaks, especially in streamed environments or recordings. Additionally, blocking network calls with no feedback look like hangs, frustrating users.
**Action:** Always use password-style inputs (e.g., `rich.prompt.Prompt.ask(..., password=True)`) for sensitive CLI inputs and wrap blocking network calls in visual indicators like spinners to improve responsiveness.
