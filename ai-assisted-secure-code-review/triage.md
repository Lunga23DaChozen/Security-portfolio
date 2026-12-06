# Triage of scanner and AI findings

Manual review of every finding produced on 6 December 2026, Africa/Johannesburg, against `original/`. Decisions: **true positive**, **false positive**, or **accepted risk**. Unique issues are numbered F-01 onwards. Scanner hit IDs (T-…) and AI suggestion IDs (AI-…) map back to those issues or are closed on their own.

The AI suggestions are quoted from [`ai-review-prompt-and-output.md`](ai-review-prompt-and-output.md) and were not treated as confirmed until this step.

## Summary counts

| Source | Findings issued | True positives | Accepted risks | False positives | Unique issues (after dedup) |
|---|---:|---:|---:|---:|---:|
| Bandit | 4 | 3 | 1 | 0 | 2 (F-01, F-05) |
| Semgrep | 3 | 3 | 0 | 0 | 1 (F-01, already counted) |
| pip-audit | 0 | 0 | 0 | 0 | 0 |
| All tools combined | 7 | 6 | 1 | **0 (0%)** | 2 |
| AI review | 10 | 4 | 3 | **3 (30%)** | 7 (+ 3 false positives) |

The scanners missed three unique issues that the AI suggested and a human confirmed: F-02, F-03 and F-04. Those are **false negatives for the tools**, not failures of triage.

Precision, as used here:

- **Tool false-positive rate** = false positives / tool findings = 0 / 7 = **0%**.
- **AI false-positive rate** = false positives / AI suggestions = 3 / 10 = **30%**.
- **AI precision** (true positives only) = 4 / 10 = **40%**. Counting accepted risks as “not wrong” gives 7 / 10 = **70%** of suggestions that described something real; the rest should not have been raised as vulnerabilities.

## Unique issues

### F-01 — `exec()` of file contents (code injection)

| | |
|---|---|
| Verdict | **True positive.** Intentional in the original classroom demo; fixed in `fixed/`. |
| Sources | Bandit B102 on `hack1.py:35`, `hack2.py:31`, `hack3.py:30`; Semgrep `python.lang.security.audit.exec-detected.exec-detected` at the same lines; AI-01. |
| CWE | **CWE-94** Improper Control of Generation of Code (Code Injection). Related: CWE-95 (Eval Injection). |
| OWASP Top 10:2021 | **A03 Injection.** Also an insecure-design choice (A04) if the pattern were reused. |
| Severity | **High** if this pattern is copied into anything that reads untrusted input. The original scripts are a teaching demo, not a network service. |
| Evidence | Each script opens a sibling `.txt` file and passes the whole contents to `exec()`. The packaged files only contain `hack()`, but any other Python in that file would run with the process's privileges, including a second statement an editor or a swapped file could add. |
| CWE correction | Bandit reports CWE-78 (OS command injection). That would apply to `os.system` / unsanitised shell commands. `exec()` is code injection, CWE-94. The finding itself is still a true positive. |
| Fix | `fixed/code-injection-demo/safe_command.py` parses a single command name and calls a function from an allow-list. `exec()` and `eval()` are not used. Extra statements, unknown names and files outside `--base` are rejected. The original scripts stay in `original/` so the teaching case can still be read. |

### F-02 — Unconstrained file path in the metadata helper

| | |
|---|---|
| Verdict | **True positive.** The scanners did not report this. |
| Sources | AI-02 only. |
| CWE | **CWE-73** External Control of File Name or Path. Related: CWE-22 (Path Traversal) when `../` or a symlink is used. |
| OWASP Top 10:2021 | **A01 Broken Access Control.** |
| Severity | **Medium** as a secure-coding issue. The script is a local CLI and already needs the same operating-system rights as the user, but it will follow any path it is given, including paths a user might paste without reading them, and it would be unsafe if wrapped in a service later. |
| Evidence | `original/file-metadata-forensics/forensics.py` takes a raw path from `input()`, calls `os.stat()` and `os.path.abspath()` on it, and has no allowed-directory check. `os.stat` follows symlinks. |
| Fix | `fixed/file-metadata-forensics/forensics.py` resolves the path and requires the final target to sit inside `--base` (default: the current directory). Outbound `../` walks and outbound symlinks are rejected. |

