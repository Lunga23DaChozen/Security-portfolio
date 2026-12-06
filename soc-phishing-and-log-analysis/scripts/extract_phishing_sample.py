#!/usr/bin/env python3
"""Extract, redact and defang selected Nazario phishing messages.

Identifies messages by Subject and Date so the selection does not depend
on mailbox index. Recipient addresses and telephone numbers are redacted.
URLs and IPv4 addresses are defanged. HTML parts are replaced with a
short note plus the defanged destinations of any links — this avoids
publishing a clickable lure.
"""

from __future__ import annotations

import argparse
import mailbox
import re
from email.header import decode_header, make_header
from pathlib import Path

PRIMARY = {
    "subject": "Payment confirmation_2022-04-20",
    "date_contains": "20 Apr 2022 18:18:33",
    "filename": "sample-redacted-defanged.eml",
}
RELATED = {
    "subject": "Payment Notification_2022-05-05",
    "date_contains": "05 May 2022 03:21:52",
    "filename": "related-sample-redacted-defanged.eml",
}

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
# Keep the spoofed brand and the third-party sending infrastructure visible
# (defanged) so the header analysis can be replayed. Recipient inboxes and
# other personal mailboxes are redacted.
KEEP_EMAIL_DOMAINS = {
    "standardbank.co.za",
    "standardbank.com",
    "threadses.com",
    "safex.az",
    "hostedemail.com",
    "pcinfoweb.com",
    "medequipargos.com",
    "get.adobe.com",
    "mweb.co.za",
}
PHONE_RE = re.compile(r"\b0\d{2,3}[\s-]?\d{3}[\s-]?\d{3,4}\b")
URL_RE = re.compile(r"https?://[^\s\"'<>]+", re.I)
HREF_RE = re.compile(r"""(?:href|src)\s*=\s*['"]([^'"]+)['"]""", re.I)
IPV4_RE = re.compile(r"\b(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})\b")


def decode_value(value: str | None) -> str:
    if not value:
        return ""
    try:
        return str(make_header(decode_header(value)))
    except Exception:
        return value


def defang_url(url: str) -> str:
    url = re.sub(r"(?i)^http://", "hxxp://", url)
    url = re.sub(r"(?i)^https://", "hxxps://", url)
    return url.replace(".", "[.]")


def defang_ip(text: str) -> str:
    return IPV4_RE.sub(r"\1[.]\2[.]\3[.]\4", text)


def redact_email(match: re.Match) -> str:
    address = match.group(0)
    domain = address.rsplit("@", 1)[-1].lower()
    if domain in KEEP_EMAIL_DOMAINS:
        local, dom = address.split("@", 1)
        return f"{local}@{dom.replace('.', '[.]')}"
    return "[REDACTED_RECIPIENT]"


def clean_text(text: str) -> str:
    text = EMAIL_RE.sub(redact_email, text)
    text = PHONE_RE.sub("[REDACTED_PHONE]", text)
    text = URL_RE.sub(lambda m: defang_url(m.group(0)), text)
    # catch schemeless www. and dotted hostnames after "browser:"
    text = re.sub(r"\bwww\.[A-Za-z0-9.\-/?#=&]+", lambda m: defang_url("hxxp://" + m.group(0)).replace("hxxp://", ""), text)
    # defang remaining brand/sending domains that appear without a scheme or @
    for domain in (
        "standardbank.co.za",
        "standardbank.com",
        "threadses.com",
        "safex.az",
        "hostedemail.com",
        "pcinfoweb.com",
        "medequipargos.com",
    ):
        text = text.replace(domain, domain.replace(".", "[.]"))
    text = defang_ip(text)
    return text


def collect_destinations(html: str) -> list[str]:
    found = []
    for match in HREF_RE.finditer(html):
        found.append(match.group(1))
    for match in URL_RE.finditer(html):
        found.append(match.group(0))
    unique = []
    seen = set()
    for item in found:
        if item not in seen:
            seen.add(item)
            unique.append(item)
    return unique


