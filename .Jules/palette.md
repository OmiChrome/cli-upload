## 2024-05-18 - Secure API Key Input & Loading Spinner
**Learning:** When asking for sensitive data like API keys in CLI apps, standard `input()` echoes it back to the screen. Wrapping blocking network calls without feedback leaves users confused.
**Action:** Replaced `input()` with `rich.prompt.Prompt.ask(..., password=True)` to mask the API key and wrapped the validation API call with `console.status(...)` to show a loading spinner.
