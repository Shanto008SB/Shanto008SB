#!/usr/bin/env python3
"""Render the profile cards from data/stats.json + data/contributions.json.

Design notes
------------
* Cards are FULL WIDTH (990px). Side-by-side 495px cards looked tiny once GitHub
  scaled the README to the viewport, so every card now owns a full row with a
  much larger type scale.
* A little "hacker" flavour: mono labels, corner brackets, a live dot and a
  glowing gradient accent bar.

    python3 fetch_stats.py    # refresh data/*.json from GitHub
    python3 build_cards.py    # re-render assets/*.svg
"""

import datetime as dt
import json
import os

OUT = "assets"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'DejaVu Sans Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

W = 990

THEMES = {
    "dark": {
        "bg": "#0E1624", "bg2": "#0B121D", "border": "#22314A",
        "text": "#F1F5F9", "sub": "#B6C4D6", "muted": "#8497AD",
        "accent": "#34D399", "accent2": "#38BDF8", "track": "#1A2637",
        "glow": "0.55",
        "lv": ["#1A2637", "#0F4633", "#167a52", "#22c07f", "#5CF5B6"],
    },
    "light": {
        "bg": "#FFFFFF", "bg2": "#F7FAFC", "border": "#DDE5EE",
        "text": "#0B1220", "sub": "#41506A", "muted": "#6B7A90",
        "accent": "#0D9488", "accent2": "#0284C7", "track": "#EDF2F7",
        "glow": "0.35",
        "lv": ["#EDF2F7", "#BFF0E2", "#6FD9BE", "#2BB08F", "#0D9488"],
    },
}


def load():
    return json.load(open("data/stats.json")), json.load(open("data/contributions.json"))


def head(w, h, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'fill="none" role="img" aria-label="{label}"><title>{label}</title>\n')


def shell(c, w, h, r=14):
    """Card background, gradient accent bar, corner brackets, dotted grid."""
    s = f'<defs>'
    s += f'<linearGradient id="ab{w}{h}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c["accent"]}"/><stop offset="1" stop-color="{c["accent2"]}"/></linearGradient>'
    s += f'<linearGradient id="bg{w}{h}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["bg"]}"/><stop offset="1" stop-color="{c["bg2"]}"/></linearGradient>'
    s += f'<pattern id="dots{w}{h}" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="{c["border"]}" opacity="0.55"/></pattern>'
    s += '</defs>\n'
    s += f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="{r}" fill="url(#bg{w}{h})" stroke="{c["border"]}"/>\n'
    s += f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="{r}" fill="url(#dots{w}{h})"/>\n'
    s += f'<rect x="1" y="1" width="{w-2}" height="4" rx="2" fill="url(#ab{w}{h})"/>\n'
    # corner brackets
    b, m, L = c["accent"], 12, 16
    s += f'<path d="M{m} {m+L} V{m} H{m+L}" stroke="{b}" stroke-opacity="0.55" stroke-width="2" fill="none"/>\n'
    s += f'<path d="M{w-m-L} {m} H{w-m} V{m+L}" stroke="{b}" stroke-opacity="0.55" stroke-width="2" fill="none"/>\n'
    s += f'<path d="M{m} {h-m-L} V{h-m} H{m+L}" stroke="{b}" stroke-opacity="0.35" stroke-width="2" fill="none"/>\n'
    s += f'<path d="M{w-m-L} {h-m} H{w-m} V{h-m-L}" stroke="{b}" stroke-opacity="0.35" stroke-width="2" fill="none"/>\n'
    return s


def header(c, w, title, right="LIVE", size=13):
    s = f'<text x="34" y="50" font-family="{MONO}" font-size="{size}" fill="{c["sub"]}" letter-spacing="2.6">{title}</text>\n'
    s += f'<circle cx="{w-40}" cy="45" r="4.5" fill="{c["accent"]}"/>\n'
    s += f'<text x="{w-52}" y="50" font-family="{MONO}" font-size="12" fill="{c["accent"]}" text-anchor="end" letter-spacing="2">{right}</text>\n'
    s += f'<line x1="34" y1="66" x2="{w-34}" y2="66" stroke="{c["border"]}"/>\n'
    return s


def monthly_totals(contrib):
    months = {}
    for wi, week in enumerate(contrib.get("counts", [])):
        sun = contrib["sundays"][wi]
        if not sun:
            continue
        for day in range(7):
            d = dt.date.fromisoformat(sun) + dt.timedelta(days=day)
            key = f"{d.year}-{d.month:02d}"
            months[key] = months.get(key, 0) + week[day]
    ordered = sorted(months)[-12:]
    return ordered, [months[m] for m in ordered]


