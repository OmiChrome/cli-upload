## 2024-04-23 - Python os.path.relpath bottleneck in loops
**Learning:** `os.path.relpath` is surprisingly slow when called in a tight loop per file, especially over large folder structures (e.g. node_modules).
**Action:** Lift `os.path.relpath(root, parent)` outside of the `for file in files` loop during `os.walk`, and use string concatenation (`f"{rel_dir}/{fname}"`) to compute per-file relative paths. This provides a massive speedup (from 1.5s to 0.2s for 100k files).
