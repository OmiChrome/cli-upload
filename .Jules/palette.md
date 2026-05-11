## 2024-05-11 - Graceful Exit
**Learning:** `sys.exit()` and `os._exit()` are different and exceptions raised inside nested functions might not be caught by the outer loop correctly, or a KeyboardInterrupt is swallowed or missed. In an interactive CLI tool it is highly frustrating if you hit Ctrl+C and the prompt hangs or continues typing/spitting errors.
**Action:** When working on CLI scripts, ensure that KeyboardInterrupt is handled properly, not just in `__main__` but wherever user input is taken or long loops occur, preventing dirty exits or broken terminal states.
