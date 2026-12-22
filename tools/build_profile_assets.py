#!/usr/bin/env python3
"""Generate the SVG artwork for the GitHub profile README (PagarwaL003/PagarwaL003).

Run:  python tools/build_profile_assets.py
Writes the SVGs into ./assets/. Edit the data at the top and re-run to update them.

The SVGs are self-contained: system fonts only, no external images, no scripts. Animations use
SMIL and CSS, which GitHub renders inside <img>.
"""
import random
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

# --------------------------------------------------------------------------- data
NAME = "Piyush Agarwal"
KICKER = "FORWARD DEPLOYED ENGINEER  ·  UNIFYAPPS"
TAGLINE = "AI products that ship: on-device LLMs, RAG systems and MCP agents."
TYPING = [
    "quantizing LLMs for phone NPUs",
    "building permission-aware RAG",
    "shipping MCP agents end to end",
    "automating enterprise workflows",
]

WHOAMI = [
    ("Role", "Forward Deployed Engineer @ UnifyApps"),
    ("Previously", "Software Developer Intern @ Samsung R&D Institute"),
    ("Education", "B.Tech CSE · Delhi Technological University · 8.53"),
    ("Focus", "On-device LLMs · RAG · AI agents · MCP"),
    ("Languages", "Python · Java · TypeScript · SQL · C++"),
    ("AI / ML", "PyTorch · Transformers · ONNX · AIMET · QNN SDK"),
    ("Stack", "FastAPI · Next.js · React · Node.js · PostgreSQL"),
    ("LeetCode", "Knight · 1950+ · top 3% globally"),
    ("Location", "Delhi NCR, India"),
]

METRICS = [
    ("83%", "less time to approve", "a store bill", "UNIFYAPPS · ATHENA"),
    ("40–50%", "lower memory for", "on-device LLMs", "SAMSUNG R&D"),
    ("92%", "phishing-detection", "accuracy", "THREATGUARD"),
    ("Top 3%", "global rank 911 in", "LeetCode Weekly 446", "LEETCODE KNIGHT"),
]

PROJECTS = [
    dict(slug="enterprise-rag", title="Enterprise RAG Copilot", badge="EVAL-DRIVEN",
         desc="Permission-aware assistant over a 550-page handbook: hybrid search, reranking, "
              "ACL filtering, guardrails and a semantic cache on a local Llama 3.2.",
         chips=["Python", "FastAPI", "Qdrant", "Ollama", "Docker"], lang=("Python", "#3572A5")),
    dict(slug="twiggy-genie", title="Twiggy Genie", badge="LIVE · INDIA AI OPEN",
         desc="Order food from any AI assistant over MCP: a commerce API, a remote MCP server "
              "and a streaming agent that confirms before it orders.",
         chips=["Next.js", "TypeScript", "PostgreSQL", "MCP"], lang=("TypeScript", "#3178c6")),
    dict(slug="traceready", title="TraceReady", badge="CODEGEIST 2026",
         desc="Proves from Jira links that a regulated-software release is audit-ready, with a "
              "Rovo agent, an MCP server and Confluence evidence.",
         chips=["Atlassian Forge", "Rovo", "MCP", "Jira"], lang=("JavaScript", "#f1e05a")),
    dict(slug="PrepWise-AI", title="PrepWise AI", badge="LIVE",
         desc="Interview preparation with Gemini-generated, role-specific questions, concept "
              "explanations and session notes.",
         chips=["React", "Express", "MongoDB", "Gemini"], lang=("JavaScript", "#f1e05a")),
    dict(slug="Threat-Guard", title="ThreatGuard", badge="92% ACCURACY",
         desc="Flags scam emails and classifies URLs as benign, phishing, malware or "
              "defacement, powered by Google Gemini.",
         chips=["FastAPI", "Streamlit", "Gemini", "Python"], lang=("Python", "#3572A5")),
    dict(slug="LangMate", title="LangMate", badge="LIVE",
         desc="Language-exchange platform with real-time chat, 1-on-1 and group video calls, "
              "and 32 UI themes.",
         chips=["React", "Express", "MongoDB", "Tailwind"], lang=("JavaScript", "#f1e05a")),
]

