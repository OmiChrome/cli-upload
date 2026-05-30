## 2024-05-30 - Inefficient Path Calculation inside `os.walk` loops
**Learning:** In `uc.py`, `os.path.relpath` and string formatting logic for `remote_folder` was being executed per-file rather than per-directory inside `os.walk` loops. Python's path operations (`os.path.relpath`, etc) are surprisingly slow when run in an inner loop for large directories (e.g. 100k files).
**Action:** Always hoist directory-level path manipulations (like calculating the remote folder path and relative directory paths) outside the file iteration loop in `os.walk` to drastically save CPU cycles.
