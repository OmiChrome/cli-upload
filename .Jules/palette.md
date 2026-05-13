## 2024-05-18 - Graceful CLI Interruption and Non-Interactive Prompts
**Learning:** In CLI applications, unhandled exceptions like `EOFError` (when `input()` is called without a TTY) and `KeyboardInterrupt` (when the user presses Ctrl+C) result in ugly tracebacks that degrade user experience.
**Action:** Always wrap `input()` calls in a `try/except EOFError` block to provide actionable advice (e.g. suggesting CLI flags), and wrap main execution blocks in `try/except KeyboardInterrupt` for a clean exit.
