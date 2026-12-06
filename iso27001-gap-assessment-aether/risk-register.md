# Risk register — Aether Design

**Document type:** first-pass risk register, to accompany the ISO/IEC 27001:2022 gap assessment.
**Date:** 6 December 2026 (Africa/Johannesburg, UTC+2), updated the same evening after an owner confirmation pass.
**Owner of every risk:** the studio owner, Lunga Dlamini (sole proprietor).
**Status:** draft for adoption. Scores reflect confirmed operational facts where they are known. Remaining unconfirmed items are listed in the README.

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

## Risks

### R-01 Remaining cloud-account risk after MFA

| | |
|---|---|
| Description | MFA is in place on the studio's cloud accounts, which substantially reduces the chance that a stolen password alone can take over a site, the mailbox, or a social channel. The remaining work is credential hygiene: adopting a password manager with unique passwords (in progress), plus a recorded recovery path that does not live only on the work device. The owner is the only administrator, so a successful compromise of one account would still matter. |
| Related controls | A.5.15, A.5.17, A.5.23, A.8.2, A.8.5 |
| Likelihood | 2 — unlikely for a full takeover while MFA is on; residual risk remains until unique passwords are in place |
| Impact | 4 — loss or defacement of the public sites, access to quote enquiries, or hijacked social accounts, if an account were taken over |
| Score | **8 (Medium)** |
| Treatment | Credential hygiene: adopting a password manager with unique passwords (in progress). Keep MFA enabled, turn on account-recovery alerts, and keep a written recovery path off the main work device. See `policies/access-control-and-mfa.md`. |
| Residual risk | Low, once unique passwords are in place and recovery material is stored separately. Medium until then. |

### R-02 Quote form personal information processed without a POPIA notice

| | |
|---|---|
| Description | The `/quote` form collects name, email, WhatsApp number, business name, industry, website, project needs and budget. Submissions are delivered to the business mailbox. None of the main pages mentions privacy or POPIA (site audit F-04), and a retention period for enquiry mail has not yet been defined. Visitors are not told who is responsible, why the information is collected, that Netlify and Google may process it outside South Africa, or how to exercise their rights. Google Analytics 4 also collects visitor data on every page. |
| Related controls | A.5.31, A.5.33, A.5.34, A.8.10, A.8.26 |
| Likelihood | 4 — the form and Analytics are live, and enquiry mail is already being received |
| Impact | 3 — a transparency, retention and operator-disclosure gap; enquiry volume is still that of a small studio, and no special personal information is asked for |
| Score | **12 (Medium, treat in the first 30 days)** |
| Treatment | Publish the draft notice in `policies/popia-privacy-notice-quote-form.md` next to the submit button, add a `/privacy` page, and define a retention period for enquiry mail in the business mailbox. Review Analytics retention settings (still to confirm). |
| Residual risk | Low, once the notice is live and retention is defined. |

### R-03 Untested restore

| | |
|---|---|
| Description | Backups of studio material are in place. A restore has not yet been tested. Until that test is done, it is not certain that site source, brand files or enquiry records can be recovered under pressure. Platform deploy history is a useful secondary copy, not a complete substitute. |
| Related controls | A.5.30, A.8.13, A.8.14 |
| Likelihood | 3 — a loss event is uncommon, but an untested restore may fail when it is first needed |
| Impact | 3 — delays and rework; complete loss is less likely now that backups exist, but is not yet disproven |
| Score | **9 (Medium)** |
| Treatment | Identified, remediation in progress — run one restore test in the first 30 days, record the date and the result, and adopt `policies/backup-and-recovery.md`. |
| Residual risk | Low after a successful restore test. |

### R-04 Loss or compromise of the work device

| | |
|---|---|
| Description | Business email, design files and saved sessions live on a personal computer. An automatic screen lock is in use. Full-disk encryption: enabling it (in progress). Endpoint protection and automatic updates: finishing the remaining setup (in progress). Theft or malware could still expose material until those items are finished. |
| Related controls | A.7.9, A.8.1, A.8.7, A.8.24 |
| Likelihood | 3 — device theft and malware are ordinary risks |
| Impact | 4 — access to mail, files and possibly logged-in sessions, until full-disk encryption is enabled |
| Score | **12 (Medium, treat in the first 30 days)** |
| Treatment | Identified, remediation in progress — enable full-disk encryption (BitLocker), finish malware protection and automatic updates, and keep the screen lock enabled. See `policies/acceptable-use.md` and `policies/access-control-and-mfa.md`. |
| Residual risk | Low once full-disk encryption is on and endpoint protection is finished. |

