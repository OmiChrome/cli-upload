## 2024-04-08 - Extracted constant dictionary from function
**Learning:** Re-allocating static dictionaries inside functions invoked frequently can cause minor performance penalties in Python.
**Action:** Move static dictionaries to global constants to prevent re-allocation on every function call.
