## 2024-05-24 - `os.path.relpath` in Inner Loops
**Learning:** Calling `os.path.relpath` on every single file inside `os.walk` inner loops creates a massive CPU bottleneck for large directory trees. `os.path.relpath` does a lot of path normalization which is slow.
**Action:** Always compute `os.path.relpath` on the directory `root` once per directory in the outer loop, and construct the file's relative path using simple string concatenation (`f"{rel_dir_fwd}/{fname}"`) in the inner loop.