### R-05 No written incident response, including POPIA notification

| | |
|---|---|
| Description | If a mailbox, hosting account or device were compromised, there is no written plan for containment, evidence, client communication, or notification to the Information Regulator when personal information may have been accessed. Time would be lost deciding what to do. |
| Related controls | A.5.5, A.5.24, A.5.25, A.5.26, A.5.28, A.6.8 |
| Likelihood | 3 — the plan is missing; an incident itself is only possible, not likely, in any given month |
| Impact | 3 — a missed or late notification, or a slower recovery, would make a moderate incident worse |
| Score | **9 (Medium)** |
| Treatment | Adopt `policies/incident-response.md`. Keep a short list of authority and supplier contacts (Information Regulator, Netlify, Google, GitHub) without storing secrets in the public documents. |
| Residual risk | Low once the plan is adopted and the owner has read it through once. |

### R-06 Informal transfer of client or enquiry information, and no written client terms

| | |
|---|---|
| Description | Conversations and files may move over informal channels as well as the business mailbox. There is no written rule for what may be sent, and no written client contract or confidentiality clause. A wrong recipient, or a loose handover of client material, would be harder to handle. |
| Related controls | A.5.14, A.5.31, A.6.6, A.8.12 |
| Likelihood | 3 — informal channels are already part of how a small studio finds and talks to clients |
| Impact | 3 — exposure of a client's site files or an enquiry's contact details, or a dispute without agreed terms |
| Score | **9 (Medium)** |
| Treatment | Identified, remediation in progress — prefer the business mailbox for records; do not send credentials over informal chat; adopt `policies/client-agreement-confidentiality-template.md` on new projects. |
| Residual risk | Low if the transfer rules and the confidentiality template are in use. |

### R-07 Third-party and cross-border processing

| | |
|---|---|
| Description | Quote submissions are accepted by Netlify and delivered to the business mailbox. Site analytics and fonts are served by Google. These operators are outside South Africa. There is no formal supplier list, and the privacy notice does not yet mention the transfers or the mailbox data flow. A supplier outage or a change of terms could also affect availability. |
| Related controls | A.5.19, A.5.20, A.5.23, A.5.31, A.5.34 |
| Likelihood | 3 — the transfers already happen on every enquiry and many visits |
| Impact | 3 — mainly a POPIA operator and transfer gap at current volumes; a long Netlify or Google outage would also pause the site or mail |
| Score | **9 (Medium)** |
| Treatment | Keep a supplier register (see `policies/supplier-third-party-security.md`). Disclose Netlify and Google, including the business mailbox, in the privacy notice. Review Analytics settings (still to confirm). Consider self-hosting fonts, as the site audit already recommended. |
| Residual risk | Low after disclosure and a yearly supplier review. |

### R-08 Single-person dependency and no segregation of duties

| | |
|---|---|
| Description | The same person designs, deploys, administers accounts and approves changes. A mistake can go straight to production. Illness, a locked-out account, or loss of the only device can stop the studio. This is inherent in a sole proprietorship, not a failure of effort. MFA is now in place as a compensating control. |
| Related controls | A.5.3, A.5.29, A.5.30, A.8.32 |
| Likelihood | 3 — small mistakes are possible; a long lock-out is less frequent but realistic |
| Impact | 3 — downtime or a bad deploy; the December 2026 header change showed that testing first reduces this impact |
| Score | **9 (Medium)** |
| Treatment | Document the limitation in the information security policy. Use a deploy checklist, test before production, keep rollback notes, and store account-recovery material off the only work PC. Do not pretend duties are segregated. |
| Residual risk | Medium. A one-person studio accepts this residual risk; compensating controls reduce it but cannot remove it. |

### R-09 Physical theft, power cuts and remaining home-setup questions

