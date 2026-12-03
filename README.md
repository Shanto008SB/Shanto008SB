<div align="center">

<!-- ── banner (auto-switches with the GitHub theme) ─────────────────────── -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
  <img src="./assets/banner-light.svg" alt="Shanto Bormon — Cyber Security Researcher, web application penetration testing and ethical bug hunting" width="100%">
</picture>

<br />

<a href="https://shantobormon.dpdns.org/"><img src="https://img.shields.io/badge/Portfolio-Visit-0D9488?style=for-the-badge&labelColor=0F172A" alt="Portfolio"></a>
<a href="mailto:shantob497@gmail.com"><img src="https://img.shields.io/badge/Email-Contact-334155?style=for-the-badge&labelColor=0F172A" alt="Email"></a>
<a href="https://github.com/Shanto008SB?tab=repositories"><img src="https://img.shields.io/badge/Repositories-Browse-334155?style=for-the-badge&labelColor=0F172A" alt="Repositories"></a>
<a href="https://wa.me/8801310135826"><img src="https://img.shields.io/badge/WhatsApp-Chat-0D9488?style=for-the-badge&labelColor=0F172A" alt="WhatsApp"></a>

</div>

<br />

<!-- ── terminal strip ───────────────────────────────────────────────────── -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/terminal-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/terminal-light.svg">
  <img src="./assets/terminal-light.svg" alt="Terminal: whoami, focus and disclosures" width="100%">
</picture>

## 👤 About

I'm a cyber security researcher based in Dhaka, Bangladesh, focused on **web application penetration
testing** and **ethical bug hunting**. I test web applications and APIs for the classes of weakness that
actually get exploited — broken access control, injection, authentication and session flaws, and
sensitive-data exposure — then work with engineering teams until the fix reaches production.

Alongside assessments, I build small Python tools that make reconnaissance and reporting repeatable
instead of ad-hoc, and I serve as Joint Secretary of my university's Cyber Security Club. Every finding
I have reported went through coordinated disclosure: authorised scope, minimal proof of concept, no
user data retained.

<table>
<tr><td><b>Currently</b></td><td>B.Sc. in Computer Science &amp; Engineering — Dhaka International University</td></tr>
<tr><td><b>Focus</b></td><td>Web app &amp; API security testing · OWASP Top 10 · Python security automation</td></tr>
<tr><td><b>Community</b></td><td>Joint Secretary, Cyber Security Club</td></tr>
<tr><td><b>Open to</b></td><td>Security assessments · disclosure coordination · research collaboration</td></tr>
</table>

## 📊 Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/stats-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/stats-light.svg">
  <img src="./assets/stats-light.svg" alt="GitHub statistics — monthly contributions, repositories, stars, followers" width="100%">
</picture>

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/heatmap-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/heatmap-light.svg">
  <img src="./assets/heatmap-light.svg" alt="Contribution activity over the last 12 months" width="100%">
</picture>

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/langs-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/langs-light.svg">
  <img src="./assets/langs-light.svg" alt="Most used languages" width="100%">
</picture>

<p align="center"><sub><em>All charts are generated from live GitHub data and refresh automatically every day.</em></sub></p>

## 🛠️ Selected work