THEMES = {
    "dark": dict(bg="#0d1117", panel="#161b22", border="#30363d", text="#e6edf3", muted="#9198a1",
                 faint="#6e7681", a1="#818cf8", a2="#22d3ee", chip="#21262d", chiptext="#c9d1d9"),
    "light": dict(bg="#ffffff", panel="#f6f8fa", border="#d0d7de", text="#1f2328", muted="#59636e",
                  faint="#818b98", a1="#4f46e5", a2="#0891b2", chip="#eaeef2", chiptext="#24292f"),
}

# The hero banner, terminal card and footer are always dark, like a cover photo.
HERO = dict(bg1="#070b16", bg2="#0f172a", text="#f8fafc", muted="#a5b0c2", faint="#64748b",
            a1="#818cf8", a2="#22d3ee", a3="#c084fc", green="#3fb950")


def e(s):
    return escape(s, quote=True)


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{e(label)}">\n<title>{e(label)}</title>\n{body}\n</svg>\n')


def wrap(text, max_chars):
    lines, cur = [], ""
    for word in text.split():
        if cur and len(cur) + 1 + len(word) > max_chars:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    if cur:
        lines.append(cur)
    return lines


def text_w(s, size, mono=False):
    """Rough rendered width of a string, for layout only."""
    if mono:
        return len(s) * size * 0.6
    wide = sum(1 for c in s if c.isupper() or c in "mwMW%")
    return (len(s) - wide) * size * 0.53 + wide * size * 0.68


# --------------------------------------------------------------------------- hero banner
def hero_background(w, h, uid):
    return f'''<defs>
  <linearGradient id="{uid}bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{HERO['bg1']}"/><stop offset="1" stop-color="{HERO['bg2']}"/>
  </linearGradient>
  <radialGradient id="{uid}g1" cx="0.8" cy="0.1" r="0.55">
    <stop offset="0" stop-color="{HERO['a1']}" stop-opacity="0.38"/><stop offset="1" stop-color="{HERO['a1']}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="{uid}g2" cx="0.95" cy="1" r="0.5">
    <stop offset="0" stop-color="{HERO['a2']}" stop-opacity="0.26"/><stop offset="1" stop-color="{HERO['a2']}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="{uid}g3" cx="0.05" cy="0" r="0.45">
    <stop offset="0" stop-color="{HERO['a3']}" stop-opacity="0.16"/><stop offset="1" stop-color="{HERO['a3']}" stop-opacity="0"/>
  </radialGradient>
  <pattern id="{uid}grid" width="40" height="40" patternUnits="userSpaceOnUse">
    <path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity="0.045" stroke-width="1"/>
  </pattern>
  <clipPath id="{uid}round"><rect width="{w}" height="{h}" rx="18"/></clipPath>
</defs>
<g clip-path="url(#{uid}round)">
  <rect width="{w}" height="{h}" fill="url(#{uid}bg)"/>
  <rect width="{w}" height="{h}" fill="url(#{uid}grid)"/>
  <rect width="{w}" height="{h}" fill="url(#{uid}g1)"/>
  <rect width="{w}" height="{h}" fill="url(#{uid}g2)"/>
  <rect width="{w}" height="{h}" fill="url(#{uid}g3)"/>
'''


