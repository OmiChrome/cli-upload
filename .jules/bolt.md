## 2024-05-24 - Hoist loop variables in os.walk
**Learning:** Recalculating directory-level variables, like relative paths, inside the `for files in files` inner loop during `os.walk` causes extreme CPU overhead for large directories with many files. Python calculates these strings redundantly.
**Action:** Always compute folder-level string transformations and path joins once per `os.walk` directory loop iteration instead of per file to achieve O(1) folder setup.
