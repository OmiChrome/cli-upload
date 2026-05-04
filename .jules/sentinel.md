## 2025-02-27 - [Path Traversal in URL Parsing]
**Vulnerability:** Found a path traversal vulnerability in `uc.py`'s `_filename_from_url` where `os.path.basename` was called before `unquote()`. This allowed an attacker to supply URL-encoded slashes (`%2F`) which bypassed the basename check and unquoted into directory traversal characters (`../../`), leading to an arbitrary file overwrite.
**Learning:** Functions evaluating filenames from URLs must decode the URL encoding *before* applying path-stripping logic like `os.path.basename`, because URL-encoded slashes will not be stripped.
**Prevention:** Always unquote user-supplied paths prior to taking their basename, and as an extra defense-in-depth measure, sanitize filenames by manually stripping remaining slash/backslash characters.