def neural_net(x0, x1, y0, y1, seed=7):
    """A small network diagram with pulsing nodes and signals travelling along edges."""
    rnd = random.Random(seed)
    sizes = [3, 5, 5, 3, 1]
    xs = [x0 + i * (x1 - x0) / (len(sizes) - 1) for i in range(len(sizes))]
    layers = []
    for x, n in zip(xs, sizes):
        span = (y1 - y0) * (0.25 + 0.75 * (n - 1) / 4)
        mid = (y0 + y1) / 2
        ys = [mid] if n == 1 else [mid - span / 2 + k * span / (n - 1) for k in range(n)]
        layers.append([(x, y) for y in ys])
    out = ['<g class="net">']
    for a, b in zip(layers, layers[1:]):
        for (ax, ay) in a:
            for (bx, by) in b:
                out.append(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" '
                           f'stroke="{HERO["a1"]}" stroke-opacity="0.16" stroke-width="1"/>')
    k = 0
    for li, layer in enumerate(layers):
        for (x, y) in layer:
            r = 9 if li == len(layers) - 1 else 5.5
            color = HERO["a3"] if li == len(layers) - 1 else HERO["a2"]
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 7}" fill="{color}" opacity="0.10"/>')
            out.append(f'<circle class="node" style="animation-delay:{(k * 0.37) % 3:.2f}s" '
                       f'cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')
            k += 1
    for s in range(7):
        pts = [rnd.choice(layer) for layer in layers]
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        dur = rnd.uniform(2.6, 3.6)
        out.append(f'<circle r="2.6" fill="#ffffff" opacity="0.9">'
                   f'<animateMotion dur="{dur:.2f}s" begin="{s * 0.55:.2f}s" repeatCount="indefinite" path="{d}"/>'
                   f'<animate attributeName="opacity" values="0;0.95;0.95;0" keyTimes="0;0.1;0.85;1" '
                   f'dur="{dur:.2f}s" begin="{s * 0.55:.2f}s" repeatCount="indefinite"/></circle>')
    out.append("</g>")
    return "\n".join(out)


def typing_block(x, y, phrases, size, color):
    """Typewriter effect: each phrase is typed, held, deleted; a cursor follows the text."""
    cw = size * 0.6
    type_dt, hold, del_dt, pause = 0.065, 1.9, 0.028, 0.35
    events, t = [], 0.0
    for i, p in enumerate(phrases):
        n = len(p)
        for c in range(n + 1):
            events.append((t, i, c))
            t += type_dt if c < n else 0
        t += hold
        for c in range(n - 1, -1, -1):
            t += del_dt
            events.append((t, i, c))
        t += pause
    total = t + 0.001
    key_times = ";".join(f"{ev[0] / total:.5f}" for ev in events)
    out = [f'<g font-family="{MONO}" font-size="{size}">',
           f'<text x="{x}" y="{y}" fill="{HERO["green"]}" font-weight="700">❯</text>']
    tx = x + size * 1.4
    for i, p in enumerate(phrases):
        widths = ";".join(f"{(c * cw if pi == i else 0):.1f}" for _, pi, c in events)
        out.append(f'<clipPath id="type{i}"><rect x="{tx}" y="{y - size}" width="0" height="{size * 1.5}">'
                   f'<animate attributeName="width" dur="{total:.3f}s" repeatCount="indefinite" '
                   f'calcMode="discrete" values="{widths}" keyTimes="{key_times}"/></rect></clipPath>')
        out.append(f'<text x="{tx}" y="{y}" fill="{color}" clip-path="url(#type{i})" '
                   f'textLength="{len(p) * cw:.1f}" lengthAdjust="spacingAndGlyphs">{e(p)}</text>')
    xs = ";".join(f"{tx + c * cw + 2:.1f}" for _, _, c in events)
    out.append(f'<rect y="{y - size * 0.82}" width="{size * 0.55:.1f}" height="{size * 1.02:.1f}" '
               f'fill="{color}" x="{tx}">'
               f'<animate attributeName="x" dur="{total:.3f}s" repeatCount="indefinite" '
               f'calcMode="discrete" values="{xs}" keyTimes="{key_times}"/>'
               f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1s" '
               f'repeatCount="indefinite"/></rect>')
    out.append("</g>")
    return "\n".join(out)