# ── 01 · stats card ──────────────────────────────────────────────────────────
def stats_card(theme, stats, contrib):
    c = THEMES[theme]
    H = 300
    s = head(W, H, "Shanto Bormon — GitHub statistics")
    s += shell(c, W, H)
    s += header(c, W, "GITHUB_STATS", "LIVE")
    s += f'<text x="34" y="92" font-family="{MONO}" font-size="11.5" fill="{c["muted"]}" letter-spacing="2.2">MONTHLY CONTRIBUTIONS</text>\n'

    keys, values = monthly_totals(contrib)
    peak = max(values) if values and max(values) else 1
    base_y, plot_h = 176, 66
    colw = (W - 68) / max(len(values), 1)
    barw = min(30, colw * 0.5)

    s += f'<line x1="34" y1="{base_y}" x2="{W-34}" y2="{base_y}" stroke="{c["border"]}"/>\n'
    for i, v in enumerate(values):
        x = 34 + i * colw + (colw - barw) / 2
        h = max(4, plot_h * v / peak)
        fill = c["accent"] if (v and v == peak) else (c["accent2"] if v else c["track"])
        s += (f'<rect x="{x:.1f}" y="{base_y-h:.1f}" width="{barw:.1f}" height="{h:.1f}" rx="3" fill="{fill}"/>\n')
        if v:
            s += (f'<text x="{x+barw/2:.1f}" y="{base_y-h-8:.1f}" font-family="{MONO}" font-size="11.5" '
                  f'fill="{c["sub"]}" text-anchor="middle">{v}</text>\n')
        s += (f'<text x="{x+barw/2:.1f}" y="{base_y+22}" font-family="{MONO}" font-size="11.5" '
              f'fill="{c["muted"]}" text-anchor="middle">{MONTHS[int(keys[i][5:7])-1]}</text>\n')

    # metrics row
    metrics = [
        ("PUBLIC_REPOS", str(stats.get("repos", 0))),
        ("TOTAL_STARS", str(stats.get("stars", 0))),
        ("FOLLOWERS", str(stats.get("followers", 0))),
        ("CONTRIBUTIONS", str(contrib.get("total", 0))),
    ]
    s += f'<line x1="34" y1="220" x2="{W-34}" y2="220" stroke="{c["border"]}"/>\n'
    cellw = (W - 68) / 4
    for i, (k, v) in enumerate(metrics):
        x = 34 + i * cellw
        s += f'<text x="{x}" y="250" font-family="{MONO}" font-size="11" fill="{c["muted"]}" letter-spacing="1.8">{k}</text>\n'
        s += f'<text x="{x}" y="284" font-family="{SANS}" font-size="32" font-weight="700" fill="{c["text"]}">{v}</text>\n'
        if i:
            s += f'<line x1="{x-22}" y1="232" x2="{x-22}" y2="288" stroke="{c["border"]}"/>\n'

    s += "</svg>\n"
    return s


# ── 02 · languages ───────────────────────────────────────────────────────────
def langs_card(theme, stats):
    c = THEMES[theme]
    H = 300
    raw = [tuple(x) for x in stats.get("langs", [])]
    raw.sort(key=lambda kv: (kv[0] == "Other", -kv[1], kv[0]))
    langs = raw[:6]
    total = sum(n for _, n in raw) or 1

    s = head(W, H, "Most used languages")
    s += shell(c, W, H)
    s += header(c, W, "TOP_LANGUAGES", f"{len(raw)} LANGS")

    barw = W - 68 - 120 - 60
    shades = [c["accent"], c["accent"], c["accent2"], c["accent2"], c["muted"]]
    y = 100
    for i, (name, n) in enumerate(langs):
        pct = n / total
        s += f'<text x="34" y="{y+5}" font-family="{MONO}" font-size="14" fill="{c["sub"]}">{name}</text>\n'
        s += f'<rect x="154" y="{y-6}" width="{barw}" height="10" rx="5" fill="{c["track"]}"/>\n'
        s += f'<rect x="154" y="{y-6}" width="{max(8, barw*pct):.1f}" height="10" rx="5" fill="{shades[i % 5]}"/>\n'
        s += f'<text x="{W-34}" y="{y+5}" font-family="{MONO}" font-size="13.5" fill="{c["sub"]}" text-anchor="end">{pct*100:.0f}%</text>\n'
        y += 32

    s += "</svg>\n"
    return s


