# Walkthrough

How to replay the scans and the fixed scripts. Run everything from the repository root. You need Python 3.11+ (the review was done on Python 3.13), a virtual environment, and a network connection the first time you install the tools and when pip-audit talks to the advisory service.

The commands below use relative paths only.

## 1. Install the scanners

```
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install 'bandit[toml]' semgrep pip-audit bcrypt
```

Versions used on 6 December 2026: Bandit 1.9.4, Semgrep 1.188.0, pip-audit 2.10.1, bcrypt 5.0.0 (the version pinned in the tools). Newer versions may add or remove findings; keep the raw output if you compare.

## 2. Re-run the before and after scans

```
./scripts/run-scans.sh original outputs/before
./scripts/run-scans.sh fixed outputs/after
```

Each run writes `bandit.txt`, `bandit.json`, `semgrep.txt`, `semgrep.json`, `pip-audit.txt`, `pip-audit.json`, `pip-audit.md` and `tool-versions.txt` into the output folder. The copies already in this repository are the 6 December 2026 results.

What you should see:

- **Before:** Bandit reports three `B102` (`exec`) issues and one `B105` (hardcoded `demo_password`). Semgrep reports three `exec-detected` findings in the same files. pip-audit reports no known vulnerabilities in `bcrypt==5.0.0`.
- **After:** Bandit and Semgrep are clean on `fixed/`. pip-audit is still clean. The original `exec()` scripts are not part of the after scan; they remain under `original/` for comparison.

## 3. Run the fixed tools

Install the bcrypt pin first:

```
pip install -r fixed/bcrypt-password-hash/requirements.txt
```

Password hashing (generates a throwaway password, then verifies it):

```
python fixed/bcrypt-password-hash/password_hash.py
```

An over-long password should be rejected (this must print an error and exit non-zero):

```
python -c "import sys; sys.argv=['password_hash.py','--password','A'*73]; from importlib.machinery import SourceFileLoader; m=SourceFileLoader('password_hash','fixed/bcrypt-password-hash/password_hash.py').load_module(); raise SystemExit(m.main(sys.argv[1:]))"
```

A simpler check of the same rule:

```
python - <<'PY'
from importlib.machinery import SourceFileLoader
m = SourceFileLoader("password_hash", "fixed/bcrypt-password-hash/password_hash.py").load_module()
try:
    m.hash_password("A" * 73)
    raise SystemExit("expected a ValueError")
except ValueError as exc:
    print("rejected:", exc)
PY
```

Caesar cipher:

```
python fixed/caesar-cipher/cipher.py "Hello, world"
```

You should see a warning on stderr, then `Wtaad, ldgas`.

File metadata, on the sample included in the folder:

```
python fixed/file-metadata-forensics/forensics.py sample.txt --base fixed/file-metadata-forensics
```

A path outside the allowed directory should be refused:

```
python fixed/file-metadata-forensics/forensics.py ../README.md --base fixed/file-metadata-forensics
```

Allow-listed command runner (the files still contain `hack()`, but they are not executed as code):

```
python fixed/code-injection-demo/hack1.py
```

A second statement should be refused. From the repository root:

```
printf 'hack()\nprint(1)\n' > /tmp/ai-review-reject-command.txt
python -c "
from pathlib import Path
import sys
sys.path.insert(0, 'fixed/code-injection-demo')
from safe_command import parse_command
try:
    parse_command(Path('/tmp/ai-review-reject-command.txt').read_text())
    raise SystemExit('expected rejection')
except ValueError as exc:
    print('rejected:', exc)
"
```

If you would rather stay inside the repo, copy a throwaway file under `fixed/code-injection-demo/`, test it, and delete it. Do not commit it.

## 4. Compare original and fixed

- `original/code-injection-demo/hack1.py` still calls `exec()`. Do not point it at a file you do not trust, and do not reuse that pattern.
- `fixed/code-injection-demo/safe_command.py` is the replacement.
- [`triage.md`](triage.md) explains why each finding was fixed, accepted, or rejected.
- [`ai-review-prompt-and-output.md`](ai-review-prompt-and-output.md) is the AI pass, labelled as suggestions.

## 5. Limits

- The after scan is of `fixed/` only. Scanning the whole repository would still report `exec()` in `original/`, which is deliberate.
- pip-audit is only as current as the advisory service on the day you run it. A clean result on 6 December 2026 is not a promise about later CVEs.
- Semgrep and Bandit rule updates can change findings. The committed `outputs/` files are the evidence for this review.
- The path check in the metadata helper is a workspace restriction, not a sandbox. It does not replace operating-system permissions.
- This walkthrough does not run the original `exec()` scripts on anything other than their bundled `hack().` text files, and you should not either.
