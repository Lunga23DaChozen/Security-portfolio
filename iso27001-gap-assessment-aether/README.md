# Aether Design: ISO/IEC 27001:2022 Gap Assessment

A governance review of my own studio, Aether Design, against the 93 Annex A controls in ISO/IEC 27001:2022. It is a paper and policy exercise only: no systems were scanned or tested for this project. Technical facts about the public websites come from the authorised site audit completed on 6 December 2026.

> **Status:** complete as a first-pass self-assessment, dated 6 December 2026 (Africa/Johannesburg, UTC+2). The Statement of Applicability, risk register and policy templates are ready for the owner to review and adopt. This is not a certification audit, and Aether Design is not claiming ISO/IEC 27001 certification.

## What this is

- A Statement of Applicability covering all 93 Annex A controls, written for a one-person studio rather than a corporate IT department.
- A risk register of the main information-security and privacy risks, with treatment and residual risk.
- Short, practical policy templates, including a POPIA privacy notice draft for the quote form.
- A 30/60/90-day roadmap so the gaps can be closed in a proportionate order.

## Context

Aether Design is a luxury web design and website care studio in Durban, South Africa, run by one person. The public sites sit on Netlify: the main marketing site (`aetherdesign-za.netlify.app`) and a media host (`aether-social-cdn.netlify.app`). The main site is static, has no server-side code of its own, and after a header fix deployed on 6 December 2026 the Mozilla Observatory grade moved from C- to A+ on the main site and from C to A+ on the media host.

Day-to-day work depends on a small set of cloud tools: Netlify (two accounts, one for the main site and one for the media host), Gmail, Google Analytics 4 and Google Tag Manager, Google Fonts, GitHub, Buffer (Instagram and TikTok), Canva, and Fiverr. Enquiries arrive through a Netlify form on `/quote` that collects name, email, WhatsApp number, business name, industry, website, project needs and budget. There is no privacy notice on the site. That is a POPIA transparency gap, already recorded as finding F-04 in the site audit, and it is one of the highest-priority items in this assessment.

Where a control depends on something I could not verify from the site audit or from how the studio is actually run (for example device encryption, MFA on each account, or a tested backup), the row is marked **To confirm with owner**. Those items are listed at the end of this README rather than guessed.

## Headline result

| Annex A theme | Controls | Applicable | High priority gaps | Medium | Low, adequate or not applicable | Position in brief |
|---|---:|---:|---:|---:|---:|---|
| Organisational (A.5) | 37 | 36 | 7 | 16 | 14 | The weakest theme. The studio has no written policies, asset register, incident plan or supplier list, and POPIA duties for the quote form are not documented. |
| People (A.6) | 8 | 4 | 0 | 2 | 6 | Four of the eight controls apply. There are no employees, so screening and related controls are out of scope. Security training is a genuine strength. Remote-working rules and client confidentiality terms need a light written baseline. |
| Physical (A.7) | 14 | 10 | 0 | 4 | 10 | A home studio does not need a data-centre perimeter. The real questions are a locked device, theft, load shedding, and secure disposal, several of which are still to confirm. |
| Technological (A.8) | 34 | 33 | 3 | 14 | 17 | The public sites are in good shape after the December 2026 header and TLS review. Identity, backups and the work PC are the open technological risks, because their current state is unconfirmed. |
| **Total** | **93** | **83** | **10** | **36** | **47** | A proportionate first pass: enough structure to improve, without pretending this is a certified ISMS. |

Applicable counts include controls that are applied in a scaled way to a one-person, home-based studio. "Low, adequate or not applicable" groups low-priority gaps, controls already in reasonable shape, and the ten controls that do not apply today.

### Top risks

These are the highest-scoring items from [`risk-register.md`](risk-register.md). Likelihood and impact are each scored 1 to 5.

| ID | Risk | Score | Treatment in short |
|---|---|---:|---|
| R-01 | Takeover of a cloud admin account (Netlify, Gmail, GitHub and the other tools) if MFA is off or passwords are reused | 16 | Confirm and enable MFA on every account; use a password manager |
| R-02 | Quote form collects personal information with no POPIA privacy notice | 12 | Publish the privacy notice draft and a `/privacy` page |
| R-03 | Site source, brand files or enquiry records cannot be restored after loss | 12 | Confirm current backups; adopt the backup policy and run one restore test |
| R-04 | Loss or compromise of the work PC, if the disk is unencrypted or unprotected | 12 | Confirm disk encryption, screen lock, malware protection and updates |
| R-05 | No written incident plan, including POPIA breach notification | 9 | Adopt the one-page incident response plan |
| R-06 | Informal transfer of client or enquiry data (for example over WhatsApp) | 9 | Prefer business email; write simple transfer rules in the policies |

## Skills shown

- Scoping an ISO/IEC 27001:2022 Annex A review to a sole-proprietor studio, and marking controls not applicable with a reason
- Building a Statement of Applicability that is honest about unknown facts instead of inventing a mature ISMS
- Writing a risk register with likelihood, impact, treatment and residual risk
- Mapping South Africa's POPIA to Annex A privacy and legal controls, including cross-border processing by cloud operators
- Turning gaps into short policy templates a small studio can actually adopt
- Distinguishing a technical website audit from a governance assessment
- Planning remedial work on a 30/60/90-day horizon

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
4. Rate each applicable gap High, Medium or Low, in proportion to a one-person studio (not a bank or a hospital).
5. Record the main risks, then write short policy templates that would close the highest gaps if the owner adopts them.