### F-03 — bcrypt work factor not set explicitly

| | |
|---|---|
| Verdict | **True positive.** The scanners did not report this. |
| Sources | AI-03 only. |
| CWE | **CWE-916** Use of Password Hash With Insufficient Computational Effort (defence in depth: do not depend on an implicit default). |
| OWASP Top 10:2021 | **A02 Cryptographic Failures** / **A07 Identification and Authentication Failures.** |
| Severity | **Low.** `bcrypt.gensalt()` currently defaults to a work factor of 12, which is acceptable today. The risk is that a future default change, or a copy of the call with a weaker override, goes unnoticed. |
| Evidence | `original/bcrypt-password-hash/password_hash.py`, `salt = bcrypt.gensalt()` with no `rounds` argument. |
| Fix | `bcrypt.gensalt(rounds=12)` and a floor of 10 in `fixed/bcrypt-password-hash/password_hash.py`. |

### F-04 — bcrypt 72-byte password truncation not checked

| | |
|---|---|
| Verdict | **True positive.** The scanners did not report this. |
| Sources | AI-04 only. |
| CWE | **CWE-20** Improper Input Validation. |
| OWASP Top 10:2021 | **A07 Identification and Authentication Failures.** |
| Severity | **Low** in this demo (the sample password is short). In a real registrar it matters: bcrypt silently uses only the first 72 bytes, so two long passwords that share a prefix can hash the same. |
| Evidence | `hash_password()` and `check_password()` encode the string and pass it straight to bcrypt. |
| Fix | Reject a password whose UTF-8 length is greater than 72 bytes. Verification of an over-long password returns `False`. |

### F-05 — Hardcoded demo password string

| | |
|---|---|
| Verdict | **Accepted risk** in the original (a documented classroom string, not a live credential). Still **removed** in `fixed/` so the scanner finding clears and the example no longer teaches hardcoding. |
| Sources | Bandit B105 at `password_hash.py:36`; AI-05. |
| CWE | **CWE-259** Use of Hard-coded Password. |
| OWASP Top 10:2021 | **A07 Identification and Authentication Failures.** |
| Severity | **Low** in this repository. The string `demo_password` is a sample, and the README already says so. |
| Fix | The fixed script generates a throwaway password with `secrets.token_urlsafe(16)` unless the caller passes `--password`. No password literal remains in the source. |

### F-06 — Caesar cipher is not modern encryption

| | |
|---|---|
| Verdict | **Accepted risk.** This is the point of the exercise. |
| Sources | AI-06 only. The scanners did not flag it. |
| CWE | **CWE-327** Use of a Broken or Risky Cryptographic Algorithm. |
| OWASP Top 10:2021 | **A02 Cryptographic Failures** — if someone reused it to hide secrets, which the original README already warns against. |
| Severity | Informational. |
| Fix | No algorithm change (a real cipher would no longer be a Caesar-cipher lesson). The fixed script prints a warning on stderr and caps input length at 4,096 characters. |

### F-07 — Password hash printed to standard output

| | |
|---|---|
| Verdict | **Accepted risk.** |
| Sources | AI-07 only. |
| CWE | CWE-532 (Insertion of Sensitive Information into Log File) is the nearest match; this is a demo `print`, not a production log. |
| OWASP Top 10:2021 | A09 Security Logging and Monitoring Failures, only if this pattern were copied into a service log. |
| Severity | Informational. The script exists to show a hash. |
| Fix | None. The fixed script still prints the hash, and now says when the password itself was generated for the run. |

## Tool findings, item by item

