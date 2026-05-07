
## 2024-05-18 - Hoisting directory path calculations in tree walks
**Learning:** In codebases with deep or extensive `os.walk` file traversals, recalculating string invariants or recomputing `os.path.relpath(root, target)` for every file (`fname`) inside the inner `for fname in files:` loop wastes significant CPU cycles. Since `root` and `target` only change per-directory, the result is identical for all files within a specific folder. Recomputing this O(N*M) times where N is directories and M is files per directory blocks the thread unnecessarily and harms upload throughput.

**Action:** Always inspect nested `for fname in files:` loops inside `os.walk()`. Extract string replacements and relative path computations based on `root` to the outer directory-level scope. Only perform file-specific string formatting (like `f"{rel_dir}/{fname}"`) in the inner loop.
