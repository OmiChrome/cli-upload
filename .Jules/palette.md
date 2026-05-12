## 2025-05-18 - First Interaction
**Learning:** Found some CLI tools with syntax errors preventing them from running. The codebase is Python CLI tools.
**Action:** Need to fix syntax errors first. The prompt asked for micro-UX improvement. In CLI tools, UX can mean progress bars, error messages, help text, or UI formatting.
## 2025-05-18 - Mask API Key Input
**Learning:** Found that `uc.py` asks for an API key on first run using plain `input()`. This makes the key visible on the terminal screen.
**Action:** Replaced `input()` with `rich.prompt.Prompt.ask(..., password=True)` so the key is hidden when typed. Also added an entry here to journal the learning.
