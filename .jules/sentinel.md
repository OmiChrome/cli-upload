## 2025-02-28 - Insecure API Key File Creation (TOCTOU)
**Vulnerability:** The API key was saved to disk using `Path.write_text()`, which uses default system umask (often world-readable), followed by a `chmod(0o600)`. This created a brief TOCTOU window where the key could be read by other local users.
**Learning:** Python's high-level `pathlib` functions do not support atomic file creation with specific permissions.
**Prevention:** Use lower-level `os.open` with `os.O_CREAT | os.O_WRONLY | os.O_TRUNC` and a strict mode (`0o600`), and wrap it in `os.fdopen` to write data. Retain a fallback `chmod` for existing files.
