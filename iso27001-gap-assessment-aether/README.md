# Aether Design: ISO/IEC 27001:2022 Gap Assessment

A governance review of my own studio, Aether Design, against the 93 Annex A controls in ISO/IEC 27001:2022. It is a paper and policy exercise only: no systems were scanned or tested for this project. Technical facts about the public websites come from the authorised site audit completed on 6 December 2026.

> **Status:** first-pass self-assessment, dated 6 December 2026 and **updated the same evening** (Africa/Johannesburg, UTC+2) after an owner confirmation pass. Several operational facts are now known; remaining gaps are written as identified work with a planned fix. The Statement of Applicability, risk register and policy templates are ready for the owner to review and adopt. This is not a certification audit, and Aether Design is not claiming ISO/IEC 27001 certification.

## What this is

- A Statement of Applicability covering all 93 Annex A controls, written for a one-person studio rather than a corporate IT department.
- A risk register of the main information-security and privacy risks, with treatment and residual risk.
- Short, practical policy templates, including a POPIA privacy notice draft for the quote form and a client confidentiality template.
- A 30/60/90-day roadmap so the gaps can be closed in a proportionate order.

## Context

Aether Design is a luxury web design and website care studio in Durban, South Africa, run by one person. The public sites sit on Netlify: the main marketing site (`aetherdesign-za.netlify.app`) and a media host (`aether-social-cdn.netlify.app`). The main site is static, has no server-side code of its own, and after a header fix deployed on 6 December 2026 the Mozilla Observatory grade moved from C- to A+ on the main site and from C to A+ on the media host.

Day-to-day work depends on a small set of cloud tools: Netlify (two accounts, one for the main site and one for the media host), Gmail, Google Analytics 4 and Google Tag Manager, Google Fonts, GitHub, Buffer (Instagram and TikTok), Canva, and Fiverr. Enquiries arrive through a Netlify form on `/quote` that collects name, email, WhatsApp number, business name, industry, website, project needs and budget, and are delivered to the business mailbox. There is no privacy notice on the site, and a retention period for enquiry mail has not yet been defined. That is a POPIA transparency gap, already recorded as finding F-04 in the site audit, and it remains one of the highest-priority items in this assessment.

MFA is in place on the studio's cloud accounts. An automatic screen lock is in use. Backups of studio material exist. Where a control is still being improved, the row is marked **Identified, remediation in progress** and gives the planned fix, without operational detail that would not belong in a public repository. Facts that are still unknown are marked **To confirm with owner** and are listed at the end of this README.

## Headline result

| Annex A theme | Controls | Applicable | High priority gaps | Medium | Low, adequate or not applicable | Position in brief |
|---|---:|---:|---:|---:|---:|---|
| Organisational (A.5) | 37 | 36 | 5 | 17 | 15 | Still the weakest theme, but narrower than the first draft: policies, inventory, suppliers, incident planning and the POPIA notice remain High. MFA is now a strength. Credential hygiene and a restore test are in progress. |
| People (A.6) | 8 | 4 | 0 | 2 | 6 | Four of the eight controls apply. There are no employees, so screening and related controls are out of scope. Security training is a genuine strength. A written client confidentiality clause and remote-working rules are the remaining people work. |
| Physical (A.7) | 14 | 10 | 0 | 3 | 11 | A home studio does not need a data-centre perimeter. Screen lock is in use. During utility disruption, work pauses by design (residual availability risk accepted; a low-cost UPS is recommended). A few home-setup items are still to confirm. |
| Technological (A.8) | 34 | 33 | 1 | 15 | 18 | The public sites remain in good shape after the December 2026 header and TLS review. MFA on cloud accounts is a strength. The one High technological gap is endpoint encryption, which is in progress, alongside a restore test and finishing endpoint protection. |
| **Total** | **93** | **83** | **6** | **37** | **50** | A tighter second pass: confirmed strengths are recorded, and open work is sequenced on a 30/60/90-day plan. |

Applicable counts include controls that are applied in a scaled way to a one-person, home-based studio. "Low, adequate or not applicable" groups low-priority gaps, controls already in reasonable shape, and the ten controls that do not apply today.

### Top risks

These are the highest-scoring items from [`risk-register.md`](risk-register.md), after the confirmation pass. Likelihood and impact are each scored 1 to 5.

