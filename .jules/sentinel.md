## 2024-05-13 - Masking API Key Input in CLI Tools
**Vulnerability:** API keys were being collected using the standard `input()` function, which echoes the characters back to the terminal. This creates a shoulder-surfing risk and a risk of the API key being inadvertently captured in screen recordings or screenshots of terminal sessions.
**Learning:** In CLI applications, sensitive user prompts such as API keys, passwords, and security hashes should never be echoed to standard output.
**Prevention:** Always use the built-in `getpass.getpass()` function instead of `input()` when prompting users for sensitive values in terminal environments.
