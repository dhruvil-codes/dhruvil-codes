"""Render useairgap.dev-styled animated SVG cards for dhruvil-codes profile README."""

from __future__ import annotations

import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
CONTRIB_PATH = ROOT / "contributions.json"
STATIC = os.environ.get("STATIC") == "1"

# useairgap.dev palette
PAPER = "#f3f2ee"
PAPER_2 = "#ebe9e3"
CARD = "#fbfaf7"
INK = "#111110"
INK_2 = "#3b3a36"
MUTE = "#64615a"
LINE = "#dcd9d1"
LINE_2 = "#c8c4ba"
ACCENT = "#ff5714"
ACCENT_SOFT = "#ffe6da"
OK = "#2c7a4b"
OK_SOFT = "#e1f0e6"

SANS = "ui-sans-serif,system-ui,-apple-system,'Segoe UI',sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def anim_style(extra: str = "") -> str:
    if STATIC:
        return "<style>.fade-up{opacity:1;transform:none}</style>"
    return f"""<style>
  @keyframes fadeUp {{
    from {{ opacity: 0; transform: translateY(10px); }}
    to {{ opacity: 1; transform: translateY(0); }}
  }}
  @keyframes tileIn {{
    0% {{ opacity: 0; transform: translateY(14px) rotate(-0.8deg); }}
    70% {{ opacity: 1; transform: translateY(-2px) rotate(0.2deg); }}
    100% {{ opacity: 1; transform: translateY(0) rotate(0); }}
  }}
  @keyframes nudge {{
    0%, 100% {{ transform: translate(0, 0); }}
    50% {{ transform: translate(2.5px, -2.5px); }}
  }}
  @keyframes popSquare {{
    from {{ opacity: 0; transform: scale(0.4); }}
    to {{ opacity: 1; transform: scale(1); }}
  }}
  .fade-up {{ opacity: 0; animation: fadeUp 0.55s cubic-bezier(0.23,1,0.32,1) forwards; }}
  .tile-in {{ opacity: 0; transform-box: fill-box; transform-origin: center; animation: tileIn 0.65s cubic-bezier(0.23,1,0.32,1) forwards; }}
  .arrow-nudge {{ transform-box: fill-box; transform-origin: center; animation: nudge 2.2s ease-in-out infinite; }}
  {extra}
  @media (prefers-reduced-motion: reduce) {{
    *, *::before, *::after {{ animation: none !important; opacity: 1 !important; transform: none !important; }}
  }}
</style>"""


def render_hero() -> str:
    shine = (
        ""
        if STATIC
        else """
    <linearGradient id="nameShine" x1="-100%" y1="0%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#111110"/>
      <stop offset="42%" stop-color="#111110"/>
      <stop offset="50%" stop-color="#ff5714"/>
      <stop offset="58%" stop-color="#111110"/>
      <stop offset="100%" stop-color="#111110"/>
      <animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="2 0" dur="4.2s" repeatCount="indefinite"/>
    </linearGradient>"""
    )
    sweep = (
        ""
        if STATIC
        else """
    <rect x="-260" y="0" width="260" height="214" fill="url(#sweep)">
      <animate attributeName="x" from="-260" to="840" dur="5.5s" repeatCount="indefinite"/>
    </rect>"""
    )
    pulse = (
        ""
        if STATIC
        else """
    <circle cx="48" cy="39" r="4.5" fill="none" stroke="#ff5714" stroke-width="1.2">
      <animate attributeName="r" values="4.5;10;4.5" dur="1.8s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.7;0;0.7" dur="1.8s" repeatCount="indefinite"/>
    </circle>"""
    )
    name_fill = INK if STATIC else "url(#nameShine)"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="214" viewBox="0 0 840 214" role="img" aria-label="Dhruvil Mistry - AI Engineer &amp; Builder">
  <defs>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{LINE}" stroke-width="1"/>
    </pattern>
    <linearGradient id="sweep" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{ACCENT}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{ACCENT}" stop-opacity="0"/>
    </linearGradient>{shine}
    <clipPath id="cardClip"><rect x="0" y="0" width="840" height="214" rx="14"/></clipPath>
  </defs>
  {anim_style()}
  <g clip-path="url(#cardClip)">
    <rect width="840" height="214" fill="{PAPER}"/>
    <rect width="840" height="214" fill="url(#grid)" opacity="0.72"/>{sweep}
    <rect x="1" y="1" width="838" height="212" rx="13" fill="none" stroke="{LINE_2}" stroke-width="1.5"/>

    <g class="fade-up" style="animation-delay:0ms">
      <rect x="32" y="26" width="248" height="26" rx="13" fill="{CARD}" stroke="{LINE}" stroke-width="1"/>
      <circle cx="48" cy="39" r="4.5" fill="{ACCENT}"/>{pulse}
      <text x="61" y="43" fill="{INK_2}" font-family="{MONO}" font-size="11" font-weight="600" letter-spacing="0.04em">BUILDING AIRGAP · 1.5K+ USERS</text>

      <rect x="652" y="26" width="156" height="26" rx="6" fill="{ACCENT_SOFT}" stroke="{ACCENT}" stroke-opacity="0.35" stroke-width="1"/>
      <text x="730" y="43" text-anchor="middle" fill="{ACCENT}" font-family="{MONO}" font-size="11" font-weight="700">npx airgap-mcp</text>
    </g>

    <g class="fade-up" style="animation-delay:90ms">
      <text x="32" y="100" fill="{name_fill}" font-family="{SANS}" font-size="38" font-weight="800" letter-spacing="-0.03em">hey, i'm dhruvil</text>
    </g>
    <g class="fade-up" style="animation-delay:170ms">
      <text x="32" y="132" fill="{INK_2}" font-family="{SANS}" font-size="17" font-weight="500">ai engineer. builder. shipping systems that actually work.</text>
    </g>

    <line x1="32" y1="156" x2="808" y2="156" stroke="{LINE}" stroke-width="1"/>
    <g class="fade-up" style="animation-delay:240ms">
      <text x="32" y="182" fill="{MUTE}" font-family="{MONO}" font-size="12" font-weight="600">GUILD @FactoryAI   ·   AMBASSADOR @gmi_cloud · @instabox_sh · @getcontextdev</text>
    </g>
  </g>
