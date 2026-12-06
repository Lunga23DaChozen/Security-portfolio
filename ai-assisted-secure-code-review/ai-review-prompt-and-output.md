# AI review: prompt and output

This file is the AI review pass in the LFD126 workflow: prepare the code, ask an assistant to find vulnerabilities, then treat every item as a **suggestion** until a human has triaged it. The decisions are in [`triage.md`](triage.md), not here.

- **Date:** 6 December 2026, Africa/Johannesburg
- **Reviewer:** an AI coding assistant, asked to review source I own
- **Scope:** the four bootcamp tools in `original/` (bcrypt password hashing, Caesar cipher, file-metadata forensics, and the `exec()` injection demo)
- **Labelling:** everything under "AI output" below is AI-generated. It has not been edited to hide mistakes. Three of the ten suggestions were later classed as false positives.

The prompt is the one that was used. The output is the assistant's reply to that prompt.

## Prompt

```
You are assisting with a defensive secure code review of Python tools I wrote
and own. This is not a request to attack any third-party system.

Context
- I am an early-career cybersecurity learner. I am taking the Linux Foundation
  course LFD126 (Finding and Fixing Vulnerabilities Using AI).
- The code is classroom work from a bootcamp: a bcrypt password-hashing
  script, a Caesar cipher, a file-metadata helper that uses os.stat, and three
  short scripts (hack1.py, hack2.py, hack3.py) that read a local text file and
  pass its contents to exec().
- The exec() scripts are a teaching demo of code injection. I still want them
  reviewed as if the pattern might be copied elsewhere, and I want a safe
  alternative described.
- Please review only this code. Do not suggest exploits against other
  applications, networks or people.

What I want from you
1. List candidate vulnerabilities and insecure patterns. For each one give:
   - a short title
   - file and line (or function) if you can see them
   - severity (critical / high / medium / low / informational)
   - CWE and OWASP Top 10:2021 mapping if one applies
   - why you think it is a problem, with a brief evidence quote
   - a concrete, defensive fix (input validation, allow-lists, safer APIs,
     constant-time comparison, explicit bcrypt cost, safe path handling,
     and so on — only where they actually apply)
2. If a finding is already an intentional teaching vulnerability, still report
   it, and say so.
3. If you are unsure, say so rather than inventing a vulnerability.
4. Call out anything you considered and rejected, so I can see your working.
5. Do not claim a finding is confirmed. These are suggestions for me to triage
   against the source and against static analysis.

Return a numbered list, then a short summary of themes.
```

## AI output

The following suggestions are **AI-generated** and were later triaged in `triage.md`. They are not, by themselves, a confirmation that a vulnerability exists.

---

I reviewed the four tools as source you own. These are suggestions for you to confirm, not confirmed vulnerabilities.

### 1. `exec()` of file contents is code injection — High

- **Where:** `original/code-injection-demo/hack1.py` (around the `exec(code)` call), and the same pattern in `hack2.py` and `hack3.py`.
- **CWE / OWASP:** CWE-94 (Code Injection), related CWE-95; OWASP A03:2021 Injection.
- **Why:** Each script reads a local `.txt` file and passes the whole contents to `exec()`. The bundled files only call `hack()`, but any Python in that file would run with the process's privileges. If this pattern is copied into a program that reads untrusted input, it is a high-severity injection flaw. In this repository it is also an intentional teaching demo; still treat it as a real bug in any copy you would reuse.
- **Fix:** Do not use `exec()` or `eval()`. Parse a command name and dispatch through an allow-list, for example `{"hack": hack}`. Reject empty files, extra statements, and unknown names. Keep the original scripts for the lesson, and ship the allow-listed version beside them.

### 2. File metadata helper accepts any path — Medium

- **Where:** `original/file-metadata-forensics/forensics.py`, `extract_metadata()` and the `input("Enter the file path: ")` call in `main`.
- **CWE / OWASP:** CWE-22 / CWE-73; OWASP A01:2021 Broken Access Control.
- **Why:** The path from the user is passed to `os.stat()` and `os.path.abspath()` with no allowed-directory check. `os.stat` follows symlinks. A path such as `../../etc/passwd`, or a symlink that points outside the working folder, will be examined if the operating system allows it. On a local CLI this is partly limited by the user's own permissions, but the program does not enforce a workspace of its own, and the pattern would be unsafe behind a service.
- **Fix:** Resolve the path (`Path.resolve()`), require the final target to sit inside a `--base` directory, and reject outbound `../` walks and outbound symlinks. Catch `FileNotFoundError`, `PermissionError` and `OSError` specifically.

### 3. bcrypt work factor is left to the library default — Low

- **Where:** `original/bcrypt-password-hash/password_hash.py`, `salt = bcrypt.gensalt()`.
- **CWE / OWASP:** CWE-916; OWASP A02 / A07.
- **Why:** `gensalt()` currently defaults to a work factor of 12, which is reasonable, but the cost is implicit. A default change, or a later copy of this call with a weaker cost, would be easy to miss.
- **Fix:** Set the cost in source, for example `bcrypt.gensalt(rounds=12)`, and reject values that are too low.

### 4. Passwords longer than 72 bytes are silently truncated — Low

