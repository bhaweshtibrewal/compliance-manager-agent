#!/usr/bin/env python3
"""Deadline clock. Python standard library only. Prints deadlines; changes nothing. No network.

General information, not legal advice. A lawyer confirms which rule applies to you.

Examples:
    python3 clock.py --start "2026/03/04 14:05" --tz Europe/London --event breach --regimes eu,in
    python3 clock.py --start "2026/03/04 14:05" --tz Europe/London 72h 30d
    python3 clock.py --start "2026/03/04 14:05" --tz UTC 1m --target 0.5

Events: breach (personal data got out or may have), access (somebody asks for their data), delete, optout (stop selling or sharing).
Regimes: eu, uk, in (India), ca (California), au (Australia). The table with its sources is in references/clock-table.md.
It does NOT see: whether a rule applies to you, public holidays, the notices you promised in your own contracts.

Durations: <n>h (hours), <n>d (calendar days), <n>b (business days, Monday to Friday), <n>w (weeks), <n>m (calendar months).
For each duration it prints the deadline in UTC and in the given zone, plus an internal target at --target
(default 0.5, so half the time) of the way from start to deadline.
Exit code: 0 deadlines printed, 1 printed but a row has no fixed time, 2 nothing was calculated.
"""
from __future__ import annotations

import argparse
import calendar
import re
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

FMT = "%a %d %b %Y %H:%M %Z"

# regime, event: (what to do, duration or None, rule, link, read at the source on 31 Dec 2026?)
GDPR = "https://gdpr-info.eu/art-{}-gdpr/"
UK, CERT = "https://www.legislation.gov.uk/eur/2016/679/article/{}", "https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf"
OAG, CIV = "https://oag.ca.gov/privacy/ccpa", "https://california.public.law/codes/civil_code_section_1798.82"
DPDP, OAIC = "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf", "https://www.oaic.gov.au/privacy/notifiable-data-breaches"
RULES = {
    ("eu", "breach"): [("tell the regulator, unless a risk to people is unlikely", "72h", "GDPR Art. 33(1)", GDPR.format(33), True),
                       ("tell the people, if the risk to them is high", None, "GDPR Art. 34(1), without undue delay", GDPR.format(34), True)],
    ("eu", "access"): [("answer. Two months more only if you say why within this month", "1m", "GDPR Art. 12(3)", GDPR.format(12), True)],
    ("eu", "delete"): [("answer. Two months more only if you say why within this month", "1m", "GDPR Art. 12(3)", GDPR.format(12), True)],
    ("uk", "breach"): [("tell the regulator, unless a risk to people is unlikely", "72h", "UK GDPR Art. 33", UK.format(33), False)],
    ("uk", "access"): [("answer. The rules on time changed on 5 Feb 2026", "1m", "UK GDPR Art. 12 and 12A", UK.format(12), False)],
    ("uk", "delete"): [("answer. The rules on time changed on 5 Feb 2026", "1m", "UK GDPR Art. 12 and 12A", UK.format(12), False)],
    ("in", "breach"): [("report the cyber incident to CERT-In, if its kind is on the list in Annexure I", "6h", "CERT-In directions of 28 Apr 2022, (ii)", CERT, True),
                       ("tell the people and the Data Protection Board. In force from about mid May 2027", None, "DPDP Rules 2025, rule 7, without delay. A fuller report within 72 hours", DPDP, False)],
    ("in", "access"): [("answer. In force from about mid May 2027", "90d", "DPDP Rules 2025", DPDP, True)],
    ("in", "delete"): [("answer. In force from about mid May 2027", "90d", "DPDP Rules 2025", DPDP, True)],
    ("ca", "breach"): [("tell the people in California", "30d", "Civil Code 1798.82(a)(2)(A)", CIV, True),
                       ("over 500 people: send a copy to the Attorney General within 15 days after you told them", None, "Civil Code 1798.82(f)", CIV, True)],
    ("ca", "access"): [("answer, if the CCPA covers you. 45 days more only if you tell them", "45d", "CCPA", OAG, True)],
    ("ca", "delete"): [("answer, if the CCPA covers you. 45 days more only if you tell them", "45d", "CCPA", OAG, True)],
    ("ca", "optout"): [("stop selling and sharing, if the CCPA covers you", "15b", "CCPA", OAG, True)],
    ("au", "breach"): [("finish looking into whether it is one you must report. Then tell the regulator and the people as soon as you can", "30d", "Privacy Act 1988 s 26WH", OAIC, False)],
}
EVENTS, REGIMES = ("breach", "access", "delete", "optout"), ("eu", "uk", "in", "ca", "au")


class Stop(ValueError):
    """Nothing was calculated. The message says what to fix."""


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
            with open(p, encoding="utf-8-sig") as fh:
                for line in fh:
                    m = re.match(r"^([a-z][a-z0-9_]*):[ \t]*(.*?)\s*$", line)
                    if m and m.group(2):
                        facts[m.group(1)] = m.group(2)
        except UnicodeDecodeError:
            raise Stop(f"{p} is not UTF-8 text, so your time zone in it was not read. Save it as UTF-8.") from None
        except OSError:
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

def zone(name: str) -> ZoneInfo:
    try:
        return ZoneInfo(name.strip())
    except (ZoneInfoNotFoundError, ValueError, OSError):
        raise Stop(f'--tz "{name}" is not a zone this computer knows. Write it like Europe/London or Asia/Kolkata. Short names like IST mean several places.') from None


