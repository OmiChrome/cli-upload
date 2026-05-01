## 2024-06-25 - Masking API Key Prompts
**Learning:** For CLI tools that require secret API keys, prompting users in plain text using `input()` causes security issues due to shoulder surfing and leaves secrets in clear text terminal history.
**Action:** Use rich's `Prompt.ask(..., password=True)` for secret prompts to mask user input visually while providing color and style options.
