"""Render dark airgap-style animated SVG cards with embedded Geist fonts."""

from __future__ import annotations

import base64
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
FONTS = ROOT / "fonts"
CONTRIB_PATH = ROOT / "contributions.json"
NPM_PATH = ROOT / "npm_downloads.json"
STATIC = os.environ.get("STATIC") == "1"

# Dark airgap x ServerOS palette
BG = "#0d0d0c"
CARD = "#141413"
SURFACE = "#1c1c1a"
INK = "#f5f5f4"
INK_2 = "#d6d3cd"
MUTE = "#8a8780"
LINE = "#262624"
LINE_2 = "#333330"
ACCENT = "#ff5714"
ACCENT_SOFT = "#2a160c"
OK = "#34d399"
OK_SOFT = "#0d261d"

SANS = "'Geist',ui-sans-serif,system-ui,-apple-system,sans-serif"
MONO = "'Geist Mono',ui-monospace,SFMono-Regular,Menlo,monospace"


def load_font_css() -> str:
    sans_b64 = base64.b64encode((FONTS / "geist-latin.woff2").read_bytes()).decode("ascii")
    mono_b64 = base64.b64encode((FONTS / "geist-mono-latin.woff2").read_bytes()).decode("ascii")
    return (
        "@font-face{font-family:'Geist';font-style:normal;font-weight:100 900;"
        f"src:url(data:font/woff2;base64,{sans_b64}) format('woff2');}}"
        "@font-face{font-family:'Geist Mono';font-style:normal;font-weight:100 900;"
        f"src:url(data:font/woff2;base64,{mono_b64}) format('woff2');}}"
    )


def anim_style(extra: str = "") -> str:
    font_css = load_font_css()
    if STATIC:
        return f"<style>{font_css}.fade-up,.tile-in,.sq{{opacity:1;transform:none}}</style>"
    return f"""<style>
  {font_css}
  @keyframes fadeUp {{
    from {{ opacity: 0; transform: translateY(10px); }}
    to {{ opacity: 1; transform: translateY(0); }}
  }}
  @keyframes tileIn {{
    0% {{ opacity: 0; transform: translateY(14px) rotate(-0.8deg); }}
    70% {{ opacity: 1; transform: translateY(-2px) rotate(0.2deg); }}
    100% {{ opacity: 1; transform: translateY(0) rotate(0); }}
  }}
  @keyframes floatCloud {{
    0%, 100% {{ transform: translateY(0px); }}
    50% {{ transform: translateY(-4px); }}
  }}
  @keyframes driftGlyph {{
    0%, 100% {{ opacity: 0.45; transform: translateY(0px); }}
    50% {{ opacity: 0.95; transform: translateY(-3px); }}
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
  .cloud-a {{ animation: floatCloud 4.6s ease-in-out infinite; }}
  .cloud-b {{ animation: floatCloud 5.4s ease-in-out 0.7s infinite; }}
  .glyph {{ animation: driftGlyph 3.4s ease-in-out infinite; }}
  .arrow-nudge {{ transform-box: fill-box; transform-origin: center; animation: nudge 2.2s ease-in-out infinite; }}
  {extra}
  @media (prefers-reduced-motion: reduce) {{
    *, *::before, *::after {{ animation: none !important; opacity: 1 !important; transform: none !important; }}
  }}
</style>"""