def parse_start(text: str, tz: str | None) -> datetime:
    t = text.strip().replace("/", "-").replace(" ", "T", 1)
    try:
        if not re.match(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}", t):
            raise ValueError
        dt = datetime.fromisoformat(t)
    except ValueError:
        raise Stop(f'--start "{text}" is not clear. Write year, month, day and a 24-hour time: "2026/03/04 14:05".') from None
    if dt.tzinfo is None:
        return dt.replace(tzinfo=zone("UTC" if tz is None else tz))
    return dt if tz is None else dt.astimezone(zone(tz))


def add_months(dt: datetime, n: int) -> datetime:
    month = dt.month - 1 + n
    year = dt.year + month // 12
    month = month % 12 + 1
    day = min(dt.day, calendar.monthrange(year, month)[1])
    return dt.replace(year=year, month=month, day=day)


def deadline(start: datetime, duration: str) -> datetime:
    m = re.fullmatch(r"(\d{1,4})([hdbwm])", duration.strip().lower())
    if not m:
        raise Stop(f"{duration!r} is not a duration. Write 72h, 30d, 15b, 2w or 1m.")
    n, unit = int(m.group(1)), m.group(2)
    if unit == "h":
        return (start.astimezone(timezone.utc) + timedelta(hours=n)).astimezone(start.tzinfo)
    if unit == "d":
        return start + timedelta(days=n)
    if unit == "b":
        end = start
        while n:
            end += timedelta(days=1)
            n -= end.weekday() < 5
        return end
    if unit == "w":
        return start + timedelta(weeks=n)
    return add_months(start, n)


def target(start: datetime, end: datetime, share: float) -> datetime:
    s, e = start.astimezone(timezone.utc), end.astimezone(timezone.utc)
    return (s + (e - s) * share).astimezone(start.tzinfo)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("durations", nargs="*", help="your own durations: 72h 30d 15b 2w 1m")
    ap.add_argument("--event", help="breach, access, delete or optout: takes the durations from the table")
    ap.add_argument("--regimes", default="", help="eu,uk,in,ca,au: where the people live. Needed with --event")
    ap.add_argument("--start", required=True, help='start time, e.g. "2026/03/04 14:05" (local to --tz)')
    ap.add_argument("--tz", default=None, help="IANA zone name, e.g. Europe/London (profile key timezone, default UTC)")
    ap.add_argument("--target", type=float, default=None, help="internal target as a share of the time (profile key internal_target, default 0.5)")
    ap.add_argument("--profile", default=".crew/profile.md", help="crew profile with project facts (default .crew/profile.md; a missing file is fine)")
    a = ap.parse_args(argv)
    try:
        facts = load_profile(a.profile) if a.tz is None or a.target is None else {}
        a.tz = _pick(a.tz, facts, "timezone", str, None)
        try:
            a.target = float(_pick(a.target, facts, "internal_target", str, 0.5))
        except ValueError:
            raise Stop(f'internal_target "{facts["internal_target"]}" in the profile is not a number. Write 0.5 for half of the time.') from None
        if not 0 < a.target <= 1:
            raise Stop(f"the internal target is {a.target:g}. It has to be above 0 and at most 1. Write 0.5 for half of the time.")
        event = (a.event or "").strip().lower()
        regimes = [r.strip().lower() for r in a.regimes.split(",") if r.strip()]
        if event and event not in EVENTS:
            raise Stop(f'--event "{a.event}" is not known. It takes {", ".join(EVENTS)}.')
        if wrong := [r for r in regimes if r not in REGIMES]:
            raise Stop(f'--regimes "{", ".join(wrong)}" is not in the table. It has {", ".join(REGIMES)}. For another place find the rule, then give its duration: 72h.')
        if bool(event) != bool(regimes):
            raise Stop("--event and --regimes go together: --event breach --regimes eu,in")
        if not event and not a.durations:
            raise Stop("no duration and no --event was given.")
        start = parse_start(a.start, a.tz)
        rows = [(d, deadline(start, d)) for d in a.durations]
        table = [(r, x, deadline(start, x[1]) if x[1] else None) for r in dict.fromkeys(regimes) for x in RULES.get((r, event), [])]
    except (Stop, OverflowError) as e:
        print(f"NOTHING CALCULATED: {e}")
        return 2
    print(f"Clock started: {start.astimezone(timezone.utc).strftime(FMT)} | {start.strftime(FMT)}")
    for d, end in rows:
        tgt = target(start, end, a.target)
        print(f"{d:>5}  deadline {end.astimezone(timezone.utc).strftime(FMT)} | {end.strftime(FMT)}"
              f"  internal target {tgt.strftime(FMT)}")
    loose = False
    for r, (what, dur, rule, link, seen), end in sorted(table, key=lambda x: (x[2] is None, x[2] or start)):
        if end:
            print(f"\n{r.upper()}  {dur}  deadline {end.strftime(FMT)} | {end.astimezone(timezone.utc).strftime(FMT)}\n    internal target {target(start, end, a.target).strftime(FMT)}")
        else:
            loose = True
            print(f"\n{r.upper()}  no fixed time")
        print(f"    {what[0].upper() + what[1:]}.\n    {rule}. {link}" + ("" if seen else "\n    NOT READ AT THE SOURCE by us: open it before you rely on it."))
    for r in dict.fromkeys(regimes):
        if (r, event) not in RULES:
            loose = True
            print(f"\n{r.upper()}  NOT IN THE TABLE for {event}. That does not mean there is no deadline.")
    if table or regimes:
        print("\nThe table was read on 31 Dec 2026. Does the rule apply to you? A lawyer confirms. Your own contracts may promise less time.")
    return 1 if loose else 0


if __name__ == "__main__":
    sys.exit(main())
