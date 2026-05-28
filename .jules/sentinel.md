## 2024-05-28 - Hardcoded secret API token bypassed pre-commit
**Vulnerability:** A hardcoded authentication token was present as the `DEFAULT_PUBLIC_UPLOAD_URL` in `viking.py`.
**Learning:** The project's existing pre-commit hooks (`pre_commit.py`) were built to specifically regex match only `USER_HASH` and mask it, entirely missing the sensitive upload token stored right next to it in the configuration block.
**Prevention:** Hardcoded secrets should never be used, even as defaults. Scripts should securely fail and require users to supply tokens at runtime. Security scripts like `pre_commit.py` need broader patterns instead of being hardcoded to specific expected variable names.
