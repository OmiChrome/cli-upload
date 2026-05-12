## 2025-02-27 - [Path Traversal in URL Download]
**Vulnerability:** The `_filename_from_url` function in `uc.py` performed `unquote` *after* `os.path.basename`. An attacker could supply URL-encoded path traversal payloads (e.g., `%2F..%2F..%2Ftmp%2Fhacked.txt`) to bypass the basename check and write files outside the designated download directory.
**Learning:** Always decode/unquote user inputs *before* applying path sanitization or validation routines like `os.path.basename`.
**Prevention:** Apply `unquote` first, and explicitly normalize backslashes (`replace("\\", "/")`) to prevent Windows-specific bypasses on cross-platform systems before extracting the basename.
