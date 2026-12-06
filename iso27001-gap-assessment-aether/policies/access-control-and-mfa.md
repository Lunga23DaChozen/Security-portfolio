# Access control and multi-factor authentication

> **TEMPLATE — not yet adopted.** Review, fill in the approval line, and date it before it is treated as a live policy. This document is part of a public portfolio pack and contains no account secrets. MFA is in place on the studio's cloud accounts. Credential hygiene: adopting a password manager with unique passwords (in progress).

| | |
|---|---|
| Organisation | Aether Design |
| Version | 0.1 template |
| Planned review | Quarterly access review, and after any account incident |
| Approved by | _Not yet approved_ |
| Approval date | _To be completed by the owner_ |

## Purpose

To make sure only the owner (or a recorded, temporary helper) can reach studio systems, and that a stolen password is not enough to take over an account.

## Accounts in scope

At minimum the inventory must include: Gmail; both Netlify accounts (main site and media host); GitHub; Buffer; Canva; Fiverr; the Google account that owns Analytics and Tag Manager; any domain registrar; and any other tool that later holds studio or client information.

## Rules

1. **Unique passwords.** Every account has its own password, stored in a password manager. Passwords are not written in a site repository, a chat, or a shared note.
2. **Multi-factor authentication.** MFA is required on every account in the inventory that supports it. An authenticator app or security key is preferred over SMS where the service allows it.
3. **Recovery.** Recovery codes are stored offline, or in a vault that is not only on the work PC. A lost phone should not mean a lost business.
4. **Least privilege.** New tools are added only when there is a clear need. Unused accounts (including leftover placeholders on the website) are removed.
5. **No sharing.** Logins are not shared with clients or friends. If a contractor is ever engaged, they get their own access, time-bounded, and it is revoked when the work ends.
6. **Admin work.** Production deploys, DNS, billing and mailbox settings are done only from a managed, locked device on a trusted network.
7. **Endpoint access.** The work PC uses a unique sign-in and an automatic screen lock. Full-disk encryption is being enabled (in progress). A phone used for MFA or business messaging has a strong device lock.
8. **Review.** Once a quarter, walk the inventory: every account still needed, MFA still on, no forgotten second Netlify (or other) account, and former tools closed.

## Joiner, mover and leaver

There are no employees today. If that changes, this policy will add screening, a starter checklist, and a leaver checklist (revoke access the same day, recover devices, and confirm no forwarded mail).

## Failures

A suspected account compromise is an incident. Follow the incident response plan: revoke sessions, rotate credentials, check deploys and mail filters, and consider POPIA notification if personal information may have been accessed.
