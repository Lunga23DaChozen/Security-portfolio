# Analyst ticket: Standard Bank payment-confirmation lure

| Field | Value |
|---|---|
| Ticket | PHISH-2022-0420 |
| Analyst | Lunga Dlamini |
| Analysis date | 6 December 2026, Africa/Johannesburg |
| Source message date | 20 April 2022, 18:18 +0300 (header) |
| Delivered | 25 April 2022, 10:50 UTC |
| Dataset | José Nazario Phishing Corpus, 2022 mailbox |
| Verdict | **Malicious — confirmed phishing / credential harvesting** |
| Severity | High |
| Disposition | Do not deliver. Quarantine related mail. Do not visit the call-to-action URL. |

This is a practice investigation of a public, licensed phishing sample. It is not a ticket from a live mailbox I operate. The published excerpt is redacted and defanged in [`sample-redacted-defanged.eml`](sample-redacted-defanged.eml). Do not reconstruct or visit the live destination.

## 1. Summary

A message claims to be a Standard Bank payment confirmation and e-statement. The From address is `noreply@standardbank[.]co[.]za`. The receiving gateway recorded **SPF softfail**, **DKIM none** and **DMARC fail** (policy none). The HTML “Sign in Now” control does not go to Standard Bank. It goes to `hxxps://pcinfoweb[.]com/-/timex9/timex9`. Brand images are hotlinked from the real Standard Bank site to make the page look genuine. The same template reappeared 15 days later from different infrastructure, with the call-to-action moved to `hxxp://medequipargos[.]com/fixture/edge` (see [related campaign](related-campaign.md)).

## 2. Header analysis

### Authentication results

Recorded by `imf26.b.hostedemail[.]com`:

| Check | Result | Detail |
|---|---|---|
| SPF | **softfail** | 74[.]63[.]253[.]70 “is neither permitted nor denied by domain of noreply@standardbank[.]co[.]za” |
| DKIM | **none** | No DKIM signature on the message |
| DMARC | **fail** | Reason: “No valid SPF, No valid DKIM”; `header.from=standardbank[.]co[.]za`; **policy=none** |

SPF was not a hard fail: the sending IP was outside the bank’s permit list but also not explicitly `-all`. DMARC still failed because there was no aligned SPF pass and no DKIM. Because the published policy was `none`, the failure was advisory only and the message was delivered. The gateway did tag it as spam (`X-Spam-Status: Yes, score=36.30`).

Return-Path and the From address both use `noreply@standardbank[.]co[.]za`, so this is a direct domain spoof, not a look-alike typo domain in the envelope.

### Received hops

Working from the first-added hop (closest to the origin) to the final hop:

1. An unknown client **46[.]183[.]219[.]222** authenticated to `tewhsrv01.threadses[.]com` as **`nagios`** (ESMTPSA) on 20 April 2022, 09:25 -0500 (CDT).
2. `tewhsrv01.threadses[.]com` (**74[.]63[.]253[.]70**) handed the message to the recipient’s Postfix gateway, `imf26.b.hostedemail[.]com`, on **25 April 2022, 10:50 UTC** — five days after the Date header and the origin hop.

`threadses[.]com` is not a Standard Bank mail host. A role account named `nagios` authenticating from an unknown client IP is consistent with a compromised or abused third-party MTA, not with a bank mail platform. There is no Message-ID header.

### Other header indicators

- The Date header is in **+0300**, which is not South Africa Standard Time (UTC+2), the timezone of the brand being spoofed.
- The five-day gap between the origin hop and final delivery is unusual for a genuine bank notice and may indicate a queue on the abused relay, or a backdated Date header.
- No Reply-To or Sender header is present.

## 3. Content red flags

- Generic greeting: “Dear User”, not a named account holder.
- Urgency and a financial hook: “A payment has been made to your account. Please Sign in Now.”
- The visible footer copies formal Standard Bank legal wording, a fraud-line request, and a note that the bank will never ask customers to update confidential information — the same text that a genuine statement might carry. The lure borrows trust from a real template.
- The HTML uses official Standard Bank logo and campaign image URLs (hotlinked from `standardbank[.]co[.]za`) while the sign-in control points at `pcinfoweb[.]com`. Users who only glance at image hosts, or at the From address, can miss this.
- The path `/-/timex9/timex9` has no banking meaning. The registered domain `pcinfoweb[.]com` has no organisational relationship to Standard Bank (it does not use a `standardbank`, `sb`, or `co[.]za` bank pattern).
- An unrelated `email[.]mweb[.]co[.]za/zimbra/#` href is also present in the HTML, which is not a Standard Bank property.

I did not visit any URL in the message. The destinations above are taken from the raw MIME and then defanged.

## 4. Indicators of compromise (defanged)

| Type | Indicator | Role |
|---|---|---|
| Email | `noreply@standardbank[.]co[.]za` | Spoofed From / Return-Path |
| Domain | `pcinfoweb[.]com` | Credential-harvest landing host (primary) |
| URL | `hxxps://pcinfoweb[.]com/-/timex9/timex9` | Sign-in call-to-action |
| Domain | `threadses[.]com` / host `tewhsrv01.threadses[.]com` | Sending relay |
| IPv4 | 74[.]63[.]253[.]70 | Relay IP (SPF softfail) |
| IPv4 | 46[.]183[.]219[.]222 | Client that authenticated as `nagios` |
| Account | `nagios` on the relay | Authenticated sender on the abused MTA |
| Subject | `Payment confirmation_2022-04-20` | Lure subject pattern |
| Related | `hxxp://medequipargos[.]com/fixture/edge` | Call-to-action on the 5 May follow-up |
| Related | `safex[.]az` / 178[.]128[.]202[.]108 | Relay for the 5 May follow-up |

## 5. Recommended response

1. Keep the message out of the inbox. The spam score already flagged it; a transport rule should quarantine on DMARC fail plus a watched brand in `header.from`.
2. Block or warn on the call-to-action hosts `pcinfoweb[.]com` and `medequipargos[.]com` at the web proxy and in email URL rewriting. Do not fetch the URLs “to check”.
3. Hunt the mailbox (and related unsent-corpus or journal mail, in a live SOC) for the same subject pattern, the same hotlinked Standard Bank image paths, and the same landing-path shape (`/timex9/`, `/fixture/edge`).
4. Add or tighten detections in [`../detections/email_auth_fail_link_domain_mismatch.yml`](../detections/email_auth_fail_link_domain_mismatch.yml).
5. If this had arrived in a company mailbox: reset credentials only if a user clicked or submitted a form; warn that recipients should report messages like this to the bank through its official channels, not by using contacts inside the lure.
6. A longer-term control is a DMARC policy of `quarantine` or `reject` on the brand domain. `policy=none` is why a DMARC fail still landed.

## 6. MITRE ATT&CK

| ID | Technique | Evidence |
|---|---|---|
| T1566.002 | Phishing: Spearphishing Link | HTML sign-in control to an unrelated host |
| T1598.003 | Phishing for Information: Spearphishing Link | Payment / e-statement pretext asking the user to sign in |
| T1036.005 | Masquerading: Match Legitimate Name or Location | Spoofed `standardbank[.]co[.]za` From address and hotlinked official images |
| T1586.002 | Compromise Accounts: Email Accounts | Message submitted through `threadses[.]com` as authenticated user `nagios` (likely an abused mailbox or MTA, not proven here) |
