## 2024-04-20 - [CRITICAL] Predictable Temporary File Vulnerability

**Vulnerability:** Predictable temporary files for saving application state were created in a shared directory (`/tmp`) across `gofile.py`, `uc.py`, and `viking.py`. The files were written by constructing a predictable file path (`state_path.with_suffix(state_path.suffix + ".tmp")`) and using a simple write and replace method.

**Learning:** When temporary files are written to a shared directory like `/tmp` using predictable names, an attacker on the same machine can pre-create those files as symbolic links pointing to sensitive system files. When the application writes data, it inadvertently follows the symlink and overwrites the sensitive target file (a classic symlink attack leading to arbitrary file write/corruption).

**Prevention:** Always use `tempfile.mkstemp` (or `NamedTemporaryFile(delete=False)`) to generate a unique, cryptographically random temporary file. Ensure it is created with secure permissions, opened safely using `os.fdopen(fd)`, and then use `os.replace` to atomically move it into the final path. When possible, limit the temporary directory scope to the target path's directory (`dir=state_path.parent`) instead of a system-wide `/tmp`.