| ID | Risk | Score | Treatment in short |
|---|---|---:|---|
| R-02 | Quote form collects personal information with no POPIA privacy notice, and enquiry-mail retention is not yet defined | 12 | Publish the privacy notice draft and a `/privacy` page, and set a retention period for enquiry mail |
| R-04 | Loss or compromise of the work device, until full-disk encryption is enabled | 12 | Enable full-disk encryption (BitLocker); a screen lock is already in use |
| R-03 | Backups exist, but a restore has not yet been tested | 9 | Run one restore test and record the result |
| R-05 | No written incident plan, including POPIA breach notification | 9 | Adopt the one-page incident response plan |
| R-06 | Informal transfer of client or enquiry data, and no written client confidentiality terms | 9 | Adopt transfer rules and the client agreement template |
| R-01 | Remaining cloud-account risk after MFA | 8 | Credential hygiene: adopting a password manager with unique passwords (in progress) |

## Skills shown

- Scoping an ISO/IEC 27001:2022 Annex A review to a sole-proprietor studio, and marking controls not applicable with a reason
- Updating a Statement of Applicability when new operational facts arrive, and lowering risk scores where a control is confirmed
- Writing a risk register with likelihood, impact, treatment and residual risk
- Mapping South Africa's POPIA to Annex A privacy and legal controls, including the enquiry data flow (form to business mailbox) and cross-border processing by cloud operators
- Turning gaps into short policy templates a small studio can actually adopt, including a client confidentiality template
- Distinguishing a technical website audit from a governance assessment
- Planning remedial work on a 30/60/90-day horizon
- Writing a public governance report without exposing exploitable operational detail

## Scope

**In scope**

- Aether Design as a one-person studio: its information, devices, accounts and ways of working
- The two Netlify sites named above, using facts already established in the December 2026 website security audit
- The tools listed under Context, and the `/quote` form
- Legal duties that clearly apply, especially POPIA

**Out of scope**

- Certification against ISO/IEC 27001, an internal audit by an independent party, or a gap assessment of any other business
- Client-owned websites
- Any new scanning, probing or testing of systems, accounts or networks
- Third-party platforms themselves (Netlify, Google and the others); only Aether's use of them is in scope

## Method

This is a document review and a control mapping, not a technical test.

1. Describe the studio and its information assets from how the business is actually run, and from the authorised website security audit of 6 December 2026.
2. Map each of the 93 Annex A:2022 controls, decide whether it applies, and record the current state.
3. Where the current state is not known, write "To confirm with owner" rather than assume a control is in place or broken.
4. After the owner answered the first confirmation questions, update the affected rows and re-score the risk register. Where a gap is being fixed, describe it as identified work with a planned fix.
5. Rate each applicable gap High, Medium or Low, in proportion to a one-person studio (not a bank or a hospital).
6. Record the main risks, then write short policy templates that would close the highest gaps if the owner adopts them.

No account was logged into for this project, no form was submitted, and no vulnerability scan was run.

## 30 / 60 / 90-day roadmap

The dates assume work continues from this update (6 December 2026). Adjust if the owner adopts the plan later.

**First 30 days — close the confirmed, practical gaps**

- Adopt a password manager and move studio accounts onto unique passwords (credential hygiene, in progress).
- Enable full-disk encryption (BitLocker) on the work PC. Keep the automatic screen lock enabled.
- Finish the remaining malware protection and automatic-update setup on studio endpoints.
- Run one restore test of backed-up studio material and record the date and the result.
- Publish a short privacy notice on the quote form and a `/privacy` page (site audit F-04; draft in [`policies/popia-privacy-notice-quote-form.md`](policies/popia-privacy-notice-quote-form.md)).
- Define a retention period for enquiry mail in the business mailbox, and write it into the privacy notice.
- Start using a simple client agreement and confidentiality template ([`policies/client-agreement-confidentiality-template.md`](policies/client-agreement-confidentiality-template.md)).
- Review and adopt the rest of the policy pack in [`policies/`](policies/), including the incident response plan, and start a one-page inventory of devices and accounts.
- Remove the inert Formspree placeholder from the contact page (site audit F-06).

**Days 31 to 60 — suppliers, privacy leftovers, and recommended improvements**

