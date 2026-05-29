## 2024-05-24 - CLI API Key UX Polish
**Learning:** For terminal applications, users expect password-like secrets to be masked, and async blocking requests like key validation benefit immensely from loading spinners rather than a hanging interface.
**Action:** Always use `console.input(..., password=True)` for secrets and `console.status(...)` for blocking HTTP requests when `rich.console` is available.
