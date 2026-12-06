# File metadata forensics helper (fixed)

Reads basic metadata from a local file with `Path.stat()`: name, type, size, timestamps and absolute path. Only files inside an allowed directory (default: the current directory) are examined.

## Usage

```
python forensics.py sample.txt
python forensics.py sample.txt --base .
python forensics.py
```

The last form prompts for a path. A path that resolves outside `--base`, including through a symlink, is rejected.

## What changed from the original

- Paths are resolved and then checked against `--base`, which stops `../` and outbound symlink walks.
- Errors are narrowed to `FileNotFoundError`, `PermissionError`, `IsADirectoryError`, `ValueError` and `OSError` instead of a bare `Exception`.
- Timestamps are reported in UTC. On Linux, `st_ctime` is the metadata-change time, not the file creation time, so the field is labelled accordingly.
- A `sample.txt` file is included so you can run the helper without pointing it at anything else.

## Scenario

Useful when noting timestamps and file details during a lab investigation on files you own or are authorised to examine. It is not a licence to inspect other people's files.

From HyperionDev bootcamp Level 3, then reviewed and hardened in this repository.