def pixel_cloud(cx: float, cy: float, px: float, anim_cls: str) -> str:
    """Render a pixelated orange cloud with radial dot halo matching the reference banner."""
    # 13-col x 8-row pixel silhouette
    rows = [
        ".....XXXX....",
        "....XXXXXX...",
        "...XXXXXXXX..",
        ".XXXXXXXXXXX.",
        "XXXXXXXXXXXXX",
        "XXXXXXXXXXXXX",
        "XXXXXXXXXXXXX",
        ".XXXXXXXXXXX.",
    ]
    row_colors = [
        "#ffb58f",
        "#ffa070",
        "#ff884d",
        "#ff702e",
        "#ff5e1a",
        "#ff5714",
        "#ee4a08",
        "#d93f04",
    ]
    step = px + 1.4
    w = len(rows[0]) * step
    h = len(rows) * step
    ox = cx - w / 2
    oy = cy - h / 2

    dots = []
    # Subtle radial dot-matrix halo behind the cloud
    for gx in range(-6, 7):
        for gy in range(-4, 5):
            dist = (gx * 0.75) ** 2 + gy ** 2
            if 6.5 < dist < 24:
                dx = cx + gx * step * 1.15
                dy = cy + gy * step * 1.15
                op = max(0.08, 0.35 - dist * 0.011)
                dots.append(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="1.1" fill="#8a8780" opacity="{op:.2f}"/>')

    pixels = []
    for ri, row in enumerate(rows):
        col = row_colors[ri]
        for ci, ch in enumerate(row):
            if ch == "X":
                x = ox + ci * step
                y = oy + ri * step
                pixels.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{px}" height="{px}" rx="0.8" fill="{col}"/>')

    cls = "" if STATIC else f' class="{anim_cls}"'
    return f"<g{cls}>{''.join(dots)}{''.join(pixels)}</g>"


def render_hero() -> str:
    clouds = "\n    ".join([
        pixel_cloud(64, 118, 5.2, "cloud-a"),
        pixel_cloud(190, 186, 3.2, "cloud-b"),
        pixel_cloud(736, 48, 3.6, "cloud-b"),
        pixel_cloud(772, 182, 5.0, "cloud-a"),
    ])
    glyphs = [
        (194, 34, "&lt;/&gt;", "0s"),
        (46, 70, "+", "0.5s"),
        (122, 182, "+  $_", "1.0s"),
        (652, 46, "+", "0.3s"),
        (618, 178, "=&gt;", "0.9s"),
        (736, 134, "{}", "1.4s"),
    ]
    glyph_svg = "\n    ".join(
        f'<text class="glyph" style="animation-delay:{d}" x="{x}" y="{y}" fill="{ACCENT}" font-family="{MONO}" font-size="13" font-weight="600">{g}</text>'
        for x, y, g, d in glyphs
    )
    shine = (
        ""
        if STATIC
        else """
    <linearGradient id="whiteShine" x1="-100%" y1="0%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#f5f5f4"/>
      <stop offset="42%" stop-color="#f5f5f4"/>
      <stop offset="50%" stop-color="#ffb088"/>
      <stop offset="58%" stop-color="#f5f5f4"/>
      <stop offset="100%" stop-color="#f5f5f4"/>
      <animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="2 0" dur="4.4s" repeatCount="indefinite"/>
    </linearGradient>"""
    )
    text_fill = INK if STATIC else "url(#whiteShine)"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="224" viewBox="0 0 840 224" role="img" aria-label="dhruvil x airgap">
  <defs>{shine}
    <clipPath id="heroClip"><rect width="840" height="224" rx="14"/></clipPath>
  </defs>
  {anim_style()}
  <g clip-path="url(#heroClip)">
    <rect width="840" height="224" fill="{BG}"/>
    <rect x="1" y="1" width="838" height="222" rx="13" fill="none" stroke="{LINE}" stroke-width="1.5"/>
    {clouds}
    {glyph_svg}

    <g class="fade-up" style="animation-delay:0ms">
      <text x="420" y="96" text-anchor="middle" fill="{text_fill}" font-family="{SANS}" font-size="44" font-weight="700" letter-spacing="-0.035em">dhruvil <tspan fill="{ACCENT}">×</tspan> airgap</text>
    </g>
    <g class="fade-up" style="animation-delay:110ms">
      <text x="420" y="138" text-anchor="middle" fill="{INK_2}" font-family="{SANS}" font-size="20" font-weight="600" letter-spacing="-0.02em">AI engineer shipping agent infra &amp; microVM sandboxes</text>
    </g>
    <g class="fade-up" style="animation-delay:210ms">
      <text x="420" y="172" text-anchor="middle" fill="{MUTE}" font-family="{SANS}" font-size="14" font-weight="400">1.5k+ airgap users · guild @FactoryAI · ambassador @gmi_cloud, @instabox_sh &amp; @getcontextdev</text>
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
    <rect x="1" y="1" width="266" height="3.5" rx="2" fill="{accent}"/>

    <circle cx="24" cy="24" r="4" fill="{accent}"/>{ring}
    <text x="36" y="28" fill="{accent}" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="0.06em">{tag}</text>

    <g class="arrow-nudge">
      <rect x="226" y="14" width="26" height="24" rx="6" fill="{accent_soft}"/>
      <text x="239" y="30" text-anchor="middle" fill="{accent}" font-family="{SANS}" font-size="13" font-weight="700">↗</text>
    </g>

    <text x="20" y="76" fill="{INK}" font-family="{SANS}" font-size="30" font-weight="700" letter-spacing="-0.03em">{metric}</text>
    <text x="20" y="102" fill="{INK_2}" font-family="{SANS}" font-size="14" font-weight="600">{title}</text>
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
  <rect width="840" height="176" rx="14" fill="{BG}" stroke="{LINE}" stroke-width="1.5"/>
  <text x="24" y="28" fill="{MUTE}" font-family="{MONO}" font-size="11" font-weight="600" letter-spacing="0.08em">EXECUTION PIPELINE · EVERY CALL CROSSES ONE BOUNDARY</text>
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
  {anim_style()}
  <rect width="840" height="164" rx="12" fill="{BG}" stroke="{LINE}" stroke-width="1.5"/>
  <rect x="0" y="0" width="840" height="44" rx="12" fill="{CARD}"/>
  <rect x="0" y="32" width="840" height="12" fill="{CARD}"/>
  <line x1="0" y1="44" x2="840" y2="44" stroke="{LINE}" stroke-width="1"/>
  <circle cx="24" cy="22" r="10" fill="{ACCENT}"/>
  <text x="24" y="26" text-anchor="middle" fill="#ffffff" font-family="{SANS}" font-size="11" font-weight="700">V</text>
  <text x="44" y="26" fill="{INK}" font-family="{SANS}" font-size="13" font-weight="700">Vasilije1990</text>
  <text x="132" y="26" fill="{MUTE}" font-family="{SANS}" font-size="12">Cognee Founder · commented on topoteretes/cognee#5428</text>
  <rect x="688" y="11" width="128" height="22" rx="11" fill="{OK_SOFT}" stroke="{OK}" stroke-opacity="0.35" stroke-width="1"/>
  <circle cx="702" cy="22" r="3.5" fill="{OK}">{pulse}</circle>
  <text x="758" y="26" text-anchor="middle" fill="{OK}" font-family="{MONO}" font-size="10.5" font-weight="700">APPROVED &amp; MERGED</text>
  <rect x="20" y="56" width="800" height="62" rx="8" fill="{CARD}" stroke="{LINE}" stroke-width="1"/>
  <text x="34" y="82" fill="{INK}" font-family="{SANS}" font-size="15.5" font-weight="500">“That's a super interesting observation. I would have never thought</text>
  <text x="34" y="104" fill="{INK}" font-family="{SANS}" font-size="15.5" font-weight="500">about that bug happening ever.”</text>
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

    streak = 0
    started = False
    for d in reversed(all_days):
        c = d["contributionCount"]
        if c > 0:
            streak += 1
            started = True
        elif started:
            break

    palette = ["#ebe9e3", "#ffd2bd", "#ff9b70", ACCENT, "#c93b00"]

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
    start_x = 22
    start_y = 38
    step = 15.2
    size = 9.5
    for wi, week in enumerate(weeks):
        delay = 80 + wi * 14
        for di, day in enumerate(week["contributionDays"]):
            x = start_x + wi * step
            y = start_y + di * 10.5
            fill = color_for(day["contributionCount"])
            if STATIC or day["contributionCount"] == 0:
                cells.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{size}" height="{size}" rx="2" fill="{fill}"/>')
            else:
                cells.append(
                    f'<rect class="sq" style="animation-delay:{delay + di * 8}ms" x="{x:.1f}" y="{y:.1f}" width="{size}" height="{size}" rx="2" fill="{fill}"/>'
                )

    sq_css = ".sq{opacity:0;transform-box:fill-box;transform-origin:center;animation:popSquare 0.3s cubic-bezier(0.23,1,0.32,1) forwards}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="136" viewBox="0 0 840 136" role="img" aria-label="GitHub contributions: {total} in the last year">
  {anim_style(sq_css)}
  <rect width="840" height="136" rx="12" fill="#f3f2ee" stroke="#dcd9d1" stroke-width="1.2"/>
  <text x="20" y="24" fill="#111110" font-family="{SANS}" font-size="13.5" font-weight="700">{total:,} contributions in the last year</text>
  <text x="820" y="24" text-anchor="end" fill="#64615a" font-family="{MONO}" font-size="10.5" font-weight="600">ACTIVE {active_days}D · STREAK {streak}D · BEST {max_day['contributionCount']}</text>
  <rect x="14" y="32" width="812" height="84" rx="8" fill="#fbfaf7" stroke="#dcd9d1" stroke-width="1"/>
  {"".join(cells)}
  <text x="20" y="128" fill="#64615a" font-family="{MONO}" font-size="9.5">USEAIRGAP.DEV STYLE · DHRUVIL-CODES</text>
  <text x="734" y="128" fill="#64615a" font-family="{MONO}" font-size="9.5">LESS</text>
  <rect x="766" y="120" width="8" height="8" rx="1.5" fill="{palette[0]}"/>
  <rect x="777" y="120" width="8" height="8" rx="1.5" fill="{palette[1]}"/>
  <rect x="788" y="120" width="8" height="8" rx="1.5" fill="{palette[2]}"/>
  <rect x="799" y="120" width="8" height="8" rx="1.5" fill="{palette[3]}"/>
  <rect x="810" y="120" width="8" height="8" rx="1.5" fill="{palette[4]}"/>
</svg>
"""


def render_npm_chart() -> str:
    raw = json.loads(NPM_PATH.read_text(encoding="utf-8-sig"))
    rows = raw["downloads"]
    total = sum(d["downloads"] for d in rows)
    peak = max(rows, key=lambda d: d["downloads"])
    max_v = max(1, peak["downloads"])

    x0, y0, w, h = 24.0, 42.0, 792.0, 72.0
    n = max(1, len(rows) - 1)
    pts = []
    for i, d in enumerate(rows):
        px = x0 + (i / n) * w
        py = y0 + h - (d["downloads"] / max_v) * (h - 8.0)
        pts.append((px, py, d))

    line_d = "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y, _ in pts)
    area_d = f"{line_d} L {pts[-1][0]:.1f},{y0 + h:.1f} L {pts[0][0]:.1f},{y0 + h:.1f} Z"
    peak_pt = max(pts, key=lambda p: p[2]["downloads"])

    draw_css = (
        ""
        if STATIC
        else "@keyframes drawLine{from{stroke-dashoffset:1600}to{stroke-dashoffset:0}}"
        ".npm-line{stroke-dasharray:1600;stroke-dashoffset:1600;animation:drawLine 1.4s cubic-bezier(0.23,1,0.32,1) forwards}"
    )
    pulse = (
        ""
        if STATIC
        else f'<circle cx="{peak_pt[0]:.1f}" cy="{peak_pt[1]:.1f}" r="4" fill="none" stroke="{ACCENT}" stroke-width="1.2"><animate attributeName="r" values="4;10;4" dur="2s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.8;0;0.8" dur="2s" repeatCount="indefinite"/></circle>'
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="142" viewBox="0 0 840 142" role="img" aria-label="airgap-mcp npm downloads: {total} total">
  <defs>
    <linearGradient id="npmFill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{ACCENT}" stop-opacity="0.01"/>
    </linearGradient>
  </defs>
  {anim_style(draw_css)}
  <rect width="840" height="142" rx="12" fill="#f3f2ee" stroke="#dcd9d1" stroke-width="1.2"/>
  <text x="20" y="24" fill="#111110" font-family="{SANS}" font-size="13.5" font-weight="700">airgap-mcp · {total:,} npm downloads</text>
  <text x="820" y="24" text-anchor="end" fill="#64615a" font-family="{MONO}" font-size="10.5" font-weight="600">PEAK {peak['downloads']}/DAY ({peak['day']}) · 29D</text>
  <rect x="14" y="32" width="812" height="90" rx="8" fill="#fbfaf7" stroke="#dcd9d1" stroke-width="1"/>
  <line x1="24" y1="78" x2="816" y2="78" stroke="#ebe9e3" stroke-width="1" stroke-dasharray="3 3"/>
  <path d="{area_d}" fill="url(#npmFill)"/>
  <path class="npm-line" d="{line_d}" fill="none" stroke="{ACCENT}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="{peak_pt[0]:.1f}" cy="{peak_pt[1]:.1f}" r="3.5" fill="{ACCENT}"/>{pulse}
  <text x="20" y="134" fill="#64615a" font-family="{MONO}" font-size="9.5">{rows[0]['day']} → {rows[-1]['day']}</text>
  <text x="820" y="134" text-anchor="end" fill="#64615a" font-family="{MONO}" font-size="9.5">SOURCE: API.NPMJS.ORG · USEAIRGAP.DEV STYLE</text>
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
        render_tile("OPENAI HACKATHON", "30K+", "applicants", "selected · built minutz", INK, SURFACE, 460),
        encoding="utf-8",
    )
    (ASSETS / "airgap-pipeline.svg").write_text(render_pipeline(), encoding="utf-8")
    (ASSETS / "cognee-founder.svg").write_text(render_cognee(), encoding="utf-8")
    if CONTRIB_PATH.exists():
        (ASSETS / "contrib-graph.svg").write_text(render_contrib_graph(), encoding="utf-8")
    if NPM_PATH.exists():
        (ASSETS / "npm-downloads.svg").write_text(render_npm_chart(), encoding="utf-8")
    print("Rendered all dark Geist SVG cards into", ASSETS)


if __name__ == "__main__":
    main()
