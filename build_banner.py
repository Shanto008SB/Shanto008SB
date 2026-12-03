#!/usr/bin/env python3
"""Generate the profile banner (dark + light) for Shanto Bormon.

Uses the GitHub avatar as a circular portrait. Embedding is automatic:
  * if data/avatar.b64 exists  -> avatar is embedded in the SVG (works even before upload)
  * else                       -> the SVG references assets/avatar.jpg
Run `python3 fetch_stats.py` once to download the avatar and create data/avatar.b64.
"""

import base64
import os

W, H = 1280, 340
AVATAR_CX, AVATAR_CY, AVATAR_R = 1152, 118, 58

THEMES = {
    "dark": {
        "bg1": "#0B1220", "bg2": "#0F1A2B",
        "border": "#1E293B", "grid": "#1B2637",
        "text": "#F1F5F9", "sub": "#9FB0C6", "muted": "#6B7C93",
        "accent": "#34D399", "accent2": "#38BDF8",
        "chip": "#132033", "chipb": "#22314A",
        "halo": "0.16",
    },
    "light": {
        "bg1": "#FFFFFF", "bg2": "#F4F8FB",
        "border": "#E2E8F0", "grid": "#EDF1F6",
        "text": "#0F172A", "sub": "#475569", "muted": "#64748B",
        "accent": "#0D9488", "accent2": "#0284C7",
        "chip": "#F1F5F9", "chipb": "#DDE5EE",
        "halo": "0.10",
    },
}

MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'DejaVu Sans Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"

STATS = {
    "location": "Dhaka, Bangladesh",
    "focus": "Web Pen Testing · Bug Bounty",
    "disclosed": "3 reports · 1 patched",
    "rank": "RedReaper 37 / 369",
}


def avatar_href():
    """Prefer the embedded copy so the SVG renders before assets/avatar.jpg is uploaded."""
    b64_path = "data/avatar.b64"
    if os.path.exists(b64_path):
        data = open(b64_path).read().strip()
        return "data:image/jpeg;base64," + data
    return "assets/avatar.jpg"


