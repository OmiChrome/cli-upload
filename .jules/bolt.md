## 2023-10-27 - Hoisting Expensive Path Calculations
**Learning:** `os.path.relpath` is surprisingly slow in Python. Calling it on a per-file basis inside `os.walk` loops significantly degrades performance when uploading folders with many small files.
**Action:** Always hoist invariant path calculations (`os.path.relpath(root, target)`) to the outer directory-level loop. Construct per-file paths using simple string concatenation or `os.path.join` against the pre-calculated directory relative path.
