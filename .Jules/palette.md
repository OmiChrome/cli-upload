## 2026-05-16 - [Masking Sensitive CLI Inputs]
**Learning:** Command-line interfaces prompting for sensitive API keys or credentials must use hidden/password inputs. Standard `input()` leaves sensitive data vulnerable to shoulder surfing or screen sharing.
**Action:** Use `Prompt.ask(..., password=True)` from `rich.prompt` or the standard `getpass` module when asking for secrets in the terminal.
