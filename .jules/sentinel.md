## 2024-05-03 - Path Traversal Vulnerability in URL Downloads

**Vulnerability:** Path traversal in `_filename_from_url` and `Content-Disposition` parsing when downloading URLs. Malicious URLs or headers with url-encoded or backslash path separators (`%2f%2e%2e%2f` or `\..\..`) bypassed `os.path.basename` extraction, leading to arbitrary file write.

**Learning:** When downloading files, `os.path.basename` only strips components according to the OS it's running on, and URL-encoded paths look like a single safe component to it. Unquoting *after* extracting the base name allows directory separators to be reintroduced.

**Prevention:** Always unquote the input first, explicitly replace backslashes with forward slashes (since Windows paths can be used maliciously), and *then* run `os.path.basename` to extract a safe filename.
