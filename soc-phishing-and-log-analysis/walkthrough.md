# Walkthrough: replay this investigation

The write-ups in this repository were produced from public datasets with the scripts in `scripts/`. You can repeat every step on your own machine. Do not visit any URL found inside a phishing message, even to “check” it. Defang first, and reason about the domain and path. Do not send mail, do not contact addresses in the samples, and do not point the analysis at a live mail server or SSH host you do not own.

## 0. What you need

- Python 3 (the scripts use only the standard library)
- `curl`, `tar`, `sha256sum`, and a shell
- About 80 MB of disk for the OpenSSH log and the 2022 mailbox

## 1. Download the datasets

From the repository root:

```bash
./scripts/download-datasets.sh
```

The script checks these SHA-256 sums:

| File | SHA-256 |
|---|---|
| `SSH.tar.gz` (Zenodo) | `296610a35773f58b7c295e5407fc5ccdf48beb3c544fc14a6309addf904a2712` |
| `phishing-2022` | `a6291e2cb990204766fce425423949b403cce4ae6a660fc8d08812e40a063fa7` |

After a successful run you should have `data/SSH.log` and `data/phishing-2022`, plus the licence texts. See [DATA-LICENSES.md](DATA-LICENSES.md).

## 2. Phishing triage

Extract, redact and defang the two Standard Bank messages:

```bash
python3 scripts/extract_phishing_sample.py
```

This writes:

- `phishing-triage/sample-redacted-defanged.eml` — 20 April 2022 lure
- `phishing-triage/related-sample-redacted-defanged.eml` — 5 May 2022 follow-up

Open the ticket in [`phishing-triage/analyst-ticket.md`](phishing-triage/analyst-ticket.md) and confirm you can see, in the excerpt:

1. `spf=softfail`, `dkim=none`, `dmarc=fail` with `policy=none`.
2. Two Received hops: an unknown client authenticating as `nagios` to `tewhsrv01.threadses[.]com`, then that host handing the message to the recipient gateway five days later.
3. A defanged call-to-action of `hxxps://pcinfoweb[.]com/-/timex9/timex9`, not a `standardbank` host.
4. A generic “Dear User” body and a footer that copies formal bank wording.
5. The related message using the same body, the same origin client IP, and a different landing host, `hxxp://medequipargos[.]com/fixture/edge`.

Optional check, if you want to see how the extractor found the messages, without writing live URLs into your shell history as clickable links:

```bash
python3 - <<'PY'
import mailbox
from email.header import decode_header, make_header

def dec(v):
    return str(make_header(decode_header(v))) if v else ""

mbox = mailbox.mbox("data/phishing-2022")
print("messages in phishing-2022:", len(mbox))
for msg in mbox:
    subj = dec(msg.get("Subject"))
    if "Payment confirmation_2022-04-20" in subj or "Payment Notification_2022-05-05" in subj:
        print(dec(msg.get("Date")), "|", subj, "|", (msg.get("Authentication-Results") or "")[:160].replace("\n", " "))
PY
```

Do not dump the HTML to a browser.

## 3. SSH log analysis

```bash
python3 scripts/analyze_ssh.py --defang
```

`--defang` writes IPv4 addresses as `59[.]63[.]188[.]30` so the output tables are safe to paste. The figures should match [`log-analysis/outputs/summary.json`](log-analysis/outputs/summary.json), including:

- 655,147 lines, 10 December 2017 06:55:46 to 7 January 2018 17:22:01
- 344,631 expanded failed passwords (160,620 direct lines plus 184,011 from syslog repeats)
- 182 accepted password logins, none for `root` or `admin`
- 86,294 failures from 59[.]63[.]188[.]30, all for `root`, zero accepts
- one cross-user lead in `log-analysis/outputs/cross_user_success_after_fail.txt`

Then read [`log-analysis/investigation.md`](log-analysis/investigation.md) against those tables. In particular, confirm:

1. Why a grep for `Failed password` alone under-counts (look at excerpt 3 in [`log-analysis/excerpts/ssh-log-excerpts.txt`](log-analysis/excerpts/ssh-log-excerpts.txt)).
2. The late-December log gap and the sshd listeners on ports 22, 447 and 902.
3. That the 2 January 11:20 event is two different connections from a shared IP, not a single session that guessed `root` and then logged in.

To see the repeat-compression lines yourself:

```bash
python3 - <<'PY'
import re
from pathlib import Path
pat = re.compile(r"message repeated (\d+) times: \[ Failed password")
n_lines = n_extra = 0
for line in Path("data/SSH.log").open(errors="replace"):
    m = pat.search(line)
    if m:
        n_lines += 1
        n_extra += int(m.group(1))
print("repeat lines", n_lines, "additional failures", n_extra)
PY
```

## 4. Detections

Read [`detections/README.md`](detections/README.md) and the three Sigma rules. For interview practice, be ready to explain:

- why the brute-force rule must expand `message repeated N times`
- how the spray rule differs (distinct usernames, not raw volume)
- why a DMARC `policy=none` fail is still an alert condition, and why a mismatched href domain matters more than a convincing logo

## 5. Limits to be honest about

- This is a replay of public data, not a shift in a live SOC.
- Lure URLs were not fetched, and no live reputation or DNS lookups were performed as part of the published write-up.
- Log timestamps have no timezone; years are inferred as described in the investigation.
- The Nazario mailbox is one researcher’s inbox from 2022. The OpenSSH log is a lab host from 2017–2018. Findings describe those datasets, not a current production estate.
