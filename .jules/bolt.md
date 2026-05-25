## 2024-05-25 - Optimization in os.walk loops
**Learning:** In Python's `os.walk`, computing relative folder paths and prefix strings per-file in the inner loop can be extremely costly for directories with thousands of files. `rel_dir` and `remote_folder` only depend on the directory level, so calculating them in the outer loop instead of inside `for fname in files:` yields dramatic speedups.
**Action:** When working with `os.walk`, always pre-compute directory-level string paths and prefixes in the outer loop and only use simple concatenation in the inner loop.
