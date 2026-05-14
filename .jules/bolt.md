## 2024-05-24 - [Resume State Saving Optimization]
**Learning:** Writing the resume state to disk iteratively after *every single file upload* in a loop with many small files introduces severe disk I/O bottlenecks and O(N) operations. However, deferring the save completely until the end destroys crash resilience and defeats the purpose of the resume functionality.
**Action:** When implementing checkpointing or state persistence, use batched or periodic saving (e.g. `if ok_count % 50 == 0: save()`) along with a final save at the end to balance performance with safety.
