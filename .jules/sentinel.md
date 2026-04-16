## 2024-04-16 - Path Traversal Vulnerability in os.path.basename
**Vulnerability:** Path traversal possible via URL encoding (`%2F`) or Windows-style backslashes (`\`) on Unix systems because `os.path.basename` doesn't treat `\` as a path separator on POSIX, and unquoting *after* calling basename defeats the safety check.
**Learning:** `os.path.basename` behaves differently depending on the operating system platform. Additionally, URL decoding must happen *before* sanitization logic, not after.
**Prevention:** Unquote paths first. Always normalize paths by replacing `\` with `/` before calling `os.path.basename` to ensure consistent and secure extraction across all platforms.
