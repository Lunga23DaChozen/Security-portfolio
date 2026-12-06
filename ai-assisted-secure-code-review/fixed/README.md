# Fixed copies of the bootcamp tools

These are hardened counterparts of the scripts in `original/`. The original classroom behaviour is preserved where it was safe; unsafe patterns are replaced and described in each folder's README.

| Tool | Main change |
|---|---|
| [bcrypt-password-hash](bcrypt-password-hash/) | Explicit bcrypt cost, 72-byte check, no hardcoded demo password |
| [caesar-cipher](caesar-cipher/) | Warning that this is not encryption, plus a length limit |
| [file-metadata-forensics](file-metadata-forensics/) | Paths must resolve inside `--base` |
| [code-injection-demo](code-injection-demo/) | `exec()` replaced with an allow-listed command parser |

See the repository README and `triage.md` for the findings these changes address.
