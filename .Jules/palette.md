## 2025-05-24 - Hidden API Key & Loader spinner
**Learning:** Command line tools without visual feedback when making API calls or taking secrets lead to a confusing UX and security concern.
**Action:** Replaced plain text input with `getpass.getpass` for secrets and added `console.status` from the rich library during key validation.
