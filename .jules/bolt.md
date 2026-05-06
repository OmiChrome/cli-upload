## 2025-02-12 - File traversal optimization
**Learning:** Redundant os.path.relpath calls inside os.walk inner loops can significantly bottleneck scanning performance for folders containing large numbers of files.
**Action:** When iterating over files from os.walk, calculate relative directory paths on the outer dir loop once, and compute the relative file paths within the inner loop using basic string concatenation instead of invoking the heavier path manipulation APIs for every file.
