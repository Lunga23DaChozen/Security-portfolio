# Detection rules

Three Sigma-style rules derived from this investigation. They are written so a SIEM or email-security tool can adopt them; some thresholds have to be applied in the backend, and that is noted in each file.

| Rule | File | What it catches in this investigation |
|---|---|---|
| SSH password guessing from one source | [`ssh_bruteforce_failed_password.yml`](ssh_bruteforce_failed_password.yml) | 23 source IPs with at least 1,000 expanded failed-password events, including 86,294 from 59[.]63[.]188[.]30 against `root` |
| SSH password spray | [`ssh_password_spray.yml`](ssh_password_spray.yml) | Sources such as 115[.]71[.]16[.]143 (212 usernames) and the pair 183[.]62[.]140[.]253 / 139[.]219[.]191[.]138 (51 usernames and 10,852 failures each) |
| Brand spoof with failed authentication and a mismatched link | [`email_auth_fail_link_domain_mismatch.yml`](email_auth_fail_link_domain_mismatch.yml) | The Standard Bank lures: DMARC fail, SPF softfail, call-to-action on an unrelated domain |

## Why the SSH rules mention syslog repeats

A first pass that grepped only `Failed password for` under-counted the attack. rsyslog had compressed bursts into `message repeated N times`. Expanding N added 184,011 failures and moved the noisiest source from a mid-table position to 86,294 events. Any production rule should expand those lines or it will miss the worst of a password-guessing wave.

## Tuning notes

- The brute-force threshold (20 failures in 10 minutes) would have fired often on this internet-facing lab host. That is expected. In production, pair it with fail2ban or an equivalent block, and with an allow-list for known jump hosts.
- The spray rule looks at distinct usernames, not volume alone, so a single-account brute force is left to the first rule.
- The email rule will also match some forwarded mail. Use the brand list and the link-domain check to keep it tight, and treat a DMARC `policy=none` result as a delivery risk, not as a clean bill of health.
