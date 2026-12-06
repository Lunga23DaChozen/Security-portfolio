#!/usr/bin/env python3
"""Analyse the Loghub OpenSSH lab log for a SOC-style investigation.

Counts failed-password events, including syslog 'message repeated N times'
compression, accepted logins, invalid users, and cases where a source IP
has failures before a later success.

The source log has no year or timezone. Entries in December are treated
as 2017 and entries in January as 2018, matching the collection window
documented by Loghub and the file's January 2018 timestamp.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

FAILED_RE = re.compile(
    r"^(?P<ts>\w+\s+\d+\s+\d+:\d+:\d+) \S+ sshd\[\d+\]: "
    r"Failed password for (?:invalid user\s+)?(?P<user>\S*) "
    r"from (?P<ip>\d+\.\d+\.\d+\.\d+) port (?P<port>\d+)"
)
REPEAT_RE = re.compile(
    r"^(?P<ts>\w+\s+\d+\s+\d+:\d+:\d+) \S+ sshd\[\d+\]: "
    r"message repeated (?P<n>\d+) times: \[ "
    r"Failed password for (?:invalid user\s+)?(?P<user>\S*) "
    r"from (?P<ip>\d+\.\d+\.\d+\.\d+) port (?P<port>\d+)"
)
ACCEPTED_RE = re.compile(
    r"^(?P<ts>\w+\s+\d+\s+\d+:\d+:\d+) \S+ sshd\[\d+\]: "
    r"Accepted (?P<method>\S+) for (?P<user>\S+) "
    r"from (?P<ip>\d+\.\d+\.\d+\.\d+) port (?P<port>\d+)"
)
INVALID_RE = re.compile(
    r"^(?P<ts>\w+\s+\d+\s+\d+:\d+:\d+) \S+ sshd\[\d+\]: "
    r"Invalid user (?P<user>\S*) from (?P<ip>\d+\.\d+\.\d+\.\d+)"
)
LISTEN_RE = re.compile(
    r"^(?P<ts>\w+\s+\d+\s+\d+:\d+:\d+) \S+ sshd\[\d+\]: "
    r"Server listening on (?P<addr>\S+) port (?P<port>\d+)"
)
BREAKIN_IP_RE = re.compile(r"\[(\d+\.\d+\.\d+\.\d+)\]")


def parse_ts(stamp: str) -> datetime:
    month = stamp[:3]
    year = 2017 if month == "Dec" else 2018
    return datetime.strptime(f"{year} {stamp}", "%Y %b %d %H:%M:%S")


def defang_ip(ip: str) -> str:
    return ip.replace(".", "[.]")


def defang_value(value, enabled: bool):
    if not enabled:
        return value
    if isinstance(value, str):
        return re.sub(r"\b(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})\b", r"\1[.]\2[.]\3[.]\4", value)
    return value


def write_table(path: Path, headers, rows, defang: bool) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        handle.write("\t".join(headers) + "\n")
        for row in rows:
            cells = [defang_value(str(cell), defang) for cell in row]
            handle.write("\t".join(cells) + "\n")


def analyse(log_path: Path):
    event_counts = Counter()
    fail_by_ip = Counter()
    fail_by_user = Counter()
    fail_by_ip_user = Counter()
    fail_hours = Counter()
    fail_days = Counter()
    accept_hours = Counter()
    accepted_by_ip = Counter()
    accepted_by_user = Counter()
    invalid_users = Counter()
    invalid_from_ip = Counter()
    breakin_ips = Counter()
    unique_ips = set()
    accepted = []
    accepted_lines = []
    listen_lines = []
    ip_events = defaultdict(list)
    first_ts = last_ts = None
    n_lines = 0
    repeat_lines = 0
    repeat_n_sum = 0
    unparsed_fail = 0

    with log_path.open("r", encoding="utf-8", errors="replace") as handle:
        for raw in handle:
            n_lines += 1
            line = raw.rstrip("\n")
            try:
                ts = parse_ts(line[:15])
            except ValueError:
                event_counts["unparsed_ts"] += 1
                continue
            if first_ts is None:
                first_ts = ts
            last_ts = ts

            if "message repeated" in line and "Failed password" in line:
                match = REPEAT_RE.search(line)
                if not match:
                    unparsed_fail += 1
                    continue
                count = int(match.group("n"))
                user = match.group("user") or "<empty>"
                ip = match.group("ip")
                repeat_lines += 1
                repeat_n_sum += count
                event_counts["failed_password"] += count
                event_counts["failed_password_from_repeats"] += count
                fail_by_ip[ip] += count
                fail_by_user[user] += count
                fail_by_ip_user[(ip, user)] += count
                fail_hours[ts.hour] += count
                fail_days[ts.date().isoformat()] += count
                unique_ips.add(ip)
                ip_events[ip].append((ts, "fail", user, count))
                continue

            if "Failed password" in line:
                match = FAILED_RE.search(line)
                if not match:
                    unparsed_fail += 1
                    continue
                user = match.group("user") or "<empty>"
                ip = match.group("ip")
                event_counts["failed_password"] += 1
                event_counts["failed_password_direct"] += 1
                if "invalid user" in line:
                    event_counts["failed_password_invalid_user"] += 1
                else:
                    event_counts["failed_password_valid_user"] += 1
                fail_by_ip[ip] += 1
                fail_by_user[user] += 1
                fail_by_ip_user[(ip, user)] += 1
                fail_hours[ts.hour] += 1
                fail_days[ts.date().isoformat()] += 1
                unique_ips.add(ip)
                ip_events[ip].append((ts, "fail", user, 1))
                continue

            match = ACCEPTED_RE.search(line)
            if match:
                user, ip, method = match.group("user"), match.group("ip"), match.group("method")
                event_counts["accepted"] += 1
                event_counts[f"accepted_{method}"] += 1
                accepted_by_ip[ip] += 1
                accepted_by_user[user] += 1
                accept_hours[ts.hour] += 1
                unique_ips.add(ip)
                accepted.append((ts, method, user, ip, match.group("port")))
                accepted_lines.append(line)
                ip_events[ip].append((ts, "accept", user, 1))
                continue

            match = INVALID_RE.search(line)
            if match:
                event_counts["invalid_user"] += 1
                invalid_users[match.group("user") or "<empty>"] += 1
                invalid_from_ip[match.group("ip")] += 1
                unique_ips.add(match.group("ip"))
                continue

            if "POSSIBLE BREAK-IN ATTEMPT" in line:
                event_counts["possible_breakin"] += 1
                for ip in BREAKIN_IP_RE.findall(line):
                    breakin_ips[ip] += 1
                    unique_ips.add(ip)
                continue

            match = LISTEN_RE.search(line)
            if match:
                event_counts["server_listening"] += 1
                listen_lines.append(line)
                continue

            if "session opened for user" in line:
                event_counts["session_opened"] += 1
            elif "session closed for user" in line:
                event_counts["session_closed"] += 1

    success_after_fail = []
    for ip, events in ip_events.items():
        events.sort()
        prior = []
        for ts, kind, user, count in events:
            if kind == "fail":
                prior.append((ts, user, count))
            elif kind == "accept" and prior:
                def window(seconds):
                    return sum(n for t, _u, n in prior if (ts - t).total_seconds() <= seconds)

                users = Counter()
                for _t, tried, n in prior:
                    users[tried] += n
                success_after_fail.append(
                    {
                        "ip": ip,
                        "success_ts": ts.isoformat(sep=" "),
                        "user": user,
                        "prior_fails_total": sum(n for _t, _u, n in prior),
                        "prior_fails_1h": window(3600),
                        "prior_fails_24h": window(86400),
                        "first_fail": prior[0][0].isoformat(sep=" "),
                        "last_fail_before": prior[-1][0].isoformat(sep=" "),
                        "last_fail_user": prior[-1][1],
                        "users_tried": len(users),
                        "top_users": users.most_common(8),
                    }
                )

    ip_users = defaultdict(set)
    for (ip, user), _count in fail_by_ip_user.items():
        ip_users[ip].add(user)

    spray = []
    for ip, users in ip_users.items():
        n_users = len(users)
        n_fails = fail_by_ip[ip]
        if n_users >= 20 and n_fails >= 20:
            spray.append((ip, n_users, n_fails, round(n_fails / n_users, 2)))
    spray.sort(key=lambda row: (-row[1], -row[2]))

    span_days = (last_ts - first_ts).total_seconds() / 86400
    summary = {
        "n_lines": n_lines,
        "first_ts": first_ts.isoformat(sep=" "),
        "last_ts": last_ts.isoformat(sep=" "),
        "span_days": round(span_days, 2),
        "year_assumption": "December entries = 2017, January entries = 2018 (Loghub collection window)",
        "event_counts": dict(event_counts),
        "repeat_lines": repeat_lines,
        "repeat_n_sum": repeat_n_sum,
        "unparsed_fail": unparsed_fail,
        "unique_src_ips": len(unique_ips),
        "unique_ips_with_failed_password": len(fail_by_ip),
        "unique_users_in_failed_password": len(fail_by_user),
        "unique_invalid_usernames": len(invalid_users),
        "ips_ge_20_fails": sum(1 for c in fail_by_ip.values() if c >= 20),
        "ips_ge_100_fails": sum(1 for c in fail_by_ip.values() if c >= 100),
        "ips_ge_1000_fails": sum(1 for c in fail_by_ip.values() if c >= 1000),
        "max_fails_ip": fail_by_ip.most_common(1)[0][0] if fail_by_ip else None,
        "max_fails_count": fail_by_ip.most_common(1)[0][1] if fail_by_ip else 0,
        "accepted_users": dict(accepted_by_user),
        "accepted_total": len(accepted),
        "note": (
            "failed_password includes direct 'Failed password' lines plus the "
            "count N from each 'message repeated N times' line. The repeat "
            "count is treated as N additional failures after the original line."
        ),
    }
    return {
        "summary": summary,
        "fail_by_ip": fail_by_ip,
        "fail_by_user": fail_by_user,
        "invalid_users": invalid_users,
        "accepted": accepted,
        "accepted_lines": accepted_lines,
        "success_after_fail": success_after_fail,
        "fail_hours": fail_hours,
        "accept_hours": accept_hours,
        "fail_days": fail_days,
        "spray": spray,
        "breakin_ips": breakin_ips,
        "ip_users": ip_users,
        "accepted_by_ip": accepted_by_ip,
        "listen_lines": listen_lines,
    }


def write_outputs(result, out_dir: Path, defang: bool) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = result["summary"]
    if defang and summary.get("max_fails_ip"):
        summary = dict(summary)
        summary["max_fails_ip"] = defang_ip(summary["max_fails_ip"])
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    write_table(
        out_dir / "top_failed_ips.txt",
        ["rank", "ip", "failed_password_count", "unique_users", "accepted_from_ip"],
        [
            (i, ip, count, len(result["ip_users"][ip]), result["accepted_by_ip"].get(ip, 0))
            for i, (ip, count) in enumerate(result["fail_by_ip"].most_common(25), 1)
        ],
        defang,
    )
    write_table(
        out_dir / "top_failed_users.txt",
        ["rank", "user", "failed_password_count"],
        [(i, user, count) for i, (user, count) in enumerate(result["fail_by_user"].most_common(25), 1)],
        defang,
    )
    write_table(
        out_dir / "top_invalid_users.txt",
        ["rank", "user", "invalid_user_count"],
        [(i, user, count) for i, (user, count) in enumerate(result["invalid_users"].most_common(25), 1)],
        defang,
    )
    write_table(
        out_dir / "accepted_logins.txt",
        ["timestamp", "method", "user", "ip", "port"],
        [
            (ts.isoformat(sep=" "), method, user, ip, port)
            for ts, method, user, ip, port in result["accepted"]
        ],
        defang,
    )
    write_table(
        out_dir / "success_after_failures.txt",
        [
            "ip",
            "success_ts",
            "user",
            "prior_fails_total",
            "prior_fails_1h",
            "prior_fails_24h",
            "first_fail",
            "last_fail_before",
            "last_fail_user",
            "users_tried",
            "top_users",
        ],
        [
            (
                row["ip"],
                row["success_ts"],
                row["user"],
                row["prior_fails_total"],
                row["prior_fails_1h"],
                row["prior_fails_24h"],
                row["first_fail"],
                row["last_fail_before"],
                row["last_fail_user"],
                row["users_tried"],
                row["top_users"],
            )
            for row in result["success_after_fail"]
        ],
        defang,
    )
    write_table(
        out_dir / "hourly_profile.txt",
        ["hour", "failed_password", "accepted"],
        [(hour, result["fail_hours"].get(hour, 0), result["accept_hours"].get(hour, 0)) for hour in range(24)],
        defang,
    )
    write_table(
        out_dir / "daily_failures.txt",
        ["date", "failed_password"],
        sorted(result["fail_days"].items()),
        defang,
    )
    write_table(
        out_dir / "spray_candidates.txt",
        ["ip", "unique_users", "failed_password_count", "avg_attempts_per_user"],
        result["spray"][:25],
        defang,
    )
    write_table(
        out_dir / "breakin_ips.txt",
        ["rank", "ip", "possible_breakin_count"],
        [(i, ip, count) for i, (ip, count) in enumerate(result["breakin_ips"].most_common(15), 1)],
        defang,
    )
    write_table(
        out_dir / "cross_user_success_after_fail.txt",
        [
            "ip",
            "success_ts",
            "accepted_user",
            "last_fail_user",
            "prior_fails_1h",
            "prior_fails_total",
        ],
        [
            (
                row["ip"],
                row["success_ts"],
                row["user"],
                row["last_fail_user"],
                row["prior_fails_1h"],
                row["prior_fails_total"],
            )
            for row in result["success_after_fail"]
            if row["last_fail_user"] != row["user"] and row["prior_fails_1h"] > 0
        ],
        defang,
    )
    accepted_raw = "\n".join(defang_value(line, defang) for line in result["accepted_lines"])
    (out_dir / "accepted_raw.txt").write_text(accepted_raw + "\n", encoding="utf-8")
    listen_raw = "\n".join(defang_value(line, defang) for line in result["listen_lines"])
    (out_dir / "sshd_listen.txt").write_text(listen_raw + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--log",
        default="data/SSH.log",
        help="Path to the Loghub OpenSSH log (default: data/SSH.log)",
    )
    parser.add_argument(
        "--out",
        default="log-analysis/outputs",
        help="Directory for tables and summary.json",
    )
    parser.add_argument(
        "--defang",
        action="store_true",
        help="Defang IPv4 addresses in the written outputs (59[.]1[.]2[.]3)",
    )
    args = parser.parse_args()
    log_path = Path(args.log)
    if not log_path.exists():
        raise SystemExit(f"Log not found: {log_path}. Run scripts/download-datasets.sh first.")
    result = analyse(log_path)
    write_outputs(result, Path(args.out), args.defang)
    summary = result["summary"]
    print(f"Lines: {summary['n_lines']}")
    print(f"Window: {summary['first_ts']} to {summary['last_ts']} ({summary['span_days']} days)")
    print(f"Failed passwords (expanded): {summary['event_counts'].get('failed_password')}")
    print(f"  direct lines: {summary['event_counts'].get('failed_password_direct')}")
    print(f"  from syslog repeats: {summary['event_counts'].get('failed_password_from_repeats')}")
    print(f"Accepted logins: {summary['accepted_total']}")
    print(f"Unique source IPs with failed passwords: {summary['unique_ips_with_failed_password']}")
    print(f"Wrote outputs to {args.out}")


if __name__ == "__main__":
    main()
