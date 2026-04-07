## 2024-05-18 - Pre-caching to eliminate lock contention during concurrent file uploads

**Learning:** When performing network requests within a lock (like `folder_lock` in `ensure_folder_exists` of `uc.py`), starting a high-concurrency thread pool that invokes this path causes massive thread contention and starvation, tanking overall throughput.

**Action:** Extract unique arguments from the task list and pre-cache them sequentially on the main thread *before* starting the `ThreadPoolExecutor`. This allows worker threads to hit the lock-free fast path in the cache, significantly increasing upload throughput.
