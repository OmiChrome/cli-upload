## 2024-04-12 - Bytearray to Bytes Conversion
**Learning:** Found a memory and performance bottleneck in `uc.py`'s `_download_chunk_parallel`. It was downloading a large chunk (up to 50MB) into a `bytearray`, and then returning `bytes(chunk_data)`. This caused an expensive memory allocation and copy. In Python, `bytearray` is a valid bytes-like object and can be directly used in `requests.post` and other IO operations without copying.
**Action:** Avoid calling `bytes()` on large `bytearray`s if the consumer only needs a bytes-like object for IO.