def build_header():
    w, h = 1200, 340
    body = hero_background(w, h, "h")
    body += f'''<style>
  .node {{ animation: pulse 3s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
  @keyframes pulse {{ 0%,100% {{ opacity: .55; transform: scale(.85); }} 50% {{ opacity: 1; transform: scale(1.15); }} }}
  .rise {{ animation: rise .9s cubic-bezier(.2,.7,.2,1) both; }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
  @media (prefers-reduced-motion: reduce) {{ .node, .rise {{ animation: none; }} }}
</style>
<defs>
  <linearGradient id="nameGrad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#ffffff"/><stop offset="0.6" stop-color="#e0e7ff"/><stop offset="1" stop-color="#a5f3fc"/>
  </linearGradient>
  <linearGradient id="fadeL" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.25" stop-color="#fff" stop-opacity="1"/>
  </linearGradient>
  <mask id="netMask"><rect x="640" width="560" height="{h}" fill="url(#fadeL)"/></mask>
</defs>
<g mask="url(#netMask)">
{neural_net(760, 1120, 70, 270)}
</g>
<g font-family="{SANS}">
  <text class="rise" x="64" y="104" fill="{HERO['a2']}" font-size="16" font-weight="700" letter-spacing="3">{e(KICKER)}</text>
  <text class="rise" style="animation-delay:.08s" x="60" y="172" fill="url(#nameGrad)" font-size="66" font-weight="800" letter-spacing="-1.5">{e(NAME)}</text>
  <text class="rise" style="animation-delay:.16s" x="64" y="214" fill="{HERO['muted']}" font-size="21">{e(TAGLINE)}</text>
</g>
{typing_block(64, 270, TYPING, 20, HERO['a2'])}
<text x="64" y="314" font-family="{SANS}" font-size="15.5" fill="{HERO['faint']}" letter-spacing="0.5">piyush-agarwal.vercel.app  ·  Delhi NCR, India</text>
</g>'''
    return svg(w, h, body, f"{NAME}: {KICKER.title()}. {TAGLINE}")


# --------------------------------------------------------------------------- whoami terminal
def build_whoami():
    w = 1200
    lh, fs = 37, 20
    top = 118
    h = top + lh * (len(WHOAMI) + 2) + 52
    body = f'''<style>
  .ln {{ animation: show .45s ease-out both; }}
  @keyframes show {{ from {{ opacity: 0; transform: translateX(-6px); }} to {{ opacity: 1; transform: none; }} }}
  .blink {{ animation: blink 1s steps(1) infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{ .ln, .blink {{ animation: none; }} }}
</style>
<defs>
  <linearGradient id="mono" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{HERO['a1']}"/><stop offset="0.55" stop-color="{HERO['a3']}"/><stop offset="1" stop-color="{HERO['a2']}"/>
  </linearGradient>
  <radialGradient id="tglow" cx="0.1" cy="0.2" r="0.6">
    <stop offset="0" stop-color="{HERO['a1']}" stop-opacity="0.14"/><stop offset="1" stop-color="{HERO['a1']}" stop-opacity="0"/>
  </radialGradient>
</defs>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" fill="#0d1117" stroke="#30363d"/>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" fill="url(#tglow)"/>
<path d="M16.5 0.5H{w - 16.5}A16 16 0 0 1 {w - 0.5} 16.5V46.5H0.5V16.5A16 16 0 0 1 16.5 0.5Z" fill="#161b22" stroke="#30363d"/>
<circle cx="28" cy="24" r="6.5" fill="#ff5f57"/><circle cx="50" cy="24" r="6.5" fill="#febc2e"/><circle cx="72" cy="24" r="6.5" fill="#28c840"/>
<text x="{w / 2}" y="29" text-anchor="middle" font-family="{MONO}" font-size="15" fill="#8b949e">piyush@github: ~</text>
<g font-family="{SANS}">
  <rect x="56" y="{top - 26}" width="240" height="240" rx="28" fill="url(#mono)"/>
  <rect x="56" y="{top - 26}" width="240" height="240" rx="28" fill="#000" opacity="0.12"/>
  <text x="176" y="{top + 132}" text-anchor="middle" font-size="112" font-weight="800" fill="#ffffff" letter-spacing="-4">PA</text>
  <circle cx="72" cy="{top + 254}" r="5" fill="{HERO['green']}"><animate attributeName="opacity" values="1;.35;1" dur="2.4s" repeatCount="indefinite"/></circle>
  <text x="86" y="{top + 259}" font-size="16.5" fill="#9198a1">Open to AI, on-device ML and</text>
  <text x="86" y="{top + 282}" font-size="16.5" fill="#9198a1">full-stack conversations</text>
</g>
<g font-family="{MONO}" font-size="{fs}">
'''
    x = 380
    y = top - 4
    body += (f'<text class="ln" x="{x}" y="{y}"><tspan fill="{HERO["green"]}">❯</tspan>'
             f'<tspan fill="#e6edf3"> neofetch</tspan><tspan fill="#6e7681"> --user piyush</tspan></text>\n')
    y += lh + 6
    body += (f'<text class="ln" style="animation-delay:.05s" x="{x}" y="{y}" font-weight="700">'
             f'<tspan fill="{HERO["a2"]}">piyush</tspan><tspan fill="#e6edf3">@</tspan>'
             f'<tspan fill="{HERO["a1"]}">github</tspan></text>\n')
    y += 12
    body += f'<line class="ln" style="animation-delay:.08s" x1="{x}" y1="{y}" x2="{x + 13 * fs * 0.6}" y2="{y}" stroke="#30363d" stroke-width="2"/>\n'
    for i, (k, v) in enumerate(WHOAMI):
        y += lh
        body += (f'<text class="ln" style="animation-delay:{0.12 + i * 0.05:.2f}s" x="{x}" y="{y}">'
                 f'<tspan fill="{HERO["a1"]}" font-weight="700">{e(k)}</tspan>'
                 f'<tspan x="{x + 12 * fs * 0.6:.1f}" fill="#c9d1d9">{e(v)}</tspan></text>\n')
    y += lh - 4
    palette = ["#ff5f57", "#febc2e", "#28c840", HERO["a2"], HERO["a1"], HERO["a3"], "#e6edf3", "#30363d"]
    delay = 0.12 + len(WHOAMI) * 0.05
    body += f'<g class="ln" style="animation-delay:{delay:.2f}s">'
    for i, c in enumerate(palette):
        body += f'<rect x="{x + i * 34}" y="{y}" width="30" height="16" rx="3" fill="{c}"/>'
    body += '</g>\n'
    body += (f'<text x="{x + len(palette) * 34 + 14}" y="{y + 14}" fill="{HERO["green"]}">❯</text>'
             f'<rect class="blink" x="{x + len(palette) * 34 + 34}" y="{y}" width="10" height="18" fill="#e6edf3"/>\n')
    body += "</g>"
    label = "About Piyush: " + "; ".join(f"{k}: {v}" for k, v in WHOAMI)
    return svg(w, h, body, label)


