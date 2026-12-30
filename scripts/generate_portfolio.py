#!/usr/bin/env python3
"""Generate animated SVG portfolio cards and README.md from projects.json."""

import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(ROOT, "assets")
CONFIG_PATH = os.path.join(ROOT, "projects.json")
README_PATH = os.path.join(ROOT, "README.md")

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def render_hero(profile: dict) -> str:
    dots = []
    for row in range(8):
        for col in range(9):
            cx = 682 + col * 20
            cy = 30 + row * 20
            dist = ((col - 6) ** 2 + (row - 3.5) ** 2) ** 0.5
            op = max(0.10, min(0.85, 0.9 - dist * 0.13))
            delay = ((row + col) % 7) * 0.35
            dots.append(
                f'<circle cx="{cx}" cy="{cy}" r="2.2" fill="#e6edf3" '
                f'opacity="{op:.2f}" class="dot" style="animation-delay:{delay:.2f}s"/>'
            )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="225" viewBox="0 0 880 225" fill="none">
  <defs>
    <linearGradient id="heroBg" x1="0" y1="0" x2="880" y2="225" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#0d1117"/>
      <stop offset="100%" stop-color="#131923"/>
    </linearGradient>
    <radialGradient id="glow" cx="88%" cy="45%" r="40%">
      <stop offset="0%" stop-color="#10b981" stop-opacity="0.24"/>
      <stop offset="60%" stop-color="#38bdf8" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#0d1117" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="heroClip"><rect width="880" height="225" rx="14"/></clipPath>
  </defs>
  <style>
    @keyframes pulseDot {{ 0%, 100% {{ opacity: 0.25; }} 50% {{ opacity: 0.9; }} }}
    @keyframes livePing {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    .dot {{ animation: pulseDot 4.2s ease-in-out infinite; }}
    .live {{ animation: livePing 2s ease-in-out infinite; }}
    text {{ font-family: {FONT}; }}
    .mono {{ font-family: {MONO}; }}
  </style>
  <g clip-path="url(#heroClip)">
    <rect width="880" height="225" fill="url(#heroBg)"/>
    <rect width="880" height="225" fill="url(#glow)"/>
    {''.join(dots)}

    <rect x="34" y="28" width="232" height="24" rx="12" fill="#161b22" stroke="#30363d" stroke-width="1"/>
    <circle cx="49" cy="40" r="4" fill="#10b981" class="live"/>
    <text x="61" y="44" fill="#8b949e" font-size="11" font-weight="600" letter-spacing="0.8" class="mono">{esc(profile["handle"])}</text>

    <text x="34" y="96" fill="#f0f6fc" font-size="34" font-weight="700" letter-spacing="-0.6">{esc(profile["name"])}</text>

    <text x="34" y="126" fill="#c9d1d9" font-size="14.5" font-weight="500">{esc(profile["bio_line_1"])}</text>
    <text x="34" y="149" fill="#8b949e" font-size="13.5">{esc(profile["bio_line_2"])}</text>

    <line x1="34" y1="173" x2="846" y2="173" stroke="#21262d" stroke-width="1"/>
    <circle cx="42" cy="197" r="7" fill="#1f6feb" opacity="0.2"/>
    <circle cx="42" cy="197" r="3" fill="#58a6ff"/>
    <text x="58" y="201" fill="#e6edf3" font-size="13" font-weight="600">{esc(profile["website_label"])}</text>
    <text x="328" y="201" fill="#8b949e" font-size="12.5">{esc(profile["website_note"])}</text>
    <text x="846" y="201" fill="#8b949e" font-size="13" text-anchor="end">↗</text>
  </g>
  <rect x="0.5" y="0.5" width="879" height="224" rx="14" stroke="#30363d" stroke-width="1"/>
</svg>'''


def render_featured(feat: dict) -> str:
    outlet_pills = []
    ox = 72
    for i, outlet in enumerate(feat.get("outlets", [])[:4]):
        w = max(64, len(outlet) * 7 + 16)
        fill = "#0f172a" if i == 0 else "#1e293b"
        outlet_pills.append(
            f'<rect x="{ox}" y="116" width="{w}" height="24" rx="6" fill="{fill}"/>'
            f'<text x="{ox + w / 2:.1f}" y="132" fill="#ffffff" font-size="10.5" '
            f'font-weight="600" text-anchor="middle">{esc(outlet)}</text>'
        )
        ox += w + 8

    stack_pills = []
    sx = 592
    for item in feat.get("stack", [])[:3]:
        w = max(60, len(item) * 7 + 16)
        stack_pills.append(
            f'<rect x="{sx}" y="68" width="{w}" height="22" rx="6" fill="#ffedd5" stroke="#fdba74"/>'
            f'<text x="{sx + w / 2:.1f}" y="83" fill="#9a3412" font-size="10.5" '
            f'font-weight="600" text-anchor="middle">{esc(item)}</text>'
        )
        sx += w + 7

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="250" viewBox="0 0 880 250" fill="none">
  <defs>
    <linearGradient id="pressGrad" x1="0" y1="0" x2="880" y2="175" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#f97316"/>
      <stop offset="55%" stop-color="#ea580c"/>
      <stop offset="100%" stop-color="#9a3412"/>
    </linearGradient>
    <linearGradient id="shimmer" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="featClip"><rect width="880" height="250" rx="14"/></clipPath>
    <clipPath id="bannerClip"><rect x="16" y="16" width="848" height="150" rx="10"/></clipPath>
  </defs>
  <style>
    @keyframes floatCard {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-4px); }} }}
    @keyframes scan {{ 0% {{ transform: translateX(-280px); }} 100% {{ transform: translateX(920px); }} }}
    .float1 {{ animation: floatCard 4s ease-in-out infinite; }}
    .float2 {{ animation: floatCard 4s ease-in-out 1.2s infinite; }}
    .shimmerRect {{ animation: scan 5s ease-in-out infinite; }}
    text {{ font-family: {FONT}; }}
    .mono {{ font-family: {MONO}; }}
  </style>
  <g clip-path="url(#featClip)">
    <rect width="880" height="250" fill="#0d1117"/>
    <g clip-path="url(#bannerClip)">
      <rect x="16" y="16" width="848" height="150" fill="url(#pressGrad)"/>
      <rect x="16" y="16" width="260" height="150" fill="url(#shimmer)" class="shimmerRect"/>

      <g class="float1">
        <rect x="52" y="34" width="490" height="145" rx="10" fill="#ffffff" opacity="0.97"/>
        <circle cx="72" cy="50" r="4" fill="#ef4444"/>
        <circle cx="86" cy="50" r="4" fill="#f59e0b"/>
        <circle cx="100" cy="50" r="4" fill="#22c55e"/>
        <rect x="122" y="43" width="230" height="14" rx="7" fill="#f1f5f9"/>
        <text x="132" y="53" fill="#64748b" font-size="9.5" class="mono">{esc(feat["browser_url"])}</text>

        <text x="72" y="84" fill="#0f172a" font-size="16" font-weight="700">{esc(feat["banner_title"])}</text>
        <text x="72" y="102" fill="#475569" font-size="11.5">{esc(feat["banner_subtitle"])}</text>
        {''.join(outlet_pills)}
      </g>

      <g class="float2">
        <rect x="572" y="34" width="256" height="114" rx="10" fill="#fff7ed" opacity="0.96"/>
        <text x="592" y="57" fill="#9a3412" font-size="10.5" font-weight="700" letter-spacing="0.6" class="mono">FEATURED ARCHIVE</text>
        {''.join(stack_pills)}
        <rect x="592" y="102" width="216" height="30" rx="8" fill="#0f172a"/>
        <text x="700" y="121" fill="#ffffff" font-size="12" font-weight="600" text-anchor="middle">{esc(feat["cta_banner"])}</text>
      </g>
    </g>

    <rect x="24" y="182" width="28" height="28" rx="7" fill="#ea580c" opacity="0.2" stroke="#fb923c" stroke-opacity="0.4"/>
    <text x="38" y="201" fill="#fb923c" font-size="14" font-weight="700" text-anchor="middle">{esc(feat["badge_letter"])}</text>
    <text x="64" y="198" fill="#f0f6fc" font-size="15.5" font-weight="700">{esc(feat["repo_name"])}</text>
    <rect x="138" y="184" width="64" height="19" rx="9.5" fill="#161b22" stroke="#30363d"/>
    <text x="170" y="197" fill="#8b949e" font-size="10" font-weight="600" text-anchor="middle">{esc(feat["tag"])}</text>
    <text x="64" y="220" fill="#8b949e" font-size="13">{esc(feat["description"])}</text>
    <rect x="736" y="184" width="120" height="28" rx="8" fill="#161b22" stroke="#30363d"/>
    <text x="796" y="202" fill="#e6edf3" font-size="12" font-weight="600" text-anchor="middle">{esc(feat["cta_footer"])}</text>
  </g>
  <rect x="0.5" y="0.5" width="879" height="249" rx="14" stroke="#30363d" stroke-width="1"/>
</svg>'''


def render_card(card: dict) -> str:
    theme = card.get("theme", "wave")
    badge = esc(card.get("badge", "PROJECT"))
    badge_w = max(108, len(card.get("badge", "PROJECT")) * 7 + 22)
    headline = esc(card.get("headline", card["title"]))
    subhead = esc(card.get("subhead", ""))

    # Theme-specific artwork + animation + accent color
    if theme == "solar":
        bg1, bg2, accent = "#064e3b", "#0f172a", "#34d399"
        pill_bg, pill_stroke, pill_txt = "#065f46", "#34d399", "#a7f3d0"
        extra_defs = '''
    <radialGradient id="sunGlow" cx="78%" cy="28%" r="42%">
      <stop offset="0%" stop-color="#fbbf24" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#fbbf24" stop-opacity="0"/>
    </radialGradient>'''
        extra_css = '''
    @keyframes beam { 0%, 100% { opacity: 0.35; } 50% { opacity: 1; } }
    @keyframes charge { 0% { stroke-dashoffset: 60; } 100% { stroke-dashoffset: 0; } }
    .sun { animation: beam 3.2s ease-in-out infinite; }
    .flow { stroke-dasharray: 8 6; animation: charge 2.4s linear infinite; }'''
        artwork = f'''
      <rect x="12" y="12" width="406" height="156" fill="url(#sunGlow)" class="sun"/>
      <path d="M48 118 L155 82 L275 82 L382 118" stroke="#34d399" stroke-width="1.6" opacity="0.65"/>
      <line x1="88" y1="104" x2="342" y2="104" stroke="#34d399" stroke-width="1" opacity="0.4"/>
      <line x1="155" y1="82" x2="128" y2="145" stroke="#10b981" stroke-width="1.2" opacity="0.5"/>
      <line x1="215" y1="82" x2="215" y2="148" stroke="#10b981" stroke-width="1.2" opacity="0.5"/>
      <line x1="275" y1="82" x2="302" y2="145" stroke="#10b981" stroke-width="1.2" opacity="0.5"/>
      <path d="M60 138 Q 140 120 215 136 T 370 132" stroke="#fbbf24" stroke-width="2.2" fill="none" class="flow"/>
      <circle cx="332" cy="48" r="14" fill="#fbbf24" opacity="0.88" class="sun"/>
      <text x="26" y="84" fill="#ffffff" font-size="26" font-weight="800" letter-spacing="1.5">{headline}</text>
      <text x="26" y="102" fill="{pill_txt}" font-size="11" class="mono">{subhead}</text>'''

    elif theme == "terminal":
        bg1, bg2, accent = "#1e1b4b", "#0f172a", "#818cf8"
        pill_bg, pill_stroke, pill_txt = "#312e81", "#818cf8", "#c7d2fe"
        extra_defs = ""
        extra_css = '''
    @keyframes blink { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0; } }
    @keyframes routeDash { 0% { stroke-dashoffset: 64; } 100% { stroke-dashoffset: 0; } }
    .cur { animation: blink 1.1s step-end infinite; }
    .route { stroke-dasharray: 6 6; animation: routeDash 2.2s linear infinite; }'''
        cmd1 = esc(card.get("cmd_line_1", f"$ run {card['title'].lower()}"))
        cmd2 = esc(card.get("cmd_line_2", "✓ Ready"))
        artwork = f'''
      <path d="M250 48 Q 315 26 378 68" stroke="#38bdf8" stroke-width="2" fill="none" class="route"/>
      <circle cx="250" cy="48" r="4" fill="#818cf8"/>
      <circle cx="378" cy="68" r="5" fill="#38bdf8"/>
      <text x="26" y="84" fill="#ffffff" font-size="25" font-weight="800">{headline}</text>
      <rect x="26" y="102" width="376" height="44" rx="8" fill="#090d16" stroke="#312e81"/>
      <text x="40" y="122" fill="#38bdf8" font-size="11" class="mono">{cmd1}</text>
      <text x="40" y="138" fill="#94a3b8" font-size="10.5" class="mono">{cmd2}</text>
      <rect x="294" y="129" width="7" height="11" fill="#818cf8" class="cur"/>'''

    elif theme == "scanner":
        bg1, bg2, accent = "#3b0764", "#0f172a", "#c084fc"
        pill_bg, pill_stroke, pill_txt = "#581c87", "#c084fc", "#e9d5ff"
        extra_defs = ""
        extra_css = '''
    @keyframes scanY { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(58px); } }
    @keyframes okPulse { 0%, 100% { opacity: 0.65; } 50% { opacity: 1; } }
    .laser { animation: scanY 3s ease-in-out infinite; }
    .ok { animation: okPulse 2.4s ease-in-out infinite; }'''
        status = esc(card.get("status_badge", "✓ VERIFIED"))
        artwork = f'''
      <text x="26" y="84" fill="#ffffff" font-size="24" font-weight="800" letter-spacing="0.8">{headline}</text>
      <text x="26" y="102" fill="{pill_txt}" font-size="11" class="mono">{subhead}</text>
      <rect x="242" y="54" width="156" height="94" rx="8" fill="#130b24" stroke="#7e22ce"/>
      <rect x="256" y="68" width="90" height="7" rx="3.5" fill="#6b21a8"/>
      <rect x="256" y="83" width="124" height="6" rx="3" fill="#4c1d95"/>
      <rect x="256" y="96" width="108" height="6" rx="3" fill="#4c1d95"/>
      <rect x="256" y="114" width="114" height="22" rx="6" fill="#064e3b" stroke="#34d399" class="ok"/>
      <text x="313" y="129" fill="#6ee7b7" font-size="10" font-weight="700" text-anchor="middle" class="mono">{status}</text>
      <line x1="246" y1="64" x2="394" y2="64" stroke="#f472b6" stroke-width="2" opacity="0.85" class="laser"/>'''

    elif theme == "bars":
        bg1, bg2, accent = "#172554", "#0f172a", "#60a5fa"
        pill_bg, pill_stroke, pill_txt = "#1e3a8a", "#60a5fa", "#bfdbfe"
        extra_defs = ""
        extra_css = '''
    @keyframes grow { 0%, 100% { opacity: 0.55; } 50% { opacity: 1; } }
    .bar { animation: grow 2.4s ease-in-out infinite; }'''
        artwork = f'''
      <rect x="260" y="110" width="18" height="40" rx="4" fill="#3b82f6" class="bar"/>
      <rect x="286" y="86" width="18" height="64" rx="4" fill="#60a5fa" class="bar" style="animation-delay:0.3s"/>
      <rect x="312" y="98" width="18" height="52" rx="4" fill="#38bdf8" class="bar" style="animation-delay:0.6s"/>
      <rect x="338" y="66" width="18" height="84" rx="4" fill="#22d3ee" class="bar" style="animation-delay:0.9s"/>
      <rect x="364" y="50" width="18" height="100" rx="4" fill="#34d399" class="bar" style="animation-delay:1.2s"/>
      <text x="26" y="84" fill="#ffffff" font-size="24" font-weight="800">{headline}</text>
      <text x="26" y="102" fill="{pill_txt}" font-size="11" class="mono">{subhead}</text>'''

    else:  # default "wave"
        bg1, bg2, accent = "#042f2e", "#0f172a", "#2dd4bf"
        pill_bg, pill_stroke, pill_txt = "#134e4a", "#2dd4bf", "#99f6e4"
        extra_defs = ""
        extra_css = '''
    @keyframes waveFlow { 0% { stroke-dashoffset: 80; } 100% { stroke-dashoffset: 0; } }
    @keyframes nodePulse { 0%, 100% { r: 4; opacity: 0.6; } 50% { r: 6.5; opacity: 1; } }
    .w1 { stroke-dasharray: 10 6; animation: waveFlow 3s linear infinite; }
    .w2 { stroke-dasharray: 8 8; animation: waveFlow 4.2s linear infinite reverse; }
    .np { animation: nodePulse 2.8s ease-in-out infinite; }'''
        artwork = f'''
      <path d="M12 126 Q 110 88 215 118 T 418 106" stroke="#22c55e" stroke-width="2.2" fill="none" class="w1"/>
      <path d="M12 142 Q 115 110 215 136 T 418 124" stroke="#06b6d4" stroke-width="1.8" fill="none" opacity="0.8" class="w2"/>
      <circle cx="96" cy="108" r="5" fill="#4ade80" class="np"/>
      <circle cx="215" cy="118" r="5" fill="#22d3ee" class="np" style="animation-delay:0.8s"/>
      <circle cx="334" cy="112" r="5" fill="#4ade80" class="np" style="animation-delay:1.6s"/>
      <text x="26" y="84" fill="#ffffff" font-size="25" font-weight="800" letter-spacing="1.2">{headline}</text>
      <text x="26" y="102" fill="{pill_txt}" font-size="11" class="mono">{subhead}</text>'''

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="430" height="285" viewBox="0 0 430 285" fill="none">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="430" y2="165" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>{extra_defs}
    <clipPath id="cClip"><rect width="430" height="285" rx="14"/></clipPath>
    <clipPath id="tClip"><rect x="12" y="12" width="406" height="156" rx="10"/></clipPath>
  </defs>
  <style>{extra_css}
    text {{ font-family: {FONT}; }}
    .mono {{ font-family: {MONO}; }}
  </style>
  <g clip-path="url(#cClip)">
    <rect width="430" height="285" fill="#0d1117"/>
    <g clip-path="url(#tClip)">
      <rect x="12" y="12" width="406" height="156" fill="url(#bg)"/>
      <rect x="26" y="26" width="{badge_w}" height="22" rx="6" fill="{pill_bg}" stroke="{pill_stroke}" stroke-opacity="0.5"/>
      <text x="{26 + badge_w / 2:.1f}" y="40" fill="{pill_txt}" font-size="10" font-weight="700" text-anchor="middle" class="mono">{badge}</text>
      {artwork}
    </g>

    <text x="20" y="196" fill="#f0f6fc" font-size="15.5" font-weight="700">{esc(card["title"])}</text>
    <text x="20" y="218" fill="#8b949e" font-size="12.5">{esc(card["desc_line_1"])}</text>
    <text x="20" y="235" fill="#8b949e" font-size="12.5">{esc(card["desc_line_2"])}</text>

    <line x1="20" y1="250" x2="410" y2="250" stroke="#21262d" stroke-width="1"/>
    <circle cx="26" cy="267" r="4.5" fill="{esc(card.get("lang_color", "#58a6ff"))}"/>
    <text x="38" y="271" fill="#c9d1d9" font-size="11.5">{esc(card["lang"])}</text>
    <text x="116" y="271" fill="#8b949e" font-size="11.5">{esc(card.get("stack", ""))}</text>
    <text x="410" y="271" fill="{accent}" font-size="11.5" font-weight="600" text-anchor="end">{esc(card.get("cta", "View Repo ↗"))}</text>
  </g>
  <rect x="0.5" y="0.5" width="429" height="284" rx="14" stroke="#30363d" stroke-width="1"/>
</svg>'''


def render_row(item: dict) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="66" viewBox="0 0 880 66" fill="none">
  <style>
    text {{ font-family: {FONT}; }}
    .mono {{ font-family: {MONO}; }}
  </style>
  <rect width="880" height="66" rx="12" fill="#0d1117"/>
  <rect x="0.5" y="0.5" width="879" height="65" rx="12" stroke="#30363d" stroke-width="1"/>
  <rect x="18" y="17" width="32" height="32" rx="8" fill="{esc(item["icon_bg"])}" stroke="{esc(item["icon_color"])}" stroke-opacity="0.4"/>
  <text x="34" y="38" fill="{esc(item["icon_color"])}" font-size="14" font-weight="700" text-anchor="middle">{esc(item["icon_letter"])}</text>
  <text x="64" y="30" fill="#f0f6fc" font-size="14.5" font-weight="700">{esc(item["title"])}</text>
  <text x="64" y="49" fill="#8b949e" font-size="12.5">{esc(item["subtitle"])}</text>
  <rect x="744" y="20" width="116" height="26" rx="8" fill="#161b22" stroke="#30363d"/>
  <text x="802" y="37" fill="#c9d1d9" font-size="11.5" font-weight="600" text-anchor="middle">{esc(item.get("cta", "View Repo"))} ↗</text>
</svg>'''


def main() -> None:
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    os.makedirs(ASSETS_DIR, exist_ok=True)

    with open(os.path.join(ASSETS_DIR, "hero.svg"), "w", encoding="utf-8") as f:
        f.write(render_hero(cfg["profile"]))

    feat = cfg["featured"]
    with open(os.path.join(ASSETS_DIR, f'{feat["id"]}.svg'), "w", encoding="utf-8") as f:
        f.write(render_featured(feat))

    for card in cfg.get("cards", []):
        with open(os.path.join(ASSETS_DIR, f'{card["id"]}.svg'), "w", encoding="utf-8") as f:
            f.write(render_card(card))

    for row in cfg.get("more", []):
        with open(os.path.join(ASSETS_DIR, f'{row["id"]}.svg'), "w", encoding="utf-8") as f:
            f.write(render_row(row))

    # Build README.md
    lines = [
        '<div align="center">',
        f'  <a href="{cfg["profile"]["website_url"]}">',
        f'    <img src="./assets/hero.svg" alt="{cfg["profile"]["name"]} — Portfolio Header" width="100%" />',
        '  </a>',
        '</div>',
        '',
        '### Featured Projects',
        '',
        '<div align="center">',
        f'  <a href="{feat["url"]}">',
        f'    <img src="./assets/{feat["id"]}.svg" alt="{feat["repo_name"]} — {feat["banner_title"]}" width="100%" />',
        '  </a>',
        '</div>',
        '',
    ]

    cards = cfg.get("cards", [])
    for i in range(0, len(cards), 2):
        pair = cards[i : i + 2]
        lines.append('<p align="center">')
        for c in pair:
            w = "49%" if len(pair) == 2 else "100%"
            lines.append(
                f'  <a href="{c["url"]}"><img src="./assets/{c["id"]}.svg" alt="{c["title"]}" width="{w}" /></a>'
            )
        lines.append('</p>')
        lines.append('')

    more = cfg.get("more", [])
    if more:
        lines.extend(['### More Projects', '', '<div align="center">'])
        for idx, m in enumerate(more):
            lines.append(f'  <a href="{m["url"]}">')
            lines.append(f'    <img src="./assets/{m["id"]}.svg" alt="{m["title"]}" width="100%" />')
            lines.append('  </a>')
            if idx < len(more) - 1:
                lines.append('  <br/>')
        lines.extend(['</div>', ''])

    socials = cfg.get("socials", [])
    if socials:
        lines.extend(['<br/>', '', '<div align="center">'])
        for s in socials:
            badge_url = (
                f'https://img.shields.io/badge/{s["label"]}-0d1117'
                f'?style=for-the-badge&logo={s["logo"]}&logoColor={s["logo_color"]}'
            )
            lines.append(f'  <a href="{s["url"]}"><img src="{badge_url}" alt="{s["alt"]}" /></a>')
        lines.append('</div>')

    with open(README_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"Generated portfolio: hero + featured + {len(cards)} cards + {len(more)} rows")


if __name__ == "__main__":
    main()
