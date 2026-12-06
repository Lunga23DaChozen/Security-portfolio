# Risk register — Aether Design

**Document type:** first-pass risk register, to accompany the ISO/IEC 27001:2022 gap assessment.
**Date:** 6 December 2026 (Africa/Johannesburg, UTC+2).
**Owner of every risk:** the studio owner, Lunga Dlamini (sole proprietor).
**Status:** draft for adoption. Scores use only facts that are known, or a cautious assumption where a control is unconfirmed.

This is not a full ISO 27005 assessment. It is a short register a one-person studio can keep up to date.

## Scoring

Likelihood and impact are each scored from 1 to 5. The score is likelihood × impact (1 to 25).

| Score | Likelihood | Impact |
|---:|---|---|
| 1 | Rare | Negligible — inconvenience only |
| 2 | Unlikely | Minor — limited rework or a small privacy lapse with no sensitive data |
| 3 | Possible | Moderate — noticeable downtime, a POPIA transparency failure, or loss of some work |
| 4 | Likely | Major — site or mailbox taken over, loss of the work device, or a reportable personal-information incident |
| 5 | Almost certain | Severe — lasting loss of the business, or serious harm to a client or enquiry |

| Band | Score | Meaning |
|---|---:|---|
| Low | 1 to 6 | Accept or handle with routine hygiene |
| Medium | 7 to 12 | Treat in the 30- or 60-day plan |
| High | 13 to 25 | Treat first |

Where MFA, backups or disk encryption are unconfirmed, the register does not assume they are in place.

## Risks

### R-01 Cloud administrator account takeover

| | |
|---|---|
| Description | A weak, reused or phished password on Gmail, Netlify (either of the two accounts), GitHub, Buffer, Canva, Fiverr or the Google account that owns Analytics lets someone take over a site, the mailbox, or social channels. The owner is the only administrator, so one account can be enough. |
| Related controls | A.5.15, A.5.17, A.5.23, A.8.2, A.8.5 |
| Likelihood | 4 — possible to likely, until MFA and password practice are confirmed |
| Impact | 4 — loss or defacement of the public sites, access to quote enquiries, or hijacked social accounts |
| Score | **16 (High)** |
| Treatment | Confirm MFA on every account listed in the inventory; use a password manager and unique passwords; turn on account-recovery alerts; keep a written recovery path that does not live only on the work PC. See `policies/access-control-and-mfa.md`. |
| Residual risk | Low, if MFA is on and passwords are unique; otherwise the score stays High. **To confirm with owner.** |

### R-02 Quote form personal information processed without a POPIA notice

| | |
|---|---|
| Description | The `/quote` form collects name, email, WhatsApp number, business name, industry, website, project needs and budget. None of the main pages mentions privacy or POPIA (site audit F-04). Visitors are not told who is responsible, why the information is collected, that Netlify and Google may process it outside South Africa, or how to exercise their rights. Google Analytics 4 also collects visitor data on every page. |
| Related controls | A.5.31, A.5.34, A.8.26 |
| Likelihood | 4 — the form and Analytics are live |
| Impact | 3 — a transparency and operator-disclosure gap; enquiry volume is still that of a small studio, and no special personal information is asked for |
| Score | **12 (Medium, treat in the first 30 days)** |
| Treatment | Publish the draft notice in `policies/popia-privacy-notice-quote-form.md` next to the submit button, add a `/privacy` page, and state how long enquiries are kept. Review Analytics retention settings. |
| Residual risk | Low, once the notice is live and retention is defined. |

### R-03 Unconfirmed backups and untested restore

| | |
|---|---|
| Description | The marketing site and media host can be redeployed from whatever copy of the source still exists, and Netlify keeps deploy history, but there is no confirmed, tested backup of site source, Canva and brand files, or enquiry records held in email or Netlify Forms. A deleted account, a overwritten repo, or a lost PC could take irreplaceable work with it. |
| Related controls | A.5.30, A.8.13, A.8.14 |
| Likelihood | 3 — loss events are uncommon, but a single-person, single-device setup has little spare capacity |
| Impact | 4 — rebuild cost, lost enquiries, or lost client delivery files |
| Score | **12 (Medium, treat as soon as the current backup state is confirmed)** |
| Treatment | Confirm what is already backed up. Then follow `policies/backup-and-recovery.md`: at least one offline or separate-account copy of source and brand files, an export path for enquiries, and one scheduled restore test. |
| Residual risk | Low after a successful restore test; otherwise the score stands. **To confirm with owner.** |

### R-04 Loss or compromise of the work PC

