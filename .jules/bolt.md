## 2024-10-25 - process_folder os.path redundant calls
**Learning:** For python applications that traverse large directories with many files using `os.walk`, hoisting directory invariant computations like `os.path.relpath(root, ...)` out of the inner loop over files avoids significant redundant work and speed ups traversal latency dramatically.
**Action:** Always check the body of loops nested inside of `os.walk` to see if directory level metrics are being computed per-file.
