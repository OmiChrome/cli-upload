## 2024-05-24 - CLI Progress Bar UI Throttling
**Learning:** In CLI apps handling file chunk transfers (like `uc.py` in this repo), triggering synchronous terminal UI updates (like Rich `progress.update`) on *every* small chunk (e.g. 8KB) becomes a massive bottleneck due to the overhead of internal library locks and console rendering.
**Action:** Always throttle UI progress updates based on byte thresholds (e.g., 512KB) or time elapsed, and ensure any leftover accumulated uncommitted progress is flushed when the task finishes.