# --------------------------------------------------------------------------- impact metrics
def build_metrics(theme):
    t = THEMES[theme]
    w, h, gap = 1200, 196, 16
    tw = (w - gap * 3) / 4
    body = f'''<defs><linearGradient id="num" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{t['a1']}"/><stop offset="1" stop-color="{t['a2']}"/></linearGradient></defs>
<g font-family="{SANS}">
'''
    for i, (num, l1, l2, tag) in enumerate(METRICS):
        x = i * (tw + gap)
        body += (f'<rect x="{x + 0.5:.1f}" y="0.5" width="{tw - 1:.1f}" height="{h - 1}" rx="14" '
                 f'fill="{t["panel"]}" stroke="{t["border"]}"/>\n'
                 f'<rect x="{x + 24:.1f}" y="0.5" width="44" height="3" rx="1.5" fill="url(#num)"/>\n'
                 f'<text x="{x + 24:.1f}" y="42" font-size="13.5" font-weight="700" letter-spacing="1.6" fill="{t["faint"]}">{e(tag)}</text>\n'
                 f'<text x="{x + 22:.1f}" y="106" font-size="54" font-weight="800" letter-spacing="-1.5" fill="url(#num)">{e(num)}</text>\n'
                 f'<text x="{x + 24:.1f}" y="144" font-size="18.5" fill="{t["muted"]}">{e(l1)}</text>\n'
                 f'<text x="{x + 24:.1f}" y="170" font-size="18.5" fill="{t["muted"]}">{e(l2)}</text>\n')
    body += "</g>"
    label = "Impact: " + "; ".join(f"{n} {a} {b} ({tg.title()})" for n, a, b, tg in METRICS)
    return svg(w, h, body, label)


# --------------------------------------------------------------------------- project cards
BOOK = ("M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8"
        "a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 "
        "4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 "
        "0L5.4 15.7a.25.25 0 0 1-.4-.2Z")


