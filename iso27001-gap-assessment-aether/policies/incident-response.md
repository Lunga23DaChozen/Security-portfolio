# Incident response plan

> **TEMPLATE — not yet adopted.** Review, fill in the approval line, and date it before it is treated as a live plan. This is a one-page plan for a one-person studio. It contains no passwords, no private contact details, and no internal paths.

| | |
|---|---|
| Organisation | Aether Design |
| Version | 0.1 template |
| Planned review | After any incident, and at least annually |
| Approved by | _Not yet approved_ |
| Approval date | _To be completed by the owner_ |

## When to use this plan

Use it for a suspected account takeover, a lost or stolen device, a defaced or deleted site, malware on the work PC, a misdirected file or message that exposes personal or client information, or any other event that may have harmed confidentiality, integrity or availability.

## Roles

The studio owner leads the response, decides on notification, and keeps a short written timeline. If the owner is unavailable, work stops on the affected system until they are back; there is no deputy today.

## Steps

1. **Identify.** Write down what was noticed, when, and on which account or device. Take screenshots or export logs if they may disappear. Do not wipe a device before capturing that evidence, unless it is still actively causing harm and you have already recorded what you can.
2. **Contain.** Change passwords and revoke sessions on the affected account and on any account that used the same password. Turn on MFA if it was off. If a site is defaced, take it back to the last known-good deploy or replace it with a short holding page. If a device is missing, use "find my device" or a remote lock where it exists, and assume the mailbox and browser sessions are at risk.
3. **Eradicate and recover.** Remove unauthorised users, mail filters, deploy keys and forwarding rules. Restore from a known-good copy. Confirm the public sites, Buffer channels and mailbox behave as expected before restarting normal work.
4. **Decide on notification.** If there are reasonable grounds to believe personal information was accessed or acquired by an unauthorised person, assess the duty to notify the Information Regulator and the affected people under POPIA, and do so as soon as reasonably possible. Tell an affected client clearly, without speculation. For crime (theft, extortion, a hijacked account you cannot recover), contact the South African Police Service. For platform abuse, use the supplier's official support channel (Netlify, Google, GitHub, Meta, Fiverr or Buffer as relevant).
5. **Learn.** Within a week, write a short note: what happened, what worked, what to change in the inventory, MFA, backups or this plan. File it with the risk register.

## Contacts to have at hand (keep the actual numbers and logins elsewhere, not in a public file)

- Information Regulator of South Africa (POPIA complaints and breach reporting): [inforegulator.org.za](https://inforegulator.org.za)
- Official support for Netlify, Google, GitHub, Buffer, Canva and Fiverr
- South African Police Service, if a crime has been committed
- The contact method published on the Aether Design website, for incoming reports

## What not to do

Do not pay a ransom without legal advice. Do not quietly ignore a personal-information incident. Do not post credentials, recovery codes or private enquiry data in a public issue tracker while working the incident.
