# Code injection demo — fixed allow-list runner

The original `hack1.py`–`hack3.py` scripts read a local text file and run its contents with Python's `exec()`. That is a classroom demonstration of code injection (CWE-94), and the vulnerable copy is kept under `original/code-injection-demo/`.

This folder is the remediated version. The text files still contain `hack()`, but the programs no longer execute that text as Python. They parse a single command name and call a function from an allow-list in `safe_command.py`. Anything else, including extra statements, is rejected.

## Usage

```
python hack1.py
python hack2.py
python hack3.py
python hack1.py hack1.txt
```

To see a rejection, put a second statement in a copy of the text file (for example `hack(); print(1)`) and point the script at it. The command is refused.

## What changed from the original

- `exec()` is gone. There is no evaluation of file contents as code.
- Only the command name `hack` (with or without `()`) is accepted.
- The command file must sit inside `--base` (default: the current directory).
- Empty files, multiple lines, and unknown names fail closed.

## Scenario

A classroom demo of what goes wrong when a program executes untrusted input, paired with a safe alternative. It is not a password cracker and not a network tool. Do not point either version at files you do not trust. Do not copy the original `exec()` pattern into other projects.

From HyperionDev bootcamp Level 2, then reviewed and hardened in this repository.
