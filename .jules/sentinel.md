## 2026-03-27 - [Exposed Sensitive Input]
**Vulnerability:** The API key in `uc.py` was being prompted using `input()`, which displays the API key in plain text as the user types it, exposing it to shoulder surfing or screen recordings.
**Learning:** Sensitive user input (like passwords, API keys, and hashes) should always be masked. Using `getpass.getpass()` instead of `input()` is a critical security practice for CLIs that handle secrets.
**Prevention:** Use the `getpass` module in Python (or equivalent secure input libraries in other languages) when prompting for sensitive credentials.