def find_message(mbox, subject: str, date_contains: str):
    for message in mbox:
        subj = decode_value(message.get("Subject"))
        date = message.get("Date") or ""
        if subj.strip() == subject and date_contains in date:
            return message
    return None


def render(message, label: str) -> str:
    interesting = [
        "Return-Path",
        "Received",
        "Authentication-Results",
        "Received-SPF",
        "DKIM-Signature",
        "From",
        "Sender",
        "Reply-To",
        "To",
        "Subject",
        "Date",
        "Message-ID",
        "MIME-Version",
        "Content-Type",
        "X-Spam-Status",
        "X-Mailer",
    ]
    lines = [
        f"X-Portfolio-Note: Redacted and defanged excerpt of a public Nazario",
        f"  Phishing Corpus message ({label}). Recipient addresses and telephone",
        f"  numbers have been removed. URLs and IPv4 addresses are defanged.",
        f"  Do not visit any destination in this file.",
        f"X-Portfolio-Source: https://monkey.org/~jose/phishing/phishing-2022",
        f"X-Portfolio-License: CC-BY-4.0 (Jose Nazario Phishing Corpus)",
    ]
    for key in interesting:
        values = message.get_all(key) or []
        for value in values:
            rendered = decode_value(value)
            if key.lower() == "dkim-signature" and len(rendered) > 200:
                rendered = rendered[:200] + " ...[signature truncated]..."
            lines.append(f"{key}: {clean_text(rendered)}")

    texts = []
    if message.is_multipart():
        for part in message.walk():
            ctype = part.get_content_type()
            disposition = str(part.get("Content-Disposition") or "")
            if "attachment" in disposition.lower():
                continue
            if ctype in ("text/plain", "text/html"):
                payload = part.get_payload(decode=True)
                if payload:
                    charset = part.get_content_charset() or "utf-8"
                    texts.append((ctype, payload.decode(charset, errors="replace")))
    else:
        payload = message.get_payload(decode=True)
        if payload:
            charset = message.get_content_charset() or "utf-8"
            texts.append((message.get_content_type(), payload.decode(charset, errors="replace")))

    plain_parts = [body for ctype, body in texts if ctype == "text/plain"]
    html_parts = [body for ctype, body in texts if ctype == "text/html"]

    lines.append("")
    lines.append("----- text/plain (redacted, defanged) -----")
    if plain_parts:
        lines.append(clean_text(plain_parts[0]).strip())
    else:
        lines.append("[no text/plain part]")

    if html_parts:
        destinations = collect_destinations(html_parts[0])
        lines.append("")
        lines.append("----- text/html destinations only (defanged; full HTML omitted) -----")
        if destinations:
            for dest in destinations:
                if dest.lower().startswith("http://") or dest.lower().startswith("https://"):
                    lines.append(defang_url(dest))
                elif dest.lower().startswith("callto:"):
                    lines.append("callto:[REDACTED_PHONE]")
                else:
                    lines.append(clean_text(dest))
        else:
            lines.append("[no href or src destinations]")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mbox", default="data/phishing-2022")
    parser.add_argument("--out", default="phishing-triage")
    args = parser.parse_args()
    mbox_path = Path(args.mbox)
    if not mbox_path.exists():
        raise SystemExit(f"Mailbox not found: {mbox_path}. Run scripts/download-datasets.sh first.")
    mbox = mailbox.mbox(mbox_path)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    for spec, label in ((PRIMARY, "primary Standard Bank lure"), (RELATED, "related Standard Bank lure")):
        message = find_message(mbox, spec["subject"], spec["date_contains"])
        if message is None:
            raise SystemExit(f"Could not find message: {spec['subject']}")
        path = out_dir / spec["filename"]
        path.write_text(render(message, label), encoding="utf-8")
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()