| Project | What it does | Stack |
| :--- | :--- | :--- |
| **[GX-JWT-Editor](https://github.com/Shanto008SB/GX-JWT-Editor)** | Burp Suite extension to decode, edit and re-encode JWT headers and payloads during authorised testing | `Python` `Burp API` `JWT` |
| **[WIP-008](https://github.com/Shanto008SB/WIP-008)** | Domain reconnaissance suite: subdomain discovery, live-host verification, WAF fingerprinting, exportable reports | `Python` `Recon` `Reporting` |
| **[Hacker_Kal_AI](https://github.com/Shanto008SB/Hacker_Kal_AI)** | Bug bounty workflow assistant with structured phases, tool recommendations and command templates | `HTML` `JavaScript` |
| **[AstroMind](https://github.com/Shanto008SB/AstroMind)** | Dual-station edge-AI health monitoring suite with ground mission control — NASA Space Apps Challenge | `Python` `Edge AI` |
| **[penetration-testing-guide](https://github.com/Shanto008SB/penetration-testing-guide)** | Practical methodology notes on web application testing, from recon to reporting | `Docs` |
| **[Steps-of-XSS-SQLI](https://github.com/Shanto008SB/Steps-of-XSS-SQLI)** | Step-by-step exploitation walkthroughs for XSS and SQL injection in lab environments | `Docs` |

## 🛡️ Security disclosures

| Severity | Target | Finding | Status |
| :--- | :--- | :--- | :--- |
| **🔴 High** | Hopenity (VDP) | JWT token leakage through a public API endpoint, leading to account takeover | `ACCEPTED` |
| **🟢 Medium** | geotjek.dk | Cross-site scripting, verified and patched upstream — [report #4371292](https://www.openbugbounty.org/reports/4371292/) | `PATCHED` |
| **🟡 P5** | Just Eat Takeaway | Internal IP and perimeter metadata disclosure, triaged under VRT sensitive-data exposure | `TRIAGED` |

<details>
<summary><b>&nbsp;▸ cat disclosure_policy.md</b></summary>

<br />

```text
01  Recon, enumerate, map the attack surface — inside scope only
02  Verify impact. Never touch real user data.
03  Build a minimal, safe proof-of-concept
04  Report privately, coordinate a fix window
05  Retest after the patch. Publish only when permitted.
```

No unlawful access. No data exfiltration. No public 0-day dumping.

</details>

## 🧰 Skills

<table>
<tr>
<td width="33%" valign="top">

**`ASSESSMENT`**

`Web app penetration testing`<br>
`OWASP Top 10`<br>
`API security review`<br>
`Broken access control`<br>
`Auth & session logic`<br>
`Recon & OSINT`

</td>
<td width="33%" valign="top">

**`TOOLING`**

`Burp Suite`<br>
`OWASP ZAP`<br>
`Nmap`<br>
`Metasploit`<br>
`Kali Linux`<br>
`Bugcrowd` · `OpenBugBounty`

</td>
<td width="34%" valign="top">

**`ENGINEERING`**

`Python`<br>
`Bash`<br>
`JavaScript`<br>
`HTML / CSS`<br>
`Git`<br>
`Automation & tooling`

</td>
</tr>
</table>

## 🎖️ Credentials

| Certification / recognition | Issuer | Detail |
| :--- | :--- | :--- |
| Complete Web Penetration Testing | Red Team Leaders | `ACCREDITED` |
| Ethical Hacker | Cisco Networking Academy | Oct 2026 · ID `1e9972dd` |
| RedReaper Qualification 2026 | RedReaper | Rank **37 / 369** · 36 flags |
| Joint Secretary | Cyber Security Club | `LEADERSHIP` |

<a href="https://shantobormon.dpdns.org/certificates.html">→ All 16 certifications and achievements</a>

## 📡 Connect

<table>
<tr>
<td width="50%" valign="top">

**Email**<br>
[shantob497@gmail.com](mailto:shantob497@gmail.com)

**Website**<br>
[shantobormon.dpdns.org](https://shantobormon.dpdns.org/)

</td>
<td width="50%" valign="top">

**GitHub**<br>
[github.com/Shanto008SB](https://github.com/Shanto008SB)

**WhatsApp**<br>
[+880 1310 135826](https://wa.me/8801310135826)

</td>
</tr>
</table>

<div align="center">
<br />

```console
guardian_x@kali:~$ echo "found a vulnerability in one of my projects?"
found a vulnerability in one of my projects?
guardian_x@kali:~$ echo "→ report it privately first. coordinated disclosure only."
→ report it privately first. coordinated disclosure only.
```

<sub>© Shanto Bormon · Guardian_X — Dhaka, Bangladesh</sub>

<br /><br />

<img src="https://komarev.com/ghpvc/?username=Shanto008SB&style=for-the-badge&color=0D9488&label=PROFILE+VIEWS" alt="Profile views">

</div>
