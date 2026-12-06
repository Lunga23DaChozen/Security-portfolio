# AI-assisted secure code review: finding and fixing vulnerabilities

A defensive review of four small Python tools I wrote during the Stellenbosch University / HyperionDev Cyber Security Online Bootcamp. I ran two static analysers and a dependency audit, asked an AI assistant to review the same code, then triaged every finding by hand before fixing the true positives. The work follows the workflow taught in the Linux Foundation course [LFD126: Finding and Fixing Vulnerabilities Using AI](https://training.linuxfoundation.org/training/finding-and-fixing-vulnerabilities-using-ai-lfd126/), which I am taking now.

> **Status:** complete. The review was run on 6 December 2026, Africa/Johannesburg, against a snapshot of my public [security-tools](https://github.com/Lunga23DaChozen/security-tools) repository. The original snapshot is unchanged; the hardened copies live in `fixed/`.

## What this is

- A before-and-after record of static analysis (Bandit, Semgrep, pip-audit) on code I own.
- An AI review pass, with the prompt and the model's suggestions published in full and labelled as AI-generated.
- A manual triage of every tool and AI finding as a true positive, a false positive, or an accepted risk, including how often the AI was wrong.
- Hardened copies of the tools, then a second scan to show the true positives are gone.
- A mapping of the findings to CWE and the OWASP Top 10 (2021).

This is a secure-code-review and remediation exercise. It is not a pentest of anyone else's system, and it is not a claim that the classroom `exec()` demo was a surprise. The point is to show the process: tools, AI, human judgement, a fix, and a re-scan.

## Headline results (6 December 2026)

| | Before (`original/`) | After (`fixed/`) |
|---|---|---|
| Bandit 1.9.4 | 3 Medium (`exec`), 1 Low (hardcoded demo password) | **0 findings** |
| Semgrep 1.188.0 (`p/python` + `p/security-audit`) | 3 `exec-detected` warnings | **0 findings** |
| pip-audit 2.10.1 on `bcrypt==5.0.0` | No known vulnerabilities | No known vulnerabilities |
| Unique issues fixed | — | **F-01 to F-05** (warning added for F-06) |
| AI suggestions | 10 | — |
| AI false positives | **3 of 10 (30%)** | — |
| Tool false positives | **0 of 7 (0%)** | — |
| Tool false negatives | 3 unique issues the scanners missed and the AI (then a human) caught | — |

The highest-severity issue is F-01: three classroom scripts run a local text file with `exec()` (CWE-94, OWASP A03:2021 Injection). That pattern is intentional in the original teaching demo. The fixed copies replace it with an allow-listed command parser. Bandit labelled the same finding as CWE-78 (OS command injection), which is the wrong CWE; the triage corrects it.

## Skills shown

- Running free static analysis and a Python dependency audit, and keeping the raw output
- Prompting an AI assistant to review source I own, then treating its output as suggestions, not facts
- Deduplicating overlapping tool and AI reports of the same bug
- Triaging each item as a true positive, a false positive or an accepted risk, with a reason
- Measuring AI precision, and recording what the scanners missed
- Remediating code injection, path restriction, password-hashing hardening and input validation
- Mapping findings to CWE and the OWASP Top 10
- Re-running the same tools to show a clean after state

## Tools

Python 3.13, Bandit 1.9.4, Semgrep 1.188.0 with the `p/python` and `p/security-audit` rulesets, pip-audit 2.10.1 against the PyPI advisory service, bcrypt 5.0.0 (the version pinned in the original tool).

## How to read this repository

1. This README for the picture, then [`walkthrough.md`](walkthrough.md) if you want to replay the scans and the fixed scripts.
2. [`triage.md`](triage.md) — every tool and AI finding, the decision, and the CWE / OWASP mapping.
3. [`ai-review-prompt-and-output.md`](ai-review-prompt-and-output.md) — the prompt I used and the AI's suggestions, labelled as such.
4. [`original/`](original/) — unmodified snapshot of the bootcamp tools. [`fixed/`](fixed/) — the hardened copies.
5. Raw scanner output in [`outputs/before/`](outputs/before/) and [`outputs/after/`](outputs/after/).

## Layout

```
original/          snapshot of the four bootcamp tools, left unchanged
fixed/             remediated copies, with a README in each folder
outputs/before/    Bandit, Semgrep and pip-audit on original/
outputs/after/     the same tools on fixed/
triage.md          manual decisions and CWE / OWASP mapping
ai-review-prompt-and-output.md
walkthrough.md     how to replay the work
scripts/           run-scans.sh, repeats the before or after scan
```

## Method

1. Copy the four tools into `original/` and leave that copy alone.
2. Run Bandit, Semgrep (`p/python` and `p/security-audit`) and pip-audit on `original/`, and keep the raw output.
3. Ask an AI assistant to review the same code. Record the prompt and the model's findings as AI-generated suggestions.
4. Triage every finding by hand. Deduplicate reports of the same issue. Mark each one as a true positive, a false positive or an accepted risk, and say why. The `exec()` demo stays in `original/` as an intentional teaching case; the fix sits beside it in `fixed/`.
5. Remediate the true positives in `fixed/`: replace `exec()` / dynamic evaluation with an allow-list, validate and bound file paths, set the bcrypt cost, reject passwords that would be truncated, and stop hardcoding a demo password. Re-run the same tools on `fixed/`.

## Lessons learned

- AI review found three real issues the scanners missed (an unconstrained file path, an implicit bcrypt work factor, and bcrypt's 72-byte truncation). It also produced three false positives, including a timing-attack warning for `bcrypt.checkpw`, which is already constant-time. The suggestions were useful only after a human checked them.
- Static analysis was precise on this small corpus (no false positives) and noisy in a different way: Bandit and Semgrep both reported the same three `exec()` sites, and Bandit mapped them to the wrong CWE. Deduplication and a CWE check still matter when the tools are right.
- An intentional teaching vuln should be labelled as such, kept for comparison, and replaced in the copy you would actually reuse. Leaving `exec()` in place with a comment is not a fix.
- A clean dependency audit is still a result. `bcrypt==5.0.0` had no known advisories on the day of the scan, so the pin was left alone.

## Ethics and scope

Only tools I wrote, already published in [security-tools](https://github.com/Lunga23DaChozen/security-tools), were reviewed. There was no testing of third-party applications, no exploit development against any system I do not own, and no use of the original `exec()` scripts against untrusted files. Do not copy the original injection demo into other projects, and do not run it on input you do not trust.

## Author

Lunga Dlamini, Durban, South Africa. [LinkedIn](https://www.linkedin.com/in/lunga-dlamini-a53b49275)

Related public work: [security-tools](https://github.com/Lunga23DaChozen/security-tools) · [Aether Design website security audit](https://github.com/Lunga23DaChozen/aether-site-security-audit)

Course: [LFD126 — Finding and Fixing Vulnerabilities Using AI](https://training.linuxfoundation.org/training/finding-and-fixing-vulnerabilities-using-ai-lfd126/) (Linux Foundation / OpenSSF, in progress).