# ── 03 · heatmap ─────────────────────────────────────────────────────────────
def heatmap(theme, contrib):
    c = THEMES[theme]
    weeks = contrib["weeks"]
    n = len(weeks)
    gap = 3.0
    left, top = 56, 92
    cell = (W - left - 30 - n * gap) / n
    H = int(top + 7 * (cell + gap) + 52)

    s = head(W, H, "Contribution activity — last 12 months")
    s += shell(c, W, H)
    s += f'<text x="34" y="50" font-family="{MONO}" font-size="13" fill="{c["sub"]}" letter-spacing="2.6">CONTRIBUTION_ACTIVITY</text>\n'
    s += (f'<text x="{W-34}" y="50" font-family="{SANS}" font-size="13.5" fill="{c["sub"]}" text-anchor="end">'
          f'{contrib.get("total", 0)} contributions in the last year</text>\n')
    s += f'<line x1="34" y1="66" x2="{W-34}" y2="66" stroke="{c["border"]}"/>\n'

    last_month, last_x = None, -999.0
    for wi, sun in enumerate(contrib["sundays"]):
        if not sun:
            continue
        m = sun[:7]
        if m != last_month:
            last_month = m
            x = left + wi * (cell + gap)
            if x - last_x >= 40:
                s += (f'<text x="{x:.1f}" y="{top-12:.1f}" font-family="{MONO}" font-size="11.5" '
                      f'fill="{c["muted"]}">{MONTHS[int(sun[5:7])-1]}</text>\n')
                last_x = x

    for i, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        y = top + i * (cell + gap) + cell - 3
        s += f'<text x="26" y="{y:.1f}" font-family="{MONO}" font-size="11" fill="{c["muted"]}">{name}</text>\n'

    for wi, week in enumerate(weeks):
        for di, lvl in enumerate(week):
            s += (f'<rect x="{left + wi*(cell+gap):.1f}" y="{top + di*(cell+gap):.1f}" '
                  f'width="{cell:.1f}" height="{cell:.1f}" rx="3" fill="{c["lv"][min(lvl,4)]}"/>\n')

    ly = H - 24
    s += f'<text x="34" y="{ly+5}" font-family="{MONO}" font-size="11" fill="{c["muted"]}" letter-spacing="1.4">LESS</text>\n'
    for i in range(5):
        s += (f'<rect x="{76 + i*(cell+3):.1f}" y="{ly-6}" width="{cell:.1f}" height="{cell:.1f}" '
              f'rx="3" fill="{c["lv"][i]}"/>\n')
    s += f'<text x="{76 + 5*(cell+3) + 8:.1f}" y="{ly+5}" font-family="{MONO}" font-size="11" fill="{c["muted"]}" letter-spacing="1.4">MORE</text>\n'
    s += (f'<text x="{W-34}" y="{ly+5}" font-family="{MONO}" font-size="10.5" fill="{c["muted"]}" '
          f'text-anchor="end" letter-spacing="1.4">UPDATED {contrib.get("updated", "")}</text>\n')
    s += "</svg>\n"
    return s


# ── 04 · terminal strip (the "hacker" flavour, readable size) ────────────────
def terminal_strip(theme):
    c = THEMES[theme]
    H = 258
    lines = [
        ("$ whoami", "shanto bormon  ·  cyber security researcher"),
        ("$ cat focus.txt", "web app pentesting · bug bounty · python automation"),
        ("$ ls disclosures/", "hopenity-jwt-ato.md   geotjek-xss.md   justeat-ip-disclosure.md"),
    ]
    s = head(W, H, "Terminal")
    s += shell(c, W, H, 12)
    # title bar
    s += f'<rect x="1" y="1" width="{W-2}" height="40" rx="12" fill="{c["track"]}" opacity="0.85"/>\n'
    s += f'<rect x="1" y="30" width="{W-2}" height="11" fill="{c["track"]}" opacity="0.85"/>\n'
    s += f'<circle cx="28" cy="21" r="5.5" fill="#FF5F57"/><circle cx="48" cy="21" r="5.5" fill="#FEBC2E"/><circle cx="68" cy="21" r="5.5" fill="#28C840"/>\n'
    s += f'<text x="92" y="26" font-family="{MONO}" font-size="12.5" fill="{c["muted"]}" letter-spacing="0.6">guardian_x@kali: ~/profile</text>\n'
    s += f'<line x1="34" y1="41" x2="{W-34}" y2="41" stroke="{c["border"]}"/>\n'

    y = 74
    for cmd, out in lines:
        s += f'<text x="34" y="{y}" font-family="{MONO}" font-size="14.5" fill="{c["accent"]}">{cmd}</text>\n'
        s += f'<text x="34" y="{y+24}" font-family="{MONO}" font-size="14" fill="{c["sub"]}">{out}</text>\n'
        y += 48

    s += f'<text x="34" y="{H-22}" font-family="{MONO}" font-size="14.5" fill="{c["accent"]}">$ </text>\n'
    s += (f'<rect x="52" y="{H-34}" width="9" height="16" rx="1.5" fill="{c["accent"]}" opacity="0.9"/>\n')
    s += "</svg>\n"
    return s


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    stats, contrib = load()
    for t in ("dark", "light"):
        open(f"{OUT}/stats-{t}.svg", "w").write(stats_card(t, stats, contrib))
        open(f"{OUT}/langs-{t}.svg", "w").write(langs_card(t, stats))
        open(f"{OUT}/heatmap-{t}.svg", "w").write(heatmap(t, contrib))
        open(f"{OUT}/terminal-{t}.svg", "w").write(terminal_strip(t))
        print("rendered", t)
