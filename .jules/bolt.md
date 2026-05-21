## 2024-05-18 - Optimize os.walk folder iteration
**Learning:** In heavily nested folder structures with a large number of files, repeatedly calling `os.path.relpath(local_path, folder_path)` on every file's path is a CPU bottleneck. `os.path.relpath` is surprisingly slow when called N times per folder.
**Action:** Always compute `rel_dir = os.path.relpath(root, folder_path)` once per folder block in `os.walk`, and use string formatting (e.g. `f"{rel_dir}/{filename}"`) for all files within that directory.