| | |
|---|---|
| Description | Business email, design files, saved browser sessions and possibly client material live on a personal computer. Disk encryption, screen lock, malware protection and update hygiene are unconfirmed. Theft, a shared-family login, or malware could expose that material. |
| Related controls | A.7.9, A.8.1, A.8.7, A.8.24 |
| Likelihood | 3 — device theft and malware are ordinary risks; a cautious score until the endpoint is confirmed |
| Impact | 4 — access to mail, files and logged-in cloud sessions |
| Score | **12 (Medium, confirm in the first 30 days)** |
| Treatment | Confirm full-disk encryption, an automatic screen lock, OS updates and a reputable malware tool. Avoid business work on a shared profile. See `policies/acceptable-use.md` and `policies/access-control-and-mfa.md`. |
| Residual risk | Low if encryption and lock screen are on; Medium if they are not. **To confirm with owner.** |

### R-05 No written incident response, including POPIA notification

| | |
|---|---|
| Description | If a mailbox, Netlify account or device were compromised, there is no written plan for containment, evidence, client communication, or notification to the Information Regulator when personal information may have been accessed. Time would be lost deciding what to do. |
| Related controls | A.5.5, A.5.24, A.5.25, A.5.26, A.5.28, A.6.8 |
| Likelihood | 3 — the plan is missing; an incident itself is only possible, not likely, in any given month |
| Impact | 3 — a missed or late notification, or a slower recovery, would make a moderate incident worse |
| Score | **9 (Medium)** |
| Treatment | Adopt `policies/incident-response.md`. Keep a short list of authority and supplier contacts (Information Regulator, Netlify, Google, GitHub) without storing secrets in the public documents. |
| Residual risk | Low once the plan is adopted and the owner has read it through once. |

### R-06 Informal transfer of client or enquiry information

| | |
|---|---|
| Description | Conversations and files may move over WhatsApp, Fiverr or personal mail as well as the business mailbox. There is no written rule for what may be sent, or for when a confidential channel is required. A wrong recipient or a personal-device backup could spread client material. |
| Related controls | A.5.14, A.6.6, A.8.12 |
| Likelihood | 3 — informal channels are already part of how a small studio finds and talks to clients |
| Impact | 3 — exposure of a client's site files or an enquiry's contact details |
| Score | **9 (Medium)** |
| Treatment | Prefer the business mailbox for records. Do not send passwords or admin invites over WhatsApp. Put a short confidentiality clause in client terms. **To confirm with owner** whether such terms already exist. |
| Residual risk | Low if the transfer rules and a confidentiality clause are in use. |

### R-07 Third-party and cross-border processing

| | |
|---|---|
| Description | Quote submissions are accepted by Netlify Forms. Site analytics and fonts are served by Google. Mail is on Gmail. These operators are outside South Africa. There is no supplier list, no recorded decision about what personal information each one holds, and the privacy notice does not yet mention the transfers. A supplier outage or a change of terms could also affect availability. |
| Related controls | A.5.19, A.5.20, A.5.23, A.5.31, A.5.34 |
| Likelihood | 3 — the transfers already happen on every enquiry and many visits |
| Impact | 3 — mainly a POPIA operator and transfer gap at current volumes; a long Netlify or Google outage would also pause the site or mail |
| Score | **9 (Medium)** |
| Treatment | Keep a supplier register (see `policies/supplier-third-party-security.md`). Disclose Netlify and Google in the privacy notice. Review Analytics settings. Consider self-hosting fonts, as the site audit already recommended. |
| Residual risk | Low after disclosure and a yearly supplier review. |

### R-08 Single-person dependency and no segregation of duties

| | |
|---|---|
| Description | The same person designs, deploys, administers accounts and approves changes. A mistake can go straight to production. Illness, a locked-out account, or loss of the only device can stop the studio. This is inherent in a sole proprietorship, not a failure of effort. |
| Related controls | A.5.3, A.5.29, A.5.30, A.8.32 |
| Likelihood | 3 — small mistakes are possible; a long lock-out is less frequent but realistic |
| Impact | 3 — downtime or a bad deploy; the December 2026 header change showed that testing first reduces this impact |
| Score | **9 (Medium)** |
| Treatment | Document the limitation in the information security policy. Use a deploy checklist, test before production, keep rollback notes, and store account-recovery material off the only work PC. Do not pretend duties are segregated. |
| Residual risk | Medium. A one-person studio accepts this residual risk; compensating controls reduce it but cannot remove it. |

### R-09 Physical theft, power cuts and an unconfirmed home setup

| | |
|---|---|
| Description | Work is done from a home setting in Durban. Laptop theft, another person using the device, and load shedding are more realistic than a break-in at a corporate server room. Router defaults, a locked work area, UPS or a mobile hotspot, and insurance are unconfirmed. |
| Related controls | A.7.1, A.7.5, A.7.9, A.7.11, A.6.7 |
| Likelihood | 3 — theft and load shedding are ordinary local conditions |
| Impact | 3 — lost device (amplified if R-04 is open) or hours of downtime |
| Score | **9 (Medium)** |
| Treatment | Lock the device when unattended; do not leave it on display in a vehicle. Confirm router hardening and a load-shedding work option. Consider device insurance. **To confirm with owner.** |
| Residual risk | Low to Medium, depending on encryption, physical care and a power plan. |

