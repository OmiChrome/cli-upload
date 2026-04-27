## 2025-02-23 - Avoid os.path.relpath inside file iteration loops
**Learning:** Calling `os.path.relpath` repeatedly per file inside `os.walk` loops is a huge performance bottleneck for large directories. The relative path of the root directory is identical for all files inside it.
**Action:** Hoist the `os.path.relpath(root, folder_path)` computation outside the file iteration loop and use simple string concatenation (`f"{rel_dir}/{fname}"`) per file to drastically reduce CPU overhead during directory traversal.
