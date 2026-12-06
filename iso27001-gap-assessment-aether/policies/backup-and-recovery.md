# Backup and recovery

> **TEMPLATE — not yet adopted.** Review, fill in the approval line, and date it before it is treated as a live policy. This document is part of a public portfolio pack and contains no account secrets. Backups of studio material are in place. A restore test has not yet been completed (remediation in progress).

| | |
|---|---|
| Organisation | Aether Design |
| Version | 0.1 template |
| Planned review | After the first restore test, then at least every six months |
| Approved by | _Not yet approved_ |
| Approval date | _To be completed by the owner_ |

## Purpose

To make sure the studio can restore its websites, brand assets and enquiry records after a lost device, a deleted account, or a bad change.

## What must be recoverable

| Information | Why it matters | Suggested copy |
|---|---|---|
| Source for the main site and the media host | The public sites and the social media library | Git or a dated archive, plus Netlify deploy history as a secondary copy — not the only copy |
| Canva and other brand files | Visual identity and client presentation work | Export or a second storage location under the owner's control |
| Quote-form and mailbox enquiries | Personal information and potential work | Export or labelled mailbox folders, kept only for the retention period in the privacy notice |
| Policy pack and asset inventory | So the studio can still operate after a device loss | A copy off the main computer |
| Account recovery codes | So a lost phone is not a lock-out | Offline, or a vault that is not only on the work PC |

Client project files, when they exist, are confidential and follow the same rule: at least one copy that would survive the loss of the work PC, with access limited to the owner.

## Rules

1. Keep at least one recent copy that does not live only on the work PC or only inside a single cloud account.
2. Backup locations are protected with a unique password and MFA where the service offers it.
3. Do not back up confidential material to a public repository or to the public media host.
4. **Test:** at least twice a year, restore one site folder and one sample (non-live) enquiry export, and write down the date and the result.
5. After a production change, confirm that the new source is in the backup copy, not only on the live site.
6. When enquiry records reach the end of their retention period, delete them from live systems and from backups according to the same rule, or record why a longer legal hold is required.

## Recovery targets (proportionate)

These are targets, not a contractual SLA.

- Marketing site: restore from source and redeploy within one working day of deciding to recover.
- Media host: restore the media library and redeploy within one working day.
- Mail and enquiry records: access restored as soon as the mailbox or a recent export can be opened; aim for the next working day.

## Load shedding and device loss

A power cut should not be the moment a backup is discovered to be out of date. Keep the off-PC copy somewhere that can be reached from another device or a phone hotspot. A lost or stolen PC is handled as an incident first (lock accounts), then as a restore.

## Record

Keep a one-line log: date of last backup check, date of last restore test, and anything that failed.