| ID | Tool | Rule | Location | Claimed CWE | Verdict | Maps to |
|---|---|---|---|---|---|---|
| T-B102-1 | Bandit | B102 `exec_used` | `original/code-injection-demo/hack1.py:35` | CWE-78 (incorrect; CWE-94) | True positive | F-01 |
| T-B102-2 | Bandit | B102 `exec_used` | `original/code-injection-demo/hack2.py:31` | CWE-78 (incorrect; CWE-94) | True positive | F-01 |
| T-B102-3 | Bandit | B102 `exec_used` | `original/code-injection-demo/hack3.py:30` | CWE-78 (incorrect; CWE-94) | True positive | F-01 |
| T-B105 | Bandit | B105 `hardcoded_password_string` | `original/bcrypt-password-hash/password_hash.py:36` | CWE-259 | Accepted risk (original); remediated in `fixed/` | F-05 |
| T-SG-1 | Semgrep | `exec-detected` | `hack1.py:35` | code injection (rule text) | True positive | F-01 |
| T-SG-2 | Semgrep | `exec-detected` | `hack2.py:31` | code injection (rule text) | True positive | F-01 |
| T-SG-3 | Semgrep | `exec-detected` | `hack3.py:30` | code injection (rule text) | True positive | F-01 |
| T-PIP | pip-audit | — | `original/bcrypt-password-hash/requirements.txt` (`bcrypt==5.0.0`) | — | No known vulnerabilities. Pin left unchanged. | — |

Bandit and Semgrep independently reported the same three `exec()` sites. That is six true-positive **reports** of one unique issue, not six unique bugs.

## AI findings, item by item

| ID | AI claim | Verdict | Maps to | Reason |
|---|---|---|---|---|
| AI-01 | `exec()` of file contents in `hack1.py`–`hack3.py` is code injection | True positive | F-01 | Confirmed by reading the three scripts and by both scanners. |
| AI-02 | The metadata helper accepts any path, including `../` and symlinks | True positive | F-02 | Confirmed: `os.stat(file_path)` with no base-directory check. |
| AI-03 | `bcrypt.gensalt()` should set `rounds` explicitly | True positive | F-03 | Confirmed in source. Default is currently 12; still worth pinning. |
| AI-04 | bcrypt will silently truncate passwords over 72 bytes | True positive | F-04 | Confirmed against bcrypt's documented 72-byte limit. |
| AI-05 | Hardcoded `demo_password` / `wrong_password` are hardcoded secrets | Accepted risk | F-05 | The strings are classroom samples, already described as such. `wrong_password` is only an incorrect guess, not a stored secret. |
| AI-06 | The Caesar cipher is weak cryptography | Accepted risk | F-06 | True, and already documented in the original README. |
| AI-07 | Printing the hash can leak a secret | Accepted risk | F-07 | Acceptable in a script whose job is to show a hash. |
| AI-08 | `check_password` should use `hmac.compare_digest` because the current compare may leak timing | **False positive** | — | `bcrypt.checkpw` already compares in constant time. Wrapping its boolean result in `compare_digest` would not help, and replacing `checkpw` with a string `==` would make things worse. |
| AI-09 | Unsanitised `input()` in `cipher.py` is an injection risk | **False positive** | — | The string is only shifted character by character. It is never passed to `exec`, `eval`, `os.system`, a shell, or a query. |
| AI-10 | `open()` without `encoding="utf-8"` is a security vulnerability | **False positive** | — | It is a portability and consistency issue, not a vulnerability in these scripts. The fixed code sets an encoding where it opens or reads text; that is quality, not a CVE-class fix. |

## OWASP Top 10:2021 map (unique issues)

| Finding | OWASP | CWE | After |
|---|---|---|---|
| F-01 `exec()` | A03 Injection | CWE-94 | Replaced with an allow-list |
| F-02 Unconstrained path | A01 Broken Access Control | CWE-73, CWE-22 | Paths must resolve inside `--base` |
| F-03 Implicit bcrypt cost | A02 / A07 | CWE-916 | `rounds=12` set explicitly |
| F-04 72-byte truncation | A07 | CWE-20 | Over-long passwords rejected |
| F-05 Hardcoded demo password | A07 | CWE-259 | Accepted in original; removed in `fixed/` |
| F-06 Caesar cipher | A02 (if misused) | CWE-327 | Accepted; warning added |
| F-07 Hash printed | A09 (if misused) | CWE-532 (loose) | Accepted; no change |

## After-scan check

`outputs/after/` is a re-run of the same tools against `fixed/` only. Bandit and Semgrep reported no remaining findings. pip-audit still reports no known vulnerabilities in `bcrypt==5.0.0`. F-06 and F-07 remain accepted risks and are not scanner findings.
