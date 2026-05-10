## $(date +%Y-%m-%d) - [Path Traversal in URL parsing]
**Vulnerability:** Path traversal payload inside URL encoding bypassing path sanitization.
**Learning:** `os.path.basename` was being called on URL-encoded strings, which didn't contain literal `/` or `\` characters. The subsequent `unquote` call expanded them back into directory traversal payloads. Similarly, `Content-Disposition` header filenames containing Windows path separators (`\`) could bypass standard `os.path.basename` sanitization when running on Unix.
**Prevention:** Always decode URL payloads first (`urllib.parse.unquote`), then normalize all path separators to Unix style (`replace("\\", "/")`) before passing strings to path sanitization functions like `os.path.basename`.
