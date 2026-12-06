# Code injection demo (`exec`)

`hack1.py`–`hack3.py` read a local text file and run its contents with Python's `exec()`. The matching `.txt` files contain `hack()`, which calls a function defined in the script.

## Usage

```
python hack1.py
```

(Same pattern for `hack2.py` and `hack3.py`.)

## Scenario

A classroom demo of what goes wrong when a program executes untrusted input. It is not a password cracker and not a network tool. Do not point it at files you do not trust.

From HyperionDev bootcamp Level 2.
