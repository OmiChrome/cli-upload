## 2026-03-27 - [Loop Hoisting Path Operations]
**Learning:** `os.path.relpath` is a relatively expensive operation because it requires cross-platform disk path parsing. When processing large folders, having `os.path.relpath(root, folder_path)` inside the inner `for fname in files:` loop meant doing identical parsing $O(files)$ times per directory.
**Action:** Always hoist variables that depend strictly on the directory (`root`) up to the outer `os.walk()` level to only parse them $O(dirs)$ times.
