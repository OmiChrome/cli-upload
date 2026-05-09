## 2024-05-09 - CLI Security UX Improvement
**Learning:** Found that CLI prompts for API keys or sensitive credentials often use raw `input()`, exposing the secrets on screen while the user types. This is a common and critical security UX issue in CLI tools.
**Action:** Always check interactive prompts for sensitive data in CLI applications and use `getpass.getpass()` or equivalent secret-masking input methods.
