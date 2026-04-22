## 2024-05-18 - Path calculations inner-loop extraction
**Learning:** Found redundant computations in nested `for root, dirs, files in os.walk(...)` loops where directory relative paths were recalculated per file instead of per directory. Recomputing `os.path.relpath(root, ...)` can be significantly expensive over a very large number of files.
**Action:** Extract directory-level logic outside the inner `for file in files` loop to compute the `rel_dir` or `remote_folder` only once per directory.
