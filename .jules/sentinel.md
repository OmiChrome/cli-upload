## 2026-05-16 - Path Traversal Vulnerability in `_filename_from_url`
**Vulnerability:** A path traversal vulnerability was present in `uc.py` inside the `_filename_from_url` function, allowing attackers to write files outside of the expected directory by supplying URLs with encoded slashes (e.g. `%2f`).
**Learning:** `os.path.basename` processes unencoded slashes. When parsing names from a URL, if you call `os.path.basename` on the path before unquoting, URL-encoded path separators bypass the check. Later `unquote` will turn them back into directory traversal characters (`../`).
**Prevention:** Always unquote the URL path first, and then apply `os.path.basename` to extract a safe filename.