No account was logged into for this project, no form was submitted, and no vulnerability scan was run.

## 30 / 60 / 90-day roadmap

The dates assume work starts from this assessment (6 December 2026). Adjust if the owner adopts the plan later. Several first-month items depend on the confirmation list at the end of this README.

**First 30 days — foundations and the obvious compliance gap**

- Review and adopt the policy templates in [`policies/`](policies/), dated and named as the owner.
- Publish a short privacy notice on the quote form and a `/privacy` page (site audit F-04; draft in [`policies/popia-privacy-notice-quote-form.md`](policies/popia-privacy-notice-quote-form.md)).
- Build a one-page inventory of devices and accounts, including both Netlify accounts.
- Confirm MFA on Gmail, both Netlify accounts, GitHub, Buffer, Canva, Fiverr and the Google account that owns Analytics; turn it on where it is off. Put unique passwords in a password manager.
- Confirm disk encryption, screen lock, OS updates and malware protection on the work PC.
- Remove the inert Formspree placeholder from the contact page (site audit F-06).

**Days 31 to 60 — resilience and suppliers**

- Confirm how site source, Canva files, brand assets and enquiry records are backed up; fill any gap and run one restore test.
- Write down how long quote enquiries are kept, and how they are deleted (POPIA storage limitation).
- List suppliers and the personal information each one processes; read the Netlify and Google terms that apply to form submissions and analytics.
- Confirm home Wi-Fi settings, router administration, and whether lab virtual machines are kept apart from business files.
- Add a short confidentiality clause to client terms, if one is not already there.
- Self-host Google Fonts, as recommended in the site audit, so visitor browsers need not call Google just to load type.

**Days 61 to 90 — make it repeatable**

- Extend Content-Security-Policy to the remaining collection demos, using Report-Only first (site audit recommendation).
- Write a one-page change and deploy checklist (the December header fix already showed the right habit: test, deploy, re-test, keep a rollback).
- Add `/.well-known/security.txt` so researchers know how to report a problem.
- Re-run the Mozilla Observatory and the passive header checks after each production change.
- Do a first quarterly access and supplier review, then update this Statement of Applicability.

## Lessons learned

- A strong website grade is not the same as a security programme. The December 2026 audit closed a real technical gap; this review shows the studio still needs written rules for identity, backup, incidents and privacy.
- For a one-person studio, many Annex A controls are either not applicable or should be scaled. Marking them "N" with a reason is more honest than inventing a corporate control that does not exist.
- Segregation of duties cannot be done in the usual way when one person is the designer, operator and administrator. The answer is to write that limitation down and lean on compensating controls: MFA, a change checklist, and no shared passwords.
- POPIA still applies at this scale. The quote form collects personal information, Netlify and Google process it outside South Africa, and Analytics and Fonts also involve visitor data. A short notice is the right first step, not a 40-page manual.
- "To confirm with owner" is a finding, not a delay. MFA, disk encryption and backups are the three confirmations that would most change the risk scores.
- Keep lab work and client work apart. Practice systems and website delivery can live on the same computer, but they should not share folders, credentials or networks.
- South African operating conditions belong in the risk register. Load shedding is a business-continuity issue; physical theft of a laptop is a more likely physical threat than a forced entry into a server room.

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
```

## Ethics and limitations

- This is a self-assessment of a business I own. It is useful practice and a public record of how I approach governance work. It is not independent, and it is not a certification.
- No scanning, exploitation, authentication attempt or form submission was done for this project.
- Client sites and other people's systems were not assessed.
- Facts about the public websites are taken from the 6 December 2026 audit. The sites may change after that date.
- Unknown operational facts are flagged instead of being filled in. The confirmation list below is part of the result.

## To confirm with owner

These items would refine the Statement of Applicability and, in several cases, lower a High risk without any new tool spend.

1. Is MFA turned on for Gmail, both Netlify accounts, GitHub, Buffer, Canva, Fiverr, and the Google account that owns Analytics?
2. Is a password manager in use, with unique passwords for those accounts?
3. Is the work PC's disk encrypted (BitLocker, FileVault, LUKS or equivalent), and is there an automatic screen lock?
4. What malware protection and operating-system update settings are in place on the work PC and on any phone used for business WhatsApp or email?
5. How are site source, Canva and brand files, and quote-form or mailbox enquiry records backed up today, and has a restore ever been tested?
6. Where do quote-form submissions land (Netlify Forms dashboard, email notification, a spreadsheet, or something else), and how long are they kept?
7. Is a written client contract or confidentiality clause in use?
8. Is work done only from a private home network, or also from public Wi-Fi or a shared family computer?
9. Has the home router admin password been changed from the default, and is the Wi-Fi using WPA2 or WPA3?
10. What is the plan during load shedding (UPS, mobile hotspot, or stop work)?
11. Are penetration-testing lab virtual machines kept separate from business and client files?
12. Are there any other suppliers that hold Aether or client information (domain registrar, file storage, payments, accounting)?
13. Is there insurance that would cover a lost device or a professional claim?
14. Does anyone else have a login, or is any account shared?
15. What are the current Google Analytics data-retention and advertising-features settings?

## Author

Lunga Dlamini, Durban, South Africa. [LinkedIn](https://www.linkedin.com/in/lunga-dlamini-a53b49275) · [Aether Design](https://aetherdesign-za.netlify.app)

Related public work: [Aether Design website security audit](https://github.com/Lunga23DaChozen/aether-site-security-audit).
