#!/usr/bin/env python3
"""Fetch live GitHub data for the profile cards — stdlib only, no dependencies.

Writes:
    data/stats.json          repositories, stars, followers, languages, totals
    data/contributions.json  52-week contribution grid with per-day counts
    data/avatar.b64         base64 JPEG of the GitHub avatar (used by the banner)

Runs in the automated workflow (.github/workflows/update-stats.yml), so the
profile numbers refresh themselves. Uses GITHUB_TOKEN when present to avoid
rate limits; falls back to unauthenticated requests locally.
"""

import base64
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request

USER = os.environ.get("GH_USER", "Shanto008SB")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
UA = "profile-stats-bot/1.0"


def get(url, binary=False):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "application/vnd.github+json" if "api.github.com" in url else "text/html,*/*",
    })
    if TOKEN and "api.github.com" in url:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    try:
        with urllib.request.urlopen(req, timeout=45) as r:
            data = r.read()
    except urllib.error.HTTPError as e:
        print(f"  !! {e.code} {url}", file=sys.stderr)
        raise
    return data if binary else data.decode("utf-8", "replace")


# ── profile + repositories ─────────────────────────────────────────────────────
def fetch_profile():
    user = json.loads(get(f"https://api.github.com/users/{USER}"))
    repos = json.loads(get(f"https://api.github.com/users/{USER}/repos?per_page=100&sort=updated"))
    repos = [r for r in repos if not r.get("fork")]

    langs = {}
    for r in repos:
        name = r.get("language") or "Other"
        langs[name] = langs.get(name, 0) + 1

    return {
        "repos": user.get("public_repos", len(repos)),
        "stars": sum(r.get("stargazers_count", 0) for r in repos),
        "followers": user.get("followers", 0),
        "following": user.get("following", 0),
        "since": int((user.get("created_at") or "2025-01-01")[:4]),
        "langs": sorted(langs.items(), key=lambda kv: (-kv[1], kv[0]))[:6],
        "top_repos": [
            {"name": r["name"], "stars": r.get("stargazers_count", 0),
             "lang": r.get("language") or "—", "url": r["html_url"]}
            for r in sorted(repos, key=lambda r: -r.get("stargazers_count", 0))[:5]
        ],
    }


# ── contribution calendar ──────────────────────────────────────────────────────
def fetch_contributions():
    """Parse GitHub's contribution graph HTML into a 52-week grid.

    Layout: each day is a <td id="contribution-day-component-COL-ROW" data-date data-level>,
    and its exact count lives in a matching <tool-tip for="contribution-day-component-COL-ROW">.
    """
    html = get(f"https://github.com/users/{USER}/contributions").replace("\n", " ")

    m = re.search(r">\s*([\d,]+)\s+contributions?\s+in the last year", html)
    total_year = int(m.group(1).replace(",", "")) if m else 0

    # attributes appear in no fixed order, so parse each <td> block on its own
    days = {}
    for block in re.findall(r"<td[^>]*ContributionCalendar-day[^>]*>", html):
        date = re.search(r'data-date="(\d{4}-\d{2}-\d{2})"', block)
        level = re.search(r'data-level="(\d)"', block)
        ident = re.search(r'id="contribution-day-component-(\d+)-(\d+)"', block)
        if not (date and level):
            continue
        key = f"{ident.group(1)}-{ident.group(2)}" if ident else ""
        days[date.group(1)] = {"l": int(level.group(1)), "n": 0, "key": key}

    tips = {}
    for c, r, text in re.findall(
            r'<tool-tip[^>]*for="contribution-day-component-(\d+)-(\d+)"[^>]*>(.*?)</tool-tip>', html, re.S):
        n = re.match(r"\s*(\d+)", text)
        tips[f"{c}-{r}"] = int(n.group(1)) if n else 0

    for date, entry in days.items():
        entry["n"] = tips.get(entry["key"], 0)

    if not days:
        raise SystemExit("could not parse the contribution calendar")

    dates = sorted(days)
    start = dt.date.fromisoformat(dates[0])
    end = dt.date.fromisoformat(dates[-1])
    start -= dt.timedelta(days=(start.weekday() + 1) % 7)   # snap back to Sunday
    end += dt.timedelta(days=(6 - ((end.weekday() + 1) % 7)))

    weeks, week = [], []
    day = start
    while day <= end:
        key = day.isoformat()
        entry = days.get(key, {"l": 0, "n": 0})
        week.append({"d": key, "l": entry["l"], "n": entry["n"]})
        if len(week) == 7:
            weeks.append(week)
            week = []
        day += dt.timedelta(days=1)
    if week:
        weeks.append(week)

    total = sum(c["n"] for w in weeks for c in w) or total_year

    return {
        "user": USER,
        "total": total_year or total,
        "start": start.isoformat(),
        "end": end.isoformat(),
        "weeks": [[c["l"] for c in w] for w in weeks],
        "counts": [[c["n"] for c in w] for w in weeks],
        "sundays": [w[0]["d"] for w in weeks],
        "updated": dt.date.today().isoformat(),
    }


# ── avatar ────────────────────────────────────────────────────────────────────
def fetch_avatar():
    try:
        raw = get(f"https://github.com/{USER}.png?size=460", binary=True)
        if len(raw) < 1000:
            raise ValueError("avatar too small")
        with open("assets/avatar.jpg", "wb") as f:
            f.write(raw)
        with open("data/avatar.b64", "w") as f:
            f.write(base64.b64encode(raw).decode())
        print(f"  avatar {len(raw)//1024} KB")
        return True
    except Exception as e:  # avatar is optional — keep the previous one
        print(f"  !! avatar skipped: {e}", file=sys.stderr)
        return False


if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    os.makedirs("assets", exist_ok=True)

    print(f"fetching data for {USER} ...")
    profile = fetch_profile()
    print(f"  repos={profile['repos']} stars={profile['stars']} followers={profile['followers']}")

    contrib = fetch_contributions()
    print(f"  contributions={contrib['total']} weeks={len(contrib['weeks'])}")

    profile["updated"] = dt.date.today().isoformat()
    json.dump(profile, open("data/stats.json", "w"), indent=1)
    json.dump(contrib, open("data/contributions.json", "w"), indent=1)
    fetch_avatar()
    print("done → data/stats.json, data/contributions.json")