### R-10 Accidental publication of secrets or client material

| | |
|---|---|
| Description | The studio publishes public GitHub work and a marketing site. A credential, a client name that should stay private, an internal path, or a live contact address can slip into a repository or into page source. The contact mailbox is already in the HTML (site audit F-06), which is a trade-off for a public business address, and an unused Formspree placeholder is still in the contact page. |
| Related controls | A.5.33, A.8.4, A.8.12, A.8.32 |
| Likelihood | 2 — public repos are already reviewed before they go out, but the risk never falls to zero |
| Impact | 3 — leaked credentials would raise this impact to 4; a published personal address mainly increases spam |
| Score | **6 (Low)** |
| Treatment | Keep the pre-publish scrub: no secrets, no private contact details in public repos, no client names without permission. Remove the inert Formspree placeholder. Prefer the quote form over a raw mailbox attribute where that is practical. |
| Residual risk | Low. |

### R-11 Lab tools and business files on the same computer

| | |
|---|---|
| Description | Security study includes lab virtual machines on the same PC used for studio work. If a lab image, downloaded sample or tool is treated carelessly, it could interfere with the work profile, or business files could be copied into a lab snapshot. |
| Related controls | A.8.18, A.8.19, A.8.22, A.8.31 |
| Likelihood | 2 — the risk is real only if isolation is weak; current isolation is unconfirmed |
| Impact | 3 — malware in the work profile, or client files captured in a lab disk |
| Score | **6 (Low, confirm rather than ignore)** |
| Treatment | Keep lab virtual machines on a host-only or isolated network, with their own folders, and never copy client or enquiry data into a lab. **To confirm with owner.** |
| Residual risk | Low if isolation is in place. |

### R-12 Remaining gap in website hardening (collection demos and visitor privacy)

| | |
|---|---|
| Description | Main-page security headers are now strong (Observatory A+). Sixteen collection demo pages still have no Content-Security-Policy. Google Fonts and Analytics still send visitor data to Google, which the privacy notice does not yet explain. These are leftover items from the site audit, not new technical crises. |
| Related controls | A.8.8, A.8.26, A.8.29, A.5.34 |
| Likelihood | 2 — exploitation of a demo page is unlikely; the Analytics collection is already happening |
| Impact | 2 — defence-in-depth and privacy transparency, not a known active flaw |
| Score | **4 (Low)** |
| Treatment | Extend CSP with Report-Only first; self-host fonts; describe Analytics in the privacy notice; re-check headers after each deploy. |
| Residual risk | Low. |

## Summary table

| ID | Risk | L | I | Score | Band | Treatment owner | Residual |
|---|---|---:|---:|---:|---|---|---|
| R-01 | Cloud administrator account takeover | 4 | 4 | 16 | High | Studio owner | Low if MFA confirmed; else High |
| R-02 | Quote form without a POPIA notice | 4 | 3 | 12 | Medium | Studio owner | Low after publication |
| R-03 | Unconfirmed backups and restore | 3 | 4 | 12 | Medium | Studio owner | Low after a restore test |
| R-04 | Loss or compromise of the work PC | 3 | 4 | 12 | Medium | Studio owner | Low if the disk is encrypted |
| R-05 | No written incident response | 3 | 3 | 9 | Medium | Studio owner | Low once the plan is adopted |
| R-06 | Informal transfer of client or enquiry data | 3 | 3 | 9 | Medium | Studio owner | Low with written rules |
| R-07 | Third-party and cross-border processing | 3 | 3 | 9 | Medium | Studio owner | Low after notice and a register |
| R-08 | Single-person dependency | 3 | 3 | 9 | Medium | Studio owner | Medium (accepted, with compensations) |
| R-09 | Theft, power cuts, unconfirmed home setup | 3 | 3 | 9 | Medium | Studio owner | Low to Medium |
| R-10 | Accidental publication of secrets or client material | 2 | 3 | 6 | Low | Studio owner | Low |
| R-11 | Lab tools and business files on the same PC | 2 | 3 | 6 | Low | Studio owner | Low if isolated |
| R-12 | Remaining website hardening and analytics disclosure | 2 | 2 | 4 | Low | Studio owner | Low |

## Review

Re-score R-01, R-03, R-04, R-09 and R-11 as soon as the owner answers the confirmation questions in the README. Review the whole register when a policy is adopted, after any incident, and at least every 90 days.
