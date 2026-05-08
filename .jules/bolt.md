## 2024-05-24 - File Enumeration Optimization (os.walk)
**Learning:** `os.path.relpath` and string construction applied inside the inner `for filename in files:` loop within `os.walk` acts as a bottleneck when dealing with folders that contain thousands of files.
**Action:** Always hoist variables that only depend on the directory path `root` outside the inner file iteration loop. Using `.replace("\\", "/")` string operations combined with string templating is much faster than running `os.path.relpath` for each individual file inside a large directory.
