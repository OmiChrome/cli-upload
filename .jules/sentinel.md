## 2025-05-27 - [Sentinel] Secure temporary files and restrict API key file permissions

**Vulnerability:**
1. The codebase created sensitive API key files (`~/.gofile_key` and `~/.viking_key`) using standard `open()`, making them susceptible to system default umasks (world-readable secrets, CWE-276).
2. Temporary download caches and resume states were being stored in the global `/tmp` directory using `tempfile.gettempdir()`, with predictable filenames derived from MD5/SHA1 hashes. This exposed the scripts to Arbitrary File Overwrite or Symlink Hijack attacks from local users (CWE-377).

**Learning:**
The use of `tempfile.gettempdir()` for sensitive caches combined with predictable filenames in a globally-shared directory is a systemic vulnerability across multiple scripts in this CLI toolset. Additionally, secret tokens should always be explicitly permissioned rather than trusting the host umask.

**Prevention:**
- Instead of `/tmp`, use a user-specific cache directory like `os.path.expanduser("~/.cache/app_name")` for storing predictable temporary files.
- When saving secret configuration files (e.g., API keys, tokens), use `os.open` with `os.O_CREAT | os.O_WRONLY | os.O_TRUNC` and explicit permissions `0o600` to guarantee read/write restriction to the owner only.