</svg>
"""


def render_tile(
    tag: str,
    metric: str,
    title: str,
    subtitle: str,
    accent: str,
    accent_soft: str,
    delay_ms: int,
) -> str:
    ring = (
        ""
        if STATIC
        else f"""
    <circle cx="24" cy="24" r="4" fill="none" stroke="{accent}" stroke-width="1.2">
      <animate attributeName="r" values="4;10;4" dur="2.2s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.7;0;0.7" dur="2.2s" repeatCount="indefinite"/>
    </circle>"""
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="268" height="148" viewBox="0 0 268 148" role="img" aria-label="{title} - {metric}">
  {anim_style()}
  <g class="tile-in" style="animation-delay:{delay_ms}ms">
    <rect x="1" y="1" width="266" height="146" rx="12" fill="{CARD}" stroke="{LINE}" stroke-width="1.5"/>
    <rect x="1" y="1" width="266" height="4" rx="2" fill="{accent}"/>

    <circle cx="24" cy="24" r="4" fill="{accent}"/>{ring}
    <text x="36" y="28" fill="{accent}" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="0.06em">{tag}</text>

    <g class="arrow-nudge">
      <rect x="226" y="14" width="26" height="24" rx="6" fill="{accent_soft}"/>
      <text x="239" y="30" text-anchor="middle" fill="{accent}" font-family="{SANS}" font-size="13" font-weight="700">↗</text>
    </g>

    <text x="20" y="76" fill="{INK}" font-family="{SANS}" font-size="30" font-weight="800" letter-spacing="-0.03em">{metric}</text>
    <text x="20" y="102" fill="{INK}" font-family="{SANS}" font-size="14" font-weight="700">{title}</text>
    <text x="20" y="124" fill="{MUTE}" font-family="{MONO}" font-size="10.5">{subtitle}</text>
  </g>
</svg>
"""


