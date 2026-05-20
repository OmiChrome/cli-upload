## 2026-05-20 - [Mask API key input in uc.py]
**Vulnerability:** The `uc.py` script used the standard `input()` function to prompt for the API key, which echoes the user's secret to the terminal, leaving it vulnerable to shoulder-surfing and potential exposure in screen recordings.
**Learning:** Command line tools taking sensitive secrets such as tokens, passwords, and API keys should always mask input.
**Prevention:** Use `getpass.getpass()` instead of `input()` when prompting for secrets.
