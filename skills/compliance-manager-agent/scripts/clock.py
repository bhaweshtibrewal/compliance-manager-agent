#!/usr/bin/env python3
"""Deadline clock. Python standard library only. Prints deadlines; changes nothing.

Not legal advice. You supply the durations from the rule you confirmed.

Examples:
    python3 clock.py --start "2026/03/04 14:05" --tz Europe/London 72h 30d
    python3 clock.py --start "2026/03/04 14:05" --tz UTC 1m --target 0.5

Durations: <n>h (hours), <n>d (calendar days), <n>w (weeks), <n>m (calendar months).
For each duration it prints the deadline in UTC and in the given zone, plus an internal target at --target
(default 0.5, so half the time) of the way from start to deadline.
"""
from __future__ import annotations

import argparse
import calendar
import re
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

FMT = "%a %d %b %Y %H:%M %Z"

MEMBER = "compliance-manager-agent"


def load_profile(path, member=MEMBER):
    """Key: value facts from the crew profile and this member's file beside it (.crew/<member>.md).

    A missing folder or file gives an empty dict, so the script runs the same with no .crew/ at all.
    Only plain keys are read; secrets never belong in these files.
    """
    import os
    facts = {}
    if not path:
        return facts
    folder = os.path.dirname(os.path.abspath(path))
    for p in (path, os.path.join(folder, member + ".md")):
        try:
            with open(p, encoding="utf-8") as fh:
                for line in fh:
                    m = re.match(r"^([a-z][a-z0-9_]*):[ \t]*(.*?)\s*$", line)
                    if m and m.group(2):
                        facts[m.group(1)] = m.group(2)
        except (OSError, UnicodeDecodeError):
            continue
    return facts


def _pick(cli, facts, key, cast, default):
    """Command-line value first, then the profile key, then the built-in default."""
    if cli is not None:
        return cli
    try:
        return cast(facts[key])
    except (KeyError, ValueError, TypeError):
        return default

def parse_start(text: str, tz: str) -> datetime:
    t = text.strip().replace("/", "-").replace(" ", "T", 1)
    dt = datetime.fromisoformat(t)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=ZoneInfo(tz))
    return dt


def add_months(dt: datetime, n: int) -> datetime:
    month = dt.month - 1 + n
    year = dt.year + month // 12
    month = month % 12 + 1
    day = min(dt.day, calendar.monthrange(year, month)[1])
    return dt.replace(year=year, month=month, day=day)


def deadline(start: datetime, duration: str) -> datetime:
    m = re.fullmatch(r"(\d+)([hdwm])", duration.strip().lower())
    if not m:
        raise ValueError(f"bad duration {duration!r}; use 72h, 30d, 2w or 1m")
    n, unit = int(m.group(1)), m.group(2)
    if unit == "h":
        return (start.astimezone(timezone.utc) + timedelta(hours=n)).astimezone(start.tzinfo)
    if unit == "d":
        return start + timedelta(days=n)
    if unit == "w":
        return start + timedelta(weeks=n)
    return add_months(start, n)


def target(start: datetime, end: datetime, share: float) -> datetime:
    s, e = start.astimezone(timezone.utc), end.astimezone(timezone.utc)
    return (s + (e - s) * share).astimezone(start.tzinfo)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("durations", nargs="+")
    ap.add_argument("--start", required=True, help='start time, e.g. "2026/03/04 14:05" (local to --tz)')
    ap.add_argument("--tz", default=None, help="IANA zone name, e.g. Europe/London (profile key timezone, default UTC)")
    ap.add_argument("--target", type=float, default=None, help="internal target as a share of the time (profile key internal_target, default 0.5)")
    ap.add_argument("--profile", default=".crew/profile.md", help="crew profile with project facts (default .crew/profile.md; a missing file is fine)")
    a = ap.parse_args(argv)
    facts = load_profile(a.profile)
    a.tz = _pick(a.tz, facts, "timezone", str, "UTC")
    a.target = _pick(a.target, facts, "internal_target", float, 0.5)
    start = parse_start(a.start, a.tz)
    print(f"Clock started: {start.astimezone(timezone.utc).strftime(FMT)} | {start.strftime(FMT)}")
    for d in a.durations:
        end = deadline(start, d)
        tgt = target(start, end, a.target)
        print(f"{d:>5}  deadline {end.astimezone(timezone.utc).strftime(FMT)} | {end.strftime(FMT)}"
              f"  internal target {tgt.strftime(FMT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