def build_card(p, theme):
    t = THEMES[theme]
    w, h = 580, 256
    body = f'''<defs><linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{t['a1']}"/><stop offset="1" stop-color="{t['a2']}"/></linearGradient></defs>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="{t['panel']}" stroke="{t['border']}"/>
<rect x="24" y="0.5" width="56" height="3" rx="1.5" fill="url(#bar)"/>
<g font-family="{SANS}">
<path d="{BOOK}" transform="translate(24 29) scale(1.4)" fill="{t['muted']}"/>
<text x="54" y="47" font-size="24" font-weight="700" fill="{t['a1']}">{e(p['title'])}</text>
'''
    bw = text_w(p["badge"], 12) + 22
    body += (f'<rect x="{w - 24 - bw:.1f}" y="26" width="{bw:.1f}" height="26" rx="13" fill="none" stroke="{t["a2"]}" stroke-opacity="0.7"/>'
             f'<text x="{w - 24 - bw / 2:.1f}" y="43.5" text-anchor="middle" font-size="12" font-weight="700" '
             f'letter-spacing="1" fill="{t["a2"]}">{e(p["badge"])}</text>\n')
    for i, line in enumerate(wrap(p["desc"], 53)[:3]):
        body += f'<text x="24" y="{90 + i * 26}" font-size="18" fill="{t["muted"]}">{e(line)}</text>\n'
    x = 24
    for c in p["chips"]:
        cw = text_w(c, 14.5) + 24
        body += (f'<rect x="{x:.1f}" y="180" width="{cw:.1f}" height="30" rx="15" fill="{t["chip"]}"/>'
                 f'<text x="{x + cw / 2:.1f}" y="200" text-anchor="middle" font-size="14.5" font-weight="600" fill="{t["chiptext"]}">{e(c)}</text>\n')
        x += cw + 8
    lang, color = p["lang"]
    body += (f'<circle cx="31" cy="233" r="6.5" fill="{color}"/>'
             f'<text x="46" y="238.5" font-size="15" fill="{t["faint"]}">{e(lang)}</text>'
             f'<text x="{w - 24}" y="238.5" text-anchor="end" font-size="15" fill="{t["faint"]}">PagarwaL003/{e(p["slug"])}</text>\n')
    body += "</g>"
    return svg(w, h, body, f"{p['title']}: {p['desc']} Built with {', '.join(p['chips'])}.")


# --------------------------------------------------------------------------- footer
def build_footer():
    w, h = 1200, 150
    body = hero_background(w, h, "f")
    waves = []
    for i, (amp, op, dur) in enumerate([(14, 0.35, 9), (10, 0.22, 12), (18, 0.14, 15)]):
        y = 118 + i * 6
        d1 = f"M0 {y} C300 {y - amp} 600 {y + amp} 1200 {y}"
        d2 = f"M0 {y} C300 {y + amp} 600 {y - amp} 1200 {y}"
        waves.append(f'<path d="{d1}" fill="none" stroke="{[HERO["a2"], HERO["a1"], HERO["a3"]][i]}" '
                     f'stroke-opacity="{op}" stroke-width="2"><animate attributeName="d" values="{d1};{d2};{d1}" '
                     f'dur="{dur}s" repeatCount="indefinite"/></path>')
    body += "\n".join(waves)
    body += f'''
<g font-family="{SANS}" text-anchor="middle">
  <text x="{w / 2}" y="62" font-size="32" font-weight="800" fill="{HERO['text']}" letter-spacing="-0.5">Let’s build something that ships.</text>
  <text x="{w / 2}" y="96" font-size="18" fill="{HERO['muted']}">Open to conversations about AI products, on-device ML and full-stack engineering.</text>
</g>
</g>'''
    return svg(w, h, body, "Let's build something that ships. Open to conversations about AI products, "
                           "on-device ML and full-stack engineering.")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    files = {"header.svg": build_header(), "whoami.svg": build_whoami(), "footer.svg": build_footer()}
    for theme in THEMES:
        files[f"metrics-{theme}.svg"] = build_metrics(theme)
        for p in PROJECTS:
            files[f"card-{p['slug'].lower()}-{theme}.svg"] = build_card(p, theme)
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"wrote {len(files)} files to {OUT}")


if __name__ == "__main__":
    main()
