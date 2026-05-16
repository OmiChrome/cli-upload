## 2024-05-20 - Faster Directory Scanning
**Learning:** In scripts that walk deeply nested directory structures (`os.walk`), doing string replacement or invoking path library methods inside the innermost file loop scales O(N_files).
**Action:** Always hoist path calculations (`os.path.relpath`, string `replace()`) into the outer `os.walk` directory loop to make it O(N_directories). Use simple string concatenation inside the file loop.
