## 2024-05-18 - [Path Traversal bypass via URL encoding and Windows paths on POSIX]
**Vulnerability:** Path Traversal via `_filename_from_url` and `_probe_url`.
**Learning:** `os.path.basename` does not strip URL-encoded slashes, and `unquote` after `os.path.basename` allows path traversal. Additionally, `os.path.basename` on POSIX systems does not recognize backslashes as path separators, allowing an attacker to bypass sanitization using `..\..\` payloads.
**Prevention:** Unquote paths *before* calling `os.path.basename`. Normalize backslashes to forward slashes before calling `os.path.basename` to ensure path separators are recognized cross-platform.
