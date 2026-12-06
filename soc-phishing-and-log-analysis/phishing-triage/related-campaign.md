# Related campaign: same Standard Bank template, 5 May 2022

A second message in the same 2022 Nazario mailbox uses the same plain-text body as PHISH-2022-0420, down to the “Dear User” greeting, the payment / e-statement wording, and the copied legal footer. It is treated as the same campaign with rotated infrastructure, not as a separate investigation.

The redacted excerpt is in [`related-sample-redacted-defanged.eml`](related-sample-redacted-defanged.eml).

| Field | 20 April 2022 (primary) | 5 May 2022 (related) |
|---|---|---|
| Subject | Payment confirmation_2022-04-20 | Payment Notification_2022-05-05 |
| From | `noreply@standardbank[.]co[.]za` | `Standard Bank <noreply@standardbank[.]co[.]za>` |
| SPF | softfail | softfail |
| DKIM | none | none |
| DMARC | fail, policy=none | fail, policy=none |
| Relay | `tewhsrv01.threadses[.]com` (74[.]63[.]253[.]70) | `safex[.]az` (178[.]128[.]202[.]108) |
| Authenticated sender on the relay | `nagios` | `support` |
| Origin client | 46[.]183[.]219[.]222 | 46[.]183[.]219[.]222 |
| Call-to-action | `hxxps://pcinfoweb[.]com/-/timex9/timex9` | `hxxp://medequipargos[.]com/fixture/edge` |

The origin client IP is the same in both messages. That is the strongest cluster key, together with the identical template. The operators changed the relay, the authenticated role account, the subject date-stamp, and the landing host, which is typical of a small credential-harvesting wave trying to outrun blocks.

`safex[.]az` is not a Standard Bank mail host. I did not visit `medequipargos[.]com`. The host name and the path `/fixture/edge` have no banking meaning.