| | |
|---|---|
| Description | Work is done from a home setting in Durban. An automatic screen lock is in use, and full-disk encryption is being enabled (in progress). During utility disruption, work pauses by design; residual availability risk is accepted for now, and a low-cost UPS is recommended. Home-network hardening and insurance are still to confirm with the owner. |
| Related controls | A.7.1, A.7.5, A.7.9, A.7.11, A.6.7 |
| Likelihood | 3 — theft and load shedding are ordinary local conditions |
| Impact | 3 — a lost device (this impact falls once encryption is on) or hours of downtime, which is currently accepted |
| Score | **9 (Medium)** |
| Treatment | Keep the device locked and out of sight in a vehicle. Complete full-disk encryption. Consider a low-cost UPS as a recommended improvement. Confirm home-network hardening and insurance (still open). |
| Residual risk | Low to Medium, falling as encryption is completed. Availability risk during utility disruption is accepted until a UPS is added. |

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
| Description | Security study includes lab virtual machines on the same PC used for studio work. If a lab image, downloaded sample or tool is treated carelessly, it could interfere with the work profile, or business files could be copied into a lab snapshot. Current isolation is still to confirm with the owner. |
| Related controls | A.8.18, A.8.19, A.8.22, A.8.31 |
| Likelihood | 2 — the risk is real only if isolation is weak; current isolation is unconfirmed |
| Impact | 3 — malware in the work profile, or client files captured in a lab disk |
| Score | **6 (Low, confirm rather than ignore)** |
| Treatment | Keep lab virtual machines on an isolated or host-only network, with their own folders, and never copy client or enquiry data into a lab. **To confirm with owner.** |
| Residual risk | Low if isolation is in place. |

### R-12 Remaining website hardening and analytics disclosure

| | |
|---|---|
| Description | Main-page security headers are now strong (Observatory A+). Sixteen collection demo pages still have no Content-Security-Policy. Google Fonts and Analytics still send visitor data to Google, which the privacy notice does not yet explain. These are leftover items from the site audit, not new technical crises. |
| Related controls | A.8.8, A.8.26, A.8.29, A.5.34 |
| Likelihood | 2 — exploitation of a demo page is unlikely; the Analytics collection is already happening |
| Impact | 2 — defence-in-depth and privacy transparency, not a known active flaw |
| Score | **4 (Low)** |
| Treatment | Extend CSP with Report-Only first; self-host fonts; describe Analytics in the privacy notice; re-check headers after each deploy. Analytics retention settings are still to confirm. |
| Residual risk | Low. |

## Summary table

| ID | Risk | L | I | Score | Band | Treatment owner | Residual |
|---|---|---:|---:|---:|---|---|---|
| R-02 | Quote form without a POPIA notice; enquiry-mail retention undefined | 4 | 3 | 12 | Medium | Studio owner | Low after publication and a retention rule |
| R-04 | Loss or compromise of the work device (encryption in progress) | 3 | 4 | 12 | Medium | Studio owner | Low once encryption and endpoint protection are finished |
| R-03 | Untested restore | 3 | 3 | 9 | Medium | Studio owner | Low after a restore test |
| R-05 | No written incident response | 3 | 3 | 9 | Medium | Studio owner | Low once the plan is adopted |
| R-06 | Informal transfer, and no written client terms | 3 | 3 | 9 | Medium | Studio owner | Low with written rules and the template |
| R-07 | Third-party and cross-border processing | 3 | 3 | 9 | Medium | Studio owner | Low after notice and a register |
| R-08 | Single-person dependency | 3 | 3 | 9 | Medium | Studio owner | Medium (accepted, with compensations) |
| R-09 | Theft, power cuts, remaining home-setup questions | 3 | 3 | 9 | Medium | Studio owner | Low to Medium; availability risk accepted for now |
| R-01 | Remaining cloud-account risk after MFA | 2 | 4 | 8 | Medium | Studio owner | Low once unique passwords are in place |
| R-10 | Accidental publication of secrets or client material | 2 | 3 | 6 | Low | Studio owner | Low |
| R-11 | Lab tools and business files on the same PC | 2 | 3 | 6 | Low | Studio owner | Low if isolated |
| R-12 | Remaining website hardening and analytics disclosure | 2 | 2 | 4 | Low | Studio owner | Low |

## Review

Re-score R-09 and R-11, and the Analytics part of R-02 and R-12, when the remaining confirmation questions in the README are answered. Review the whole register when a policy is adopted, after any incident, and at least every 90 days. Re-score R-01, R-03 and R-04 as soon as the 30-day technical work is finished.
