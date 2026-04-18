## 2024-05-15 - Redundant path computation in os.walk()
**Learning:** Computing `os.path.relpath(local_path, folder_path)` inside the inner `for fname in files:` loop of `os.walk()` is surprisingly slow for folders with many files. String manipulations based on `rel_dir` and file names are much faster than hitting the filesystem's path normalizations repeatedly for each file.
**Action:** Lift `os.path.relpath(root, folder_path)` computation to the outer loop of `os.walk()`, and use string formatting to derive file paths from it.
