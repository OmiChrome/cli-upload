## 2026-05-18 - [Path Traversal in URL Download Fix]
**Vulnerability:** Path traversal in `uc.py`'s `_filename_from_url` function due to incorrect ordering of `os.path.basename` and `unquote`.
**Learning:** `os.path.basename` doesn't recognize URL-encoded path separators (e.g. `%2F`). When `unquote` is called after `os.path.basename`, an attacker can bypass path stripping using URL-encoded dot-dot-slash characters.
**Prevention:** Always URL-decode (e.g., using `unquote`) a URL path string *before* applying path sanitation functions like `os.path.basename`.