def render_pipeline() -> str:
    packet = (
        ""
        if STATIC
        else """
  <circle cx="115" cy="88" r="5" fill="#ff5714">
    <animate attributeName="cx" values="115;318;521;725;725" keyTimes="0;0.3;0.6;0.9;1" dur="3.6s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="1;1;1;1;0" keyTimes="0;0.3;0.6;0.9;1" dur="3.6s" repeatCount="indefinite"/>
  </circle>"""
    )
    gates = [
        ("01 · INJECTION", "Injection Scan", "Before compute", ACCENT, "0;0.28;0.6;1", f"{ACCENT};{LINE};{LINE};{LINE}"),
        ("02 · SUPPLY", "Supply Audit", "Before install", ACCENT, "0;0.3;0.58;1", f"{LINE};{ACCENT};{LINE};{LINE}"),
        ("03 · SANDBOX", "MicroVM Run", "Disposable Linux", ACCENT, "0;0.55;0.62;1", f"{LINE};{LINE};{ACCENT};{LINE}"),
        ("04 · VERIFIED", "Secret Scrub", "SHA-256 receipt", OK, "0;0.82;0.92;1", f"{LINE};{LINE};{OK};{LINE}"),
    ]
    gate_svg = []
    for i, (k, title, sub, col, kt, vals) in enumerate(gates):
        x = 24 + i * 203
        anim = (
            ""
            if STATIC
            else f'<animate attributeName="stroke" values="{vals}" keyTimes="{kt}" dur="3.6s" repeatCount="indefinite"/>'
        )
        gate_svg.append(
            f"""  <g transform="translate({x},48)">
    <rect width="184" height="84" rx="10" fill="{CARD}" stroke="{LINE}" stroke-width="1.2">{anim}</rect>
    <text x="14" y="24" fill="{col}" font-family="{MONO}" font-size="11" font-weight="700">{k}</text>
    <text x="14" y="45" fill="{INK}" font-family="{SANS}" font-size="14" font-weight="700">{title}</text>
    <text x="14" y="66" fill="{MUTE}" font-family="{MONO}" font-size="10.5">{sub}</text>
  </g>"""
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="176" viewBox="0 0 840 176" role="img" aria-label="Airgap 4-gate microVM execution pipeline">
  {anim_style()}
  <rect width="840" height="176" rx="14" fill="{PAPER}" stroke="{LINE}" stroke-width="1.5"/>
  <text x="24" y="28" fill="{MUTE}" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="0.08em">EXECUTION PIPELINE · EVERY CALL CROSSES ONE BOUNDARY</text>
  <rect x="698" y="14" width="118" height="22" rx="11" fill="{OK_SOFT}" stroke="{OK}" stroke-opacity="0.35" stroke-width="1"/>
  <text x="757" y="29" text-anchor="middle" fill="{OK}" font-family="{MONO}" font-size="10.5" font-weight="700">0 HOST RUNS</text>
  <line x1="115" y1="88" x2="725" y2="88" stroke="{LINE_2}" stroke-width="2" stroke-dasharray="4 4"/>{packet}
{chr(10).join(gate_svg)}
  <text x="24" y="156" fill="{MUTE}" font-family="{MONO}" font-size="11">CLAUDE CODE · CURSOR · VS CODE · FACTORY DROID · ANTIGRAVITY</text>
</svg>
"""


def render_cognee() -> str:
    pulse = (
        ""
        if STATIC
        else '<animate attributeName="opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/>'
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="164" viewBox="0 0 840 164" role="img" aria-label="Cognee founder Vasilije1990 comment on PR #5428">
  <rect width="840" height="164" rx="12" fill="{PAPER}" stroke="{LINE}" stroke-width="1.5"/>
  <rect x="0" y="0" width="840" height="44" rx="12" fill="{PAPER_2}"/>
  <rect x="0" y="32" width="840" height="12" fill="{PAPER_2}"/>
  <line x1="0" y1="44" x2="840" y2="44" stroke="{LINE}" stroke-width="1"/>
  <circle cx="24" cy="22" r="10" fill="{ACCENT}"/>
  <text x="24" y="26" text-anchor="middle" fill="#ffffff" font-family="{SANS}" font-size="11" font-weight="700">V</text>
  <text x="44" y="26" fill="{INK}" font-family="{SANS}" font-size="13" font-weight="700">Vasilije1990</text>
  <text x="132" y="26" fill="{MUTE}" font-family="{SANS}" font-size="12">Cognee Founder · commented on topoteretes/cognee#5428</text>
  <rect x="688" y="11" width="128" height="22" rx="11" fill="{OK_SOFT}" stroke="{OK}" stroke-opacity="0.35" stroke-width="1"/>
  <circle cx="702" cy="22" r="3.5" fill="{OK}">{pulse}</circle>
  <text x="758" y="26" text-anchor="middle" fill="{OK}" font-family="{MONO}" font-size="10.5" font-weight="700">APPROVED &amp; MERGED</text>
  <rect x="20" y="56" width="800" height="62" rx="8" fill="{CARD}" stroke="{LINE}" stroke-width="1"/>
  <text x="34" y="82" fill="{INK}" font-family="{SANS}" font-size="15.5" font-weight="600">“That's a super interesting observation. I would have never thought</text>
  <text x="34" y="104" fill="{INK}" font-family="{SANS}" font-size="15.5" font-weight="600">about that bug happening ever.”</text>
  <text x="24" y="144" fill="{MUTE}" font-family="{MONO}" font-size="11.5">fix(recall): Make the skill gate fire on Chinese queries · topoteretes/cognee#5428</text>
</svg>
"""


def render_contrib_graph() -> str:
    data = json.loads(CONTRIB_PATH.read_text(encoding="utf-8"))
    cal = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    total = cal["totalContributions"]
    weeks = cal["weeks"][-52:]

    all_days = [d for w in weeks for d in w["contributionDays"]]
    active_days = sum(1 for d in all_days if d["contributionCount"] > 0)
    max_day = max(all_days, key=lambda d: d["contributionCount"], default={"contributionCount": 0})
    max_count = max(1, max_day["contributionCount"])

    # Current streak (walk backwards, allow today=0 if yesterday>0)
    streak = 0
    started = False
    for d in reversed(all_days):
        c = d["contributionCount"]
        if c > 0:
            streak += 1
            started = True
        elif started:
            break

    palette = [PAPER_2, "#ffd2bd", "#ff9b70", ACCENT, "#c93b00"]

    def color_for(c: int) -> str:
        if c == 0:
            return palette[0]
        ratio = c / max_count
        if ratio < 0.25:
            return palette[1]
        if ratio < 0.5:
            return palette[2]
        if ratio < 0.78:
            return palette[3]
        return palette[4]

    cells = []
    start_x = 24
    start_y = 52
    step = 15
    size = 11.5
    for wi, week in enumerate(weeks):
        delay = 120 + wi * 18
        for di, day in enumerate(week["contributionDays"]):
            x = start_x + wi * step
            y = start_y + di * step
            fill = color_for(day["contributionCount"])
            if STATIC or day["contributionCount"] == 0:
                cells.append(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="2.5" fill="{fill}"/>')
            else:
                cells.append(
                    f'<rect class="sq" style="animation-delay:{delay + di * 10}ms" x="{x}" y="{y}" width="{size}" height="{size}" rx="2.5" fill="{fill}"/>'
                )

    sq_css = ".sq{opacity:0;transform-box:fill-box;transform-origin:center;animation:popSquare 0.35s cubic-bezier(0.23,1,0.32,1) forwards}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="196" viewBox="0 0 840 196" role="img" aria-label="GitHub contributions: {total} in the last year">
  {anim_style(sq_css)}
  <rect width="840" height="196" rx="14" fill="{PAPER}" stroke="{LINE}" stroke-width="1.5"/>
  <text x="24" y="30" fill="{INK}" font-family="{SANS}" font-size="15" font-weight="800">{total:,} contributions in the last year</text>
  <text x="816" y="30" text-anchor="end" fill="{MUTE}" font-family="{MONO}" font-size="11" font-weight="600">ACTIVE DAYS {active_days} · STREAK {streak}D · BEST {max_day['contributionCount']}</text>
  <rect x="16" y="42" width="808" height="122" rx="10" fill="{CARD}" stroke="{LINE}" stroke-width="1"/>
  {"".join(cells)}
  <text x="24" y="182" fill="{MUTE}" font-family="{MONO}" font-size="10.5">AUTO-REFRESHED DAILY · GITHUB.COM/DHRUVIL-CODES</text>
  <text x="720" y="182" fill="{MUTE}" font-family="{MONO}" font-size="10.5">LESS</text>
  <rect x="754" y="173" width="10" height="10" rx="2" fill="{palette[0]}"/>
  <rect x="767" y="173" width="10" height="10" rx="2" fill="{palette[1]}"/>
  <rect x="780" y="173" width="10" height="10" rx="2" fill="{palette[2]}"/>
  <rect x="793" y="173" width="10" height="10" rx="2" fill="{palette[3]}"/>
  <rect x="806" y="173" width="10" height="10" rx="2" fill="{palette[4]}"/>
</svg>
"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "hero-banner.svg").write_text(render_hero(), encoding="utf-8")
    (ASSETS / "tile-airgap.svg").write_text(
        render_tile("CURRENTLY BUILDING", "1.5K+", "airgap", "Rust MCP · useairgap.dev", ACCENT, ACCENT_SOFT, 220),
        encoding="utf-8",
    )
    (ASSETS / "tile-oss.svg").write_text(
        render_tile("OPEN SOURCE", "12+", "merged PRs", "tinker-cloud · cognee · pi", OK, OK_SOFT, 340),
        encoding="utf-8",
    )
    (ASSETS / "tile-hackathon.svg").write_text(
        render_tile("OPENAI HACKATHON", "30K+", "applicants", "selected · built minutz", INK, PAPER_2, 460),
        encoding="utf-8",
    )
    (ASSETS / "airgap-pipeline.svg").write_text(render_pipeline(), encoding="utf-8")
    (ASSETS / "cognee-founder.svg").write_text(render_cognee(), encoding="utf-8")
    if CONTRIB_PATH.exists():
        (ASSETS / "contrib-graph.svg").write_text(render_contrib_graph(), encoding="utf-8")
    print("Rendered all SVG cards into", ASSETS)


if __name__ == "__main__":
    main()
