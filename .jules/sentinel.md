## 2024-05-18 - Use getpass for API Key Input
**Vulnerability:** API key was being read using standard `input()` in `uc.py`, causing the secret to be displayed in plain text in the terminal.
**Learning:** `input()` echoes user typing, posing a "shoulder surfing" risk and potentially logging secrets to terminal buffers/histories.
**Prevention:** Use `getpass.getpass()` for any sensitive user input like passwords or API keys to mask the terminal input.
