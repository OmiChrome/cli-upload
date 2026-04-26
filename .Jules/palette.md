## 2024-05-18 - Mask API Key Input
**Learning:** Using `rich.prompt.Prompt` with `password=True` masks the API key input, addressing a privacy concern. Adding `console.status` wrapping the async key validation provides visual feedback (loading spinner) to let users know the process is active.
**Action:** Always mask secrets on input using appropriate UI widgets and provide visual feedback for blocking network calls to avoid giving the impression that the CLI is hanging.
