# OpenSSH log investigation

Practice investigation of the public [Loghub OpenSSH dataset](https://github.com/logpai/loghub/tree/master/OpenSSH), collected on a lab host named `LabSZ`. This is not a production incident on a system I operate.

The analysis was run on 6 December 2026, Africa/Johannesburg, with `scripts/analyze_ssh.py`. The script expands rsyslog `message repeated N times` lines so that a compressed burst is counted as N additional failures. Tables in [`outputs/`](outputs/) are the script’s real output, with IPv4 addresses defanged for publication. Short raw-log excerpts are in [`excerpts/ssh-log-excerpts.txt`](excerpts/ssh-log-excerpts.txt).

The log lines do not include a year or a timezone. December entries are treated as 2017 and January entries as 2018, which matches the collection window documented by Loghub and the file’s January 2018 timestamp. Times are reported as they appear in the log, as the host’s local time, and are not converted.

## Questions

1. What is the volume and duration of authentication activity on this host?
2. Which source IPs produce the most failed passwords, and are they guessing one account or many?
3. Which usernames are targeted?
4. Were any logins accepted, and did any of those successes follow failures from the same IP (a possible brute-force win)?
5. Do accepted logins cluster at unusual hours?
6. Are there gaps, restarts, or unexpected sshd listeners?

## Method

- Download `SSH.tar.gz` from [Zenodo record 8196385](https://zenodo.org/records/8196385) and verify the SHA-256 in `scripts/download-datasets.sh`.
- Parse `Failed password`, `message repeated N times: [ Failed password ... ]`, `Accepted`, `Invalid user`, `POSSIBLE BREAK-IN ATTEMPT`, and `Server listening` lines with Python regular expressions (`scripts/analyze_ssh.py`).
- Count failures per source IP and per username; list IPs that fail against 20 or more distinct usernames (spray-like).
- For each source that later has an `Accepted` line, count prior failures from that IP, including whether the last failed username differs from the accepted account.
- Build a daily and hourly histogram.

A first pass that ignored syslog repeat compression counted 160,427 failed-password lines. Expanding the repeats added 184,011 failures. All figures below use the expanded counts.

## Findings

### Volume and window

| Item | Result |
|---|---|
| Lines in the downloaded file | 655,147 (Loghub documents 655,146) |
| First event | 10 December 2017, 06:55:46 |
| Last event | 7 January 2018, 17:22:01 |
| Span | 28.43 days |
| Failed passwords (expanded) | **344,631** |
| Direct `Failed password` lines | 160,620 |
| Additional failures from syslog repeats | 184,011 |
| Invalid user events | 14,405 |
| “POSSIBLE BREAK-IN ATTEMPT” (reverse DNS mismatch) | 19,406 |
| Accepted password logins | 182 |
| Distinct source IPs with at least one failed password | 1,008 |
| Distinct usernames in failed passwords | 1,746 |
| IPs with ≥ 20 / ≥ 100 / ≥ 1,000 failures | 212 / 85 / 23 |

The host was under continuous password guessing for almost the entire collection window.

### Loudest sources and targets

Top failed-password sources (expanded counts). None of these IPs has an accepted login.

| Rank | Source IP | Failures | Distinct usernames | Accepted from this IP |
|---:|---|---:|---:|---:|
| 1 | 59[.]63[.]188[.]30 | 86,294 | 1 (`root`) | 0 |
| 2 | 58[.]242[.]83[.]25 | 43,147 | 1 | 0 |
| 3 | 218[.]65[.]30[.]30 | 25,102 | 1 | 0 |
| 4 | 218[.]87[.]109[.]156 | 21,377 | 1 | 0 |
| 5 | 182[.]100[.]67[.]120 | 18,513 | 1 | 0 |
| 6 | 183[.]63[.]110[.]206 | 17,340 | 1 | 0 |
| 7 | 183[.]238[.]178[.]195 | 14,519 | 1 | 0 |
| 8 | 183[.]62[.]140[.]253 | 10,852 | 51 | 0 |
| 9 | 139[.]219[.]191[.]138 | 10,852 | 51 | 0 |
| 10 | 182[.]100[.]67[.]52 | 10,198 | 1 | 0 |

Two patterns show up at once:

- **Focused guessing against `root`.** The noisiest source alone produced 86,294 failures, all for `root`. Several other sources are also single-username.
- **Password spraying.** 115[.]71[.]16[.]143 tried 212 usernames (569 failures, about 2.7 attempts each). 119[.]7[.]221[.]129 tried 113 usernames. The pair 183[.]62[.]140[.]253 and 139[.]219[.]191[.]138 have **identical** totals (10,852 failures, 51 usernames). That is consistent with related tooling or a split campaign, not proven as a single actor.

Most-guessed usernames:

| Username | Failed passwords |
|---|---:|
| root | 323,827 |
| admin | 8,073 |
| test | 543 |
| oracle | 489 |
| support | 486 |
| user | 369 |
| pi | 352 |
| nagios | 296 |

`root` accounts for about 94% of all expanded failures. There is **no accepted login for `root`, `admin`, or the other common service accounts**.

### Accepted logins

182 accepted password logins, all using the `password` method, for nine accounts that look like lab users rather than default service names: `curi` (63), `hxu` (38), `fztu` (30), `jmzhu` (25), `suyuxin` (11), `zachary` (7), `yuewang` (4), `xxchen` (3), `tzhao` (1).

Many of those source IPs recur over days, which is consistent with the same people coming back. Several addresses in 137[.]189[.]0[.]0/16 appear; that prefix is the campus range of the Chinese University of Hong Kong, where the Loghub authors are based, so those successes are treated as likely legitimate campus access. I did not run live WHOIS or reputation queries against the noisier internet sources.

### Success after failures

Most “success after fail” rows are typo retries: the same lab username fails once or twice and then succeeds from the same IP, often one second later (for example `zachary` from 218[.]17[.]80[.]182).

One row is different and is worth a closer look:

| Time | Event | Source | Port / process |
|---|---|---|---|
| 10 Dec 2017, 16:17 | Accepted `jmzhu` | 183[.]62[.]156[.]108 | port 18507 |
| 21 Dec 2017, 12:56–20:26 | Accepted `fztu` (three times) | 183[.]62[.]156[.]108 | various |
| 2 Jan 2018, 11:20:13 | **Failed password for `root`** | 183[.]62[.]156[.]108 | port 45014, sshd[3377] |
| 2 Jan 2018, 11:20:21 | **Accepted `suyuxin`** | 183[.]62[.]156[.]108 | port 24291, sshd[3379] |

The failed `root` attempt and the successful `suyuxin` login are eight seconds apart, but they are **different connections** (different ports and PIDs). This IP already had successful lab-account logins weeks earlier, for more than one username, which is typical of a shared office NAT or a jump host. I do **not** treat this as a confirmed brute-force win. It is still a useful detection case: “failed for `root`, then accepted for a different user from the same IP.” On a shared NAT that rule will have false positives; it is written up as a lead, not as a compromise.

No IP in the top 25 brute-force table has an accepted login.

### Unusual hours

Failed passwords run all day. The noisiest hour in the host’s local time is 04:00–04:59 (24,091 failures). Accepted logins mainly fall in ordinary daytime and evening hours, with a peak of 17 at 09:00. There are 11 accepted logins between 00:00 and 05:59, almost all from accounts and IPs that also appear during the day (`hxu` from 111[.]222[.]107[.]90 appears several times just after midnight). I flag those as “review timezone / night work”, not as evidence of a break-in.

### Log gap and extra sshd ports

There are no log lines on 24–25 December or 27–28 December. On 26 December the only lines are an sshd start at 10:55:32, listening on **ports 22, 447 and 902** (IPv4 and IPv6). Traffic resumes on 29 December. That looks like a rebuild or maintenance window. Listening on 447 and 902 as well as 22 is unexpected and should be justified or removed; the large guessing campaigns were already aimed at this host on port 22 before the restart.

Daily expanded failures peak on **4 January 2018 at 77,389**, then 2 January (58,740) and 3 January (50,536). The post-holiday wave is where the loudest single-account `root` guessing concentrates.

## Incident-style timeline

| When (log local time) | What |
|---|---|
| 10 Dec 2017, 06:55 | Collection starts. Failed logins and reverse-DNS “POSSIBLE BREAK-IN ATTEMPT” lines appear immediately, including `webmaster` and `test9` from internet sources. |
| 10 Dec 2017 onward | Lab accounts (`jmzhu`, `fztu`, `curi`, and others) log in successfully with passwords from a small set of recurring IPs. Internet sources guess `root` and a long list of service usernames and never succeed. |
| 17 Dec 2017 | A busy pre-gap day (14,060 failures). |
| 24–25 Dec 2017 | No log lines. |
| 26 Dec 2017, 10:55 | sshd starts and listens on ports 22, 447 and 902. No authentication lines this day. |
| 27–28 Dec 2017 | No log lines. |
| 29 Dec 2017 | Logs resume. |
| 1–5 Jan 2018 | Largest guessing wave. 4 January is the peak day (77,389 failures). 59[.]63[.]188[.]30 alone contributes 86,294 `root` failures across the window, much of it in this period and compressed by syslog repeats. |
| 2 Jan 2018, 11:20 | Shared-IP lead: failed `root` then accepted `suyuxin` from 183[.]62[.]156[.]108, eight seconds apart, different connections. Not confirmed as a compromise. |
| 7 Jan 2018, 17:22 | Last event: accepted password for `jmzhu`. Collection ends. |

## Verdict and recommended response

- The internet-facing SSH service was the target of industrial password guessing and some password spraying for four weeks.
- There is no evidence in this log that the noisy sources won. `root` and `admin` never had an accepted password login.
- Accepted sessions belong to a small set of lab-style accounts, mostly from recurring IPs, including a campus prefix associated with the dataset authors.
- One shared-IP event should be reviewed with context; it is not, on its own, a confirmed breach.

If this were a host I operated I would: turn off password authentication and require keys; disable `root` login; restrict SSH to an allow-list of jump hosts or a VPN; run fail2ban or an equivalent against the brute-force rule in [`../detections/ssh_bruteforce_failed_password.yml`](../detections/ssh_bruteforce_failed_password.yml); explain or close ports 447 and 902; and keep a detection for sprays and for “`root` failure then a different user succeeds.”

## Outputs

| File | Contents |
|---|---|
| [`outputs/summary.json`](outputs/summary.json) | Counts, window, and assumptions |
| [`outputs/top_failed_ips.txt`](outputs/top_failed_ips.txt) | Top 25 sources |
| [`outputs/top_failed_users.txt`](outputs/top_failed_users.txt) | Top 25 guessed usernames |
| [`outputs/top_invalid_users.txt`](outputs/top_invalid_users.txt) | Top invalid usernames |
| [`outputs/accepted_logins.txt`](outputs/accepted_logins.txt) | All 182 accepted logins |
| [`outputs/success_after_failures.txt`](outputs/success_after_failures.txt) | Successes that had any prior failure from the same IP |
| [`outputs/cross_user_success_after_fail.txt`](outputs/cross_user_success_after_fail.txt) | The one lead where the last failed user differs |
| [`outputs/spray_candidates.txt`](outputs/spray_candidates.txt) | Sources with ≥ 20 usernames and ≥ 20 failures |
| [`outputs/daily_failures.txt`](outputs/daily_failures.txt) | Failures by day |
| [`outputs/hourly_profile.txt`](outputs/hourly_profile.txt) | Failures and accepts by hour |
| [`outputs/sshd_listen.txt`](outputs/sshd_listen.txt) | Listener lines after the December restart |