- List suppliers and the personal information each one processes; read the Netlify and Google terms that apply to form submissions, the business mailbox and analytics.
- Confirm the remaining home-network and lab-isolation questions listed at the end of this README.
- Self-host Google Fonts, as recommended in the site audit, so visitor browsers need not call Google just to load type.
- Consider a low-cost UPS as a recommended improvement. The current decision — work pauses during utility disruption — remains accepted until then.
- Add a `/.well-known/security.txt` so researchers know how to report a problem.

**Days 61 to 90 — make it repeatable**

- Extend Content-Security-Policy to the remaining collection demos, using Report-Only first (site audit recommendation).
- Write a one-page change and deploy checklist (the December header fix already showed the right habit: test, deploy, re-test, keep a rollback).
- Re-run the Mozilla Observatory and the passive header checks after each production change.
- Do a first quarterly access and supplier review, then update this Statement of Applicability.

## Lessons learned

- Confirmed facts should change the scores. Once MFA was confirmed, the cloud-account risk dropped out of the High band; the remaining work is credential hygiene, not a missing second factor.
- A strong website grade is not the same as a security programme. The December 2026 audit closed a real technical gap; this review still needs written rules for privacy, incidents, client terms and the work device.
- For a one-person studio, many Annex A controls are either not applicable or should be scaled. Marking them "N" with a reason is more honest than inventing a corporate control that does not exist.
- Segregation of duties cannot be done in the usual way when one person is the designer, operator and administrator. The answer is to write that limitation down and lean on compensating controls: MFA, a change checklist, and a password manager.
- POPIA still applies at this scale. The quote form collects personal information, submissions are delivered to the business mailbox, Netlify and Google process it outside South Africa, and Analytics and Fonts also involve visitor data. A short notice and a defined retention period are the right next steps.
- Backups that have never been restored are only a partial control. The missing step is a test, not a second lecture on why backups matter.
- During utility disruption, a clear "work pauses" decision is a valid treatment, provided the residual availability risk is accepted and a low-cost improvement (a UPS) is on the list.
- A public repository about a real business should describe gaps as work in progress with a planned fix, not as a list of exploitable specifics.

## How to read the documents

1. This README, for context, the heat map and the roadmap.
2. [`gap-assessment.md`](gap-assessment.md), the Statement of Applicability. Start with the summary counts, then the High priority rows.
3. [`risk-register.md`](risk-register.md), for how the main gaps translate into risk.
4. [`policies/`](policies/), if you want to see what a proportionate adoption pack looks like. Every file is marked as a template and has not been adopted yet.

## Layout

```
README.md              this file
gap-assessment.md      Statement of Applicability, all 93 Annex A controls
risk-register.md       risks, scores, treatment and residual risk
policies/              templates, not yet adopted
  information-security-policy.md
  acceptable-use.md
  access-control-and-mfa.md
  backup-and-recovery.md
  incident-response.md
  supplier-third-party-security.md
  popia-privacy-notice-quote-form.md
  client-agreement-confidentiality-template.md
```

## Ethics and limitations

- This is a self-assessment of a business I own. It is useful practice and a public record of how I approach governance work. It is not independent, and it is not a certification.
- No scanning, exploitation, authentication attempt or form submission was done for this project.
- Client sites and other people's systems were not assessed.
- Facts about the public websites are taken from the 6 December 2026 audit. The sites may change after that date.
- Confirmed operational facts from the 6 December 2026 owner pass are reflected in this update. Remaining unknowns are still flagged below.

## To confirm with owner

These items are still open after the 6 December 2026 confirmation pass. They would refine a few Medium and Low rows; they would not, on their own, reopen a High risk that has already been re-scored.

1. Is work done only from a private home network, or also from public Wi-Fi or a shared family computer?
2. Has home-network hardening been done (router administration and a modern Wi-Fi security mode)?
3. Are penetration-testing lab virtual machines kept separate from business and client files?
4. Are there any other suppliers that hold Aether or client information (domain registrar, file storage, payments, accounting)?
5. Is there insurance that would cover a lost device or a professional claim?
6. Does anyone else have a login, or is any account shared?
7. What are the current Google Analytics data-retention and advertising-features settings?

## Author

Lunga Dlamini, Durban, South Africa. [LinkedIn](https://www.linkedin.com/in/lunga-dlamini-a53b49275) · [Aether Design](https://aetherdesign-za.netlify.app)

Related public work: [Aether Design website security audit](https://github.com/Lunga23DaChozen/aether-site-security-audit).