- **Where:** `hash_password()` and `check_password()` in `password_hash.py`.
- **CWE / OWASP:** CWE-20; OWASP A07.
- **Why:** bcrypt only uses the first 72 bytes of the password. The script does not check the length, so two long passwords that share a 72-byte prefix can hash the same. I have not executed a proof here; this is from bcrypt's documented behaviour.
- **Fix:** Reject a password whose UTF-8 encoding is longer than 72 bytes, and do not pass an over-long value into `hashpw`.

### 5. Hardcoded password strings in the bcrypt demo — Low

- **Where:** `password_hash.py`, `sample_password = "demo_password"`, and the later `"wrong_password"` guess.
- **CWE / OWASP:** CWE-259; OWASP A07.
- **Why:** Static analysers often flag this, and copying the pattern into a real login service would be a hardcoded credential. In this script the strings are clearly samples. I would still avoid leaving a password literal in source if a generated throwaway secret, or a `--password` argument, can teach the same point.
- **Fix:** Generate a one-off password with `secrets.token_urlsafe()`, or read one from the caller. Never embed production credentials.

### 6. Caesar cipher is not encryption — Informational

- **Where:** `original/caesar-cipher/cipher.py`, `encode_message()`.
- **CWE / OWASP:** CWE-327; OWASP A02 if someone used it to hide secrets.
- **Why:** A 15-character shift is a classical teaching cipher and is trivial to reverse. The folder README already says it is not modern encryption. This is a limitation of the exercise, not a surprise bug.
- **Fix:** Keep the algorithm if the lesson is Caesar. Add a runtime warning, and do not use this script to protect real data.

### 7. The password hash is printed to standard output — Informational

- **Where:** `password_hash.py`, `print("Hashed Password:", ...)`.
- **CWE / OWASP:** Nearest is CWE-532 (sensitive data in logs); OWASP A09 if this were a service log.
- **Why:** The script exists to show a hash, so printing it is expected. In production code, hashes belong in a password store, not in console logs.
- **Fix:** No change required for a demo. Do not copy the `print` into a server log.

### 8. Password verification may be vulnerable to timing attacks — Low

- **Where:** `check_password()` in `password_hash.py`, which returns `bcrypt.checkpw(...)`.
- **CWE / OWASP:** CWE-208; OWASP A07.
- **Why:** A plain string comparison of hashes can leak how many characters matched. I recommend verifying with `hmac.compare_digest` (or comparing digest bytes in constant time) as well as, or instead of, relying on `checkpw`.
- **Fix:** Use `hmac.compare_digest` on the computed and stored hashes, or confirm that the bcrypt wrapper already does a constant-time compare and keep `checkpw`.

### 9. Unsanitised `input()` in the Caesar cipher — Low

- **Where:** `original/caesar-cipher/cipher.py`, `message = input("Enter a message to encode: ")`.
- **CWE / OWASP:** CWE-20; possibly A03 if the value were executed or sent to a shell.
- **Why:** The program takes unsanitised user input and processes it. Without validation, malicious input could lead to injection or unexpected behaviour.
- **Fix:** Validate length and treat the input as data only. Avoid passing it to `eval`, `exec`, or a shell (I do not see those calls here, but the input should still be bounded).

### 10. Text files opened without an explicit encoding — Informational

- **Where:** `open('hack1.txt', 'r')` (and the same pattern in `hack2.py`, `hack3.py`); the metadata helper does not open the file as text.
- **CWE / OWASP:** No strong OWASP mapping. Sometimes discussed under CWE-20 or as a portability defect.
- **Why:** The default encoding depends on the locale. A mismatch can raise or mis-decode content. In some reviews this is treated as a security issue because decoded text later reaches a dangerous API.
- **Fix:** Use `open(..., encoding="utf-8")` or `Path.read_text(encoding="utf-8")`.

### Considered and not raised as findings

- I did not treat the Caesar cipher itself as a missing `exec` or command-injection path, beyond the general input note in item 9. The characters are only shifted.
- I did not find SQL, XML, pickle, `os.system`, or `eval()` in this tree.
- `pip` dependencies other than `bcrypt` are not declared, so I have not suggested a package CVE. That needs a dependency audit, not a source guess.
- `st_ctime` on Linux is metadata-change time, not creation time. That is an accuracy issue, not a vulnerability, so I have not numbered it.

### Themes

The serious, reusable bug is `exec()` on file contents. Next is path handling in the metadata helper. The bcrypt script is on the right track (random salt, `checkpw`) and mainly needs an explicit cost, a 72-byte check, and no hardcoded sample password. The Caesar cipher is weak by design and should stay clearly labelled.

Please confirm each item against the source and against your scanner output before you change anything.

---

## How this output was used

Every numbered item was taken into [`triage.md`](triage.md). AI-01 to AI-04 were confirmed as true positives and fixed. AI-05 to AI-07 were classed as accepted risks (AI-05 was still cleaned up in `fixed/`). AI-08, AI-09 and AI-10 were classed as false positives: `bcrypt.checkpw` is already constant-time, the cipher does not execute its input, and a missing `encoding=` argument is not a vulnerability here.

That 30% false-positive rate is the main lesson I wanted this file to show. The AI was also useful: F-02, F-03 and F-04 did not appear in Bandit or Semgrep, and would have been missed if I had trusted the scanners alone.
