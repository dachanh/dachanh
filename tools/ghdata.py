#!/usr/bin/env python3
"""The one source of contribution data for every plate in this repository.

Reads the calendar GitHub already serves publicly at
github.com/users/<login>/contributions — no API key, no third-party service,
and no snapshot file to go stale. It is the rolling year, exactly the window
and the numbers shown on the profile page itself.
"""
import datetime
import re
import urllib.request

CELL = r"contribution-day-component-\d+-\d+"


def fetch(login):
    req = urllib.request.Request(
        f"https://github.com/users/{login}/contributions",
        headers={"User-Agent": "profile-readme-generator"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        html = r.read().decode("utf-8")

    dates = {}
    for a, b in re.findall(rf'id="({CELL})"[^>]*data-date="(\d{{4}}-\d\d-\d\d)"', html):
        dates[a] = b
    for a, b in re.findall(rf'data-date="(\d{{4}}-\d\d-\d\d)"[^>]*id="({CELL})"', html):
        dates[b] = a

    counts = {}
    for cell, n in re.findall(rf'for="({CELL})"[^>]*>(No|[\d,]+) contribution', html):
        counts[cell] = 0 if n == "No" else int(n.replace(",", ""))
    if not counts:
        raise SystemExit("could not read the contribution calendar")

    days = []
    for cell, count in counts.items():
        iso = dates.get(cell)
        if not iso:
            continue
        d = datetime.date.fromisoformat(iso)
        days.append({"date": iso, "count": count, "weekday": (d.weekday() + 1) % 7})
    days.sort(key=lambda x: x["date"])
    return days


def summarise(days):
    total = sum(d["count"] for d in days)
    active = sum(1 for d in days if d["count"] > 0)
    streak = cur = 0
    for d in days:
        cur = cur + 1 if d["count"] > 0 else 0
        streak = max(streak, cur)
    return {"days": days, "total": total, "active": active,
            "span": len(days), "streak": streak}
