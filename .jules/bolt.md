## 2025-02-09 - Faster Directory Traversal using os.scandir
**Learning:** `os.walk` coupled with `os.stat` causes severe performance bottlenecks for heavily-nested directories or folders with many files due to unnecessary and repeated filesystem calls.
**Action:** Always prefer using `os.scandir`, which caches metadata like file stats directly in its DirEntry objects. This avoids duplicate system calls and speeds up recursive traversals natively.
