## 2025-05-08 - Use getpass to prompt for secrets
**Vulnerability:** API keys and sensitive tokens were prompted using standard `input()`, which displays the typed string in the terminal.
**Learning:** Python scripts interacting with the user terminal shouldn't echo back sensitive variables like API keys to prevent shoulder surfing or scrollback exposures.
**Prevention:** Always import the `getpass` module and use `getpass.getpass()` instead of `input()` when requesting secrets from standard input.