def banner(theme):
    c = THEMES[theme]
    o = []
    a = o.append

    a(f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" role="img" aria-label="Shanto Bormon — Cyber Security Researcher">
  <title>Shanto Bormon — Cyber Security Researcher</title>
  <desc>Profile banner: circular GitHub avatar, name, role, location, focus areas, disclosures and ranking.</desc>

  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{c['bg1']}"/>
      <stop offset="1" stop-color="{c['bg2']}"/>
    </linearGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{c['accent']}"/>
      <stop offset="1" stop-color="{c['accent2']}"/>
    </linearGradient>
    <radialGradient id="halo" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{c['accent']}" stop-opacity="{c['halo']}"/>
      <stop offset="1" stop-color="{c['accent']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="1" cy="1" r="1" fill="{c['grid']}"/>
    </pattern>
    <clipPath id="frame"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16"/></clipPath>
    <clipPath id="avClip"><circle cx="{AVATAR_CX}" cy="{AVATAR_CY}" r="{AVATAR_R}"/></clipPath>
  </defs>

  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <rect width="{W}" height="{H}" fill="url(#dots)" opacity="0.5"/>
    <circle cx="{W-60}" cy="-40" r="320" fill="url(#halo)"/>
    <circle cx="90" cy="{H+40}" r="260" fill="url(#halo)" opacity="0.6"/>

    <!-- avatar -->
    <circle cx="{AVATAR_CX}" cy="{AVATAR_CY}" r="{AVATAR_R+9}" fill="none" stroke="{c['accent']}" stroke-opacity="0.45" stroke-width="1.5"/>
    <circle cx="{AVATAR_CX}" cy="{AVATAR_CY}" r="{AVATAR_R+4}" fill="none" stroke="{c['accent']}" stroke-opacity="0.18" stroke-width="1"/>
    <image x="{AVATAR_CX-AVATAR_R}" y="{AVATAR_CY-AVATAR_R}" width="{AVATAR_R*2}" height="{AVATAR_R*2}"
           clip-path="url(#avClip)" preserveAspectRatio="xMidYMid slice" xlink:href="{avatar_href()}" href="{avatar_href()}"/>
    <circle cx="{AVATAR_CX+AVATAR_R-8}" cy="{AVATAR_CY+AVATAR_R-10}" r="9" fill="{c['bg1']}" stroke="{c['accent']}" stroke-width="1.5"/>
    <circle cx="{AVATAR_CX+AVATAR_R-8}" cy="{AVATAR_CY+AVATAR_R-10}" r="4" fill="{c['accent']}"/>

    <!-- name block -->
    <rect x="56" y="78" width="3.5" height="66" rx="1.75" fill="url(#accent)"/>
    <text x="78" y="112" font-family="{SANS}" font-size="52" font-weight="700" fill="{c['text']}" letter-spacing="-1.4">Shanto Bormon</text>
    <text x="78" y="146" font-family="{SANS}" font-size="17" fill="{c['sub']}">Cyber Security Researcher — Web Application Penetration Testing &amp; Ethical Bug Hunting</text>

    <!-- chips -->
    <rect x="78" y="160" width="142" height="26" rx="13" fill="{c['chip']}" stroke="{c['chipb']}"/>
    <circle cx="96" cy="173" r="3.2" fill="{c['accent']}"/>
    <text x="106" y="177" font-family="{MONO}" font-size="11" fill="{c['sub']}" letter-spacing="1.1">OPEN TO WORK</text>

    <rect x="230" y="160" width="184" height="26" rx="13" fill="{c['chip']}" stroke="{c['chipb']}"/>
    <text x="244" y="177" font-family="{MONO}" font-size="11" fill="{c['sub']}" letter-spacing="1.1">OWASP TOP 10 · API SEC</text>

    <rect x="424" y="160" width="120" height="26" rx="13" fill="{c['chip']}" stroke="{c['chipb']}"/>
    <text x="438" y="177" font-family="{MONO}" font-size="11" fill="{c['sub']}" letter-spacing="1.1">GUARDIAN_X</text>

    <line x1="56" y1="216" x2="{W-56}" y2="216" stroke="{c['border']}"/>
''')

    meta = [
        (56, "LOCATION", STATS["location"]),
        (330, "FOCUS", STATS["focus"]),
        (700, "DISCLOSED", STATS["disclosed"]),
        (960, "RANKING", STATS["rank"]),
    ]
    for x, k, v in meta:
        a(f'''    <text x="{x}" y="244" font-family="{MONO}" font-size="11" fill="{c['muted']}" letter-spacing="1.8">{k}</text>
    <text x="{x}" y="268" font-family="{SANS}" font-size="15.5" fill="{c['text']}">{v}</text>
''')

    a(f'''    <text x="56" y="304" font-family="{MONO}" font-size="12.5" letter-spacing="0.3">
      <tspan fill="{c['muted']}">portfolio </tspan><tspan fill="{c['accent']}">shantobormon.dpdns.org</tspan>
      <tspan fill="{c['border']}">   |   </tspan><tspan fill="{c['muted']}">github </tspan><tspan fill="{c['accent']}">github.com/Shanto008SB</tspan>
      <tspan fill="{c['border']}">   |   </tspan><tspan fill="{c['muted']}">email </tspan><tspan fill="{c['accent']}">shantob497@gmail.com</tspan>
    </text>
  </g>

  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" stroke="{c['border']}" stroke-width="1.5"/>
</svg>
''')
    return "".join(o)


if __name__ == "__main__":
    os.makedirs("assets", exist_ok=True)
    for t in ("dark", "light"):
        open(f"assets/banner-{t}.svg", "w").write(banner(t))
        print("wrote", f"assets/banner-{t}.svg")
