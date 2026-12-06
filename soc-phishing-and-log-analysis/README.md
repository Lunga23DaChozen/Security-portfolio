# SOC practice: phishing triage and SSH log analysis

A blue-team investigation written up as a SOC analyst would write it: one phishing ticket, one host log review, and three detection rules derived from what was found. The work uses existing, public, freely downloadable datasets only. Nothing was sent, no live system was touched, and no lure URL was visited.

> **Status:** complete. The analysis was run on 6 December 2026, Africa/Johannesburg, against the 2022 Nazario phishing mailbox and the Loghub OpenSSH lab log (10 December 2017 to 7 January 2018).

## What this is

- A practice investigation, not a client incident and not a shift on a production SOC.
- A full header-to-verdict ticket on a Standard Bank payment-confirmation lure, plus a related message from the same campaign 15 days later.
- A structured review of 28 days of SSH authentication logs: brute-force volume, password sprays, accepted logins, a shared-IP lead, a log gap, and unexpected sshd ports.
- Replayable Python scripts, SHA-256-checked downloads, defanged excerpts, and Sigma-style detections.

The raw mailbox and the 70 MB SSH log are not stored in this repository. [`scripts/download-datasets.sh`](scripts/download-datasets.sh) fetches them, and [DATA-LICENSES.md](DATA-LICENSES.md) records the sources and licences.

## Headline results (6 December 2026)

| | Finding |
|---|---|
| Phishing verdict | **Malicious.** Credential-harvesting lure spoofing `noreply@standardbank[.]co[.]za`. |
| Authentication | SPF softfail, DKIM none, DMARC fail with **policy=none** — so the fail did not stop delivery. The gateway still tagged it as spam (score 36.30). |
| Call-to-action | `hxxps://pcinfoweb[.]com/-/timex9/timex9`, not a Standard Bank host. Official bank images are hotlinked to dress the page. |
| Related campaign | Same template on 5 May 2022, same origin client IP, relay rotated to `safex[.]az`, landing host rotated to `medequipargos[.]com`. |
| SSH window | 10 December 2017 to 7 January 2018 (28.43 days), 655,147 lines. |
| Failed passwords | **344,631** once syslog `message repeated N times` lines are expanded (160,620 direct lines + 184,011 repeats). |
| Noisiest source | 59[.]63[.]188[.]30 — 86,294 failures, all against `root`, **zero** accepted logins. |
| Accepted logins | 182 password successes for nine lab-style accounts. **None** for `root` or `admin`. None from the top brute-force sources. |
| Other notes | sshd also listened on ports 447 and 902 after a late-December restart. One shared-IP “failed `root` then accepted another user” lead was reviewed and not treated as a confirmed compromise. |

## Skills shown

- Triaging a real phishing message from the raw RFC 5322, not from a screenshot
- Reading SPF, DKIM and DMARC from `Authentication-Results`, including the difference between a fail and a policy that actually rejects
- Comparing the From domain with href destinations, and clustering two messages into one campaign
- Defanging indicators and redacting recipient personal data before publication
- Parsing a large authentication log, including syslog repeat compression that otherwise under-counts an attack
- Separating focused `root` guessing from password sprays, and typo retries from a true cross-user lead
- Mapping activity to MITRE ATT&CK and turning findings into detection rules

## Tools

Python 3 (standard library only: `mailbox`, `email`, `re`, `json`), `curl`, `tar`, `sha256sum`. No commercial SIEM was required.

## How to read this repository

1. This README for the picture, then [DATA-LICENSES.md](DATA-LICENSES.md) for sources and licences.
2. [`phishing-triage/analyst-ticket.md`](phishing-triage/analyst-ticket.md) — the phishing ticket. The defanged excerpt sits beside it.
3. [`log-analysis/investigation.md`](log-analysis/investigation.md) — the SSH investigation, with script outputs in [`log-analysis/outputs/`](log-analysis/outputs/).
4. [`detections/`](detections/) — three Sigma-style rules taken from the findings.
5. [`walkthrough.md`](walkthrough.md) — how to download the data and replay the analysis yourself.

## Layout

```
phishing-triage/     analyst ticket, related-campaign note, redacted defanged samples
log-analysis/        investigation, script outputs, short log excerpts
detections/          Sigma-style rules and a short explanation
scripts/             download, extract, and analyse
data/                download target (raw datasets are not committed)
DATA-LICENSES.md     sources, attribution, and licence notices
walkthrough.md       replay steps
```

## MITRE ATT&CK mapping

| ID | Technique | Where it appears |
|---|---|---|
| T1566.002 | Phishing: Spearphishing Link | Standard Bank HTML sign-in control to `pcinfoweb[.]com` |
| T1598.003 | Phishing for Information: Spearphishing Link | Payment / e-statement pretext |
| T1036.005 | Masquerading: Match Legitimate Name or Location | Spoofed bank From address and hotlinked official images |
| T1586.002 | Compromise Accounts: Email Accounts | Message submitted as authenticated `nagios` on `threadses[.]com` (likely abused infrastructure; not independently proven) |
| T1110.001 | Brute Force: Password Guessing | 344,631 failed SSH passwords; 86,294 from one source against `root` |
| T1110.003 | Brute Force: Password Spraying | Sources trying 50–212 distinct usernames |
| T1078 | Valid Accounts | 182 accepted password logins by lab accounts (legitimate use in this dataset, still the technique a guessing attack is aiming for) |

## Lessons learned

- A real logo, a formal footer and a bank From address are not authentication. `Authentication-Results` and the href host are.
- DMARC `policy=none` records a fail and then delivers the mail. `quarantine` or `reject` is what changes the outcome. A spam score can still help, but it is a different control.
- Campaigns rotate relays and landing hosts while keeping the template and, in this case, the origin client IP.
- If you count only `Failed password` lines, syslog repeat compression will hide the worst of an SSH guessing wave. Expanding `message repeated N times` more than doubled the failure count here.
- “Success after failures” is usually typo retries on a shared account. Look at whether the username changed, and whether it is the same connection or only the same IP.
- An internet-facing SSH service that still accepts passwords will attract industrial guessing. Keys, disabled `root` login, and an allow-list address the cause; detections address the symptom.

## Ethics and scope

Only public datasets that can be downloaded without an account were used. Recipient addresses and telephone numbers were redacted. Indicators in the write-ups are defanged (`hxxp`, `[.]`). Lure URLs were not fetched and no reputation or DNS query was sent to those hosts. The download script and the analysis scripts target the published corpus and the local log file only. Do not run them against a mail system or SSH server you do not own, and do not use the samples to contact anyone.

## Author

Lunga Dlamini, Durban, South Africa. [LinkedIn](https://www.linkedin.com/in/lunga-dlamini-a53b49275) · [GitHub](https://github.com/Lunga23DaChozen) · [Aether Design](https://aetherdesign-za.netlify.app)
