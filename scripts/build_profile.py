#!/usr/bin/env python3
"""Builds the profile banner (hero.svg), the SK logo tile and the GitHub avatar.
Run: python scripts/build_profile.py   (standard library only; Poppins is embedded, OFL licence in assets/licenses)"""
import os, base64
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "assets"); B = os.path.join(ROOT, "branding")
os.makedirs(B, exist_ok=True)

def font(weight):
    d = base64.b64encode(open(os.path.join(ROOT, "scripts", "fonts", f"poppins-latin-{weight}-normal.woff2"), "rb").read()).decode()
    return f"@font-face{{font-family:'P{weight}';src:url(data:font/woff2;base64,{d}) format('woff2');}}"
FONTS = {w: font(w) for w in (500, 600, 800)}
SANS = lambda w: f"font-family:'P{w}','Poppins','Segoe UI',Arial,sans-serif;font-weight:{w}"

def tile(u, x=0, y=0, s=200):
    """The SK tile (local 200x200). u = unique id suffix."""
    return f'''<g transform="translate({x},{y}) scale({s/200})">
<defs>
<linearGradient id="bd{u}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7C3AED"/><stop offset="1" stop-color="#D8A7FF"/></linearGradient>
<linearGradient id="lt{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#C4B5FD"/><stop offset="1" stop-color="#8B5CF6"/></linearGradient>
<linearGradient id="rb{u}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFE600"/><stop offset="1" stop-color="#F9C74F"/></linearGradient>
<radialGradient id="gl{u}" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#8B5CF6" stop-opacity=".30"/><stop offset="1" stop-color="#8B5CF6" stop-opacity="0"/></radialGradient>
</defs>
<rect x="2" y="2" width="196" height="196" rx="42" fill="#07040F" stroke="url(#bd{u})" stroke-width="4"/>
<rect x="2" y="2" width="196" height="196" rx="42" fill="url(#gl{u})"/>
<path d="M34 96Q62 36 146 50" fill="none" stroke="#8B5CF6" stroke-width="3" stroke-linecap="round"/>
<path d="M146 40l13 10-13 10M164 66h16" fill="none" stroke="#F9C74F" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
<text transform="translate(100,130) skewX(-10)" text-anchor="middle" font-size="86" fill="url(#lt{u})" letter-spacing="-2" style="{SANS(800)}">SK</text>
<polygon points="26,150 182,150 174,174 18,174" fill="url(#rb{u})"/>
<text x="100" y="167" text-anchor="middle" font-size="10.5" letter-spacing="1.6" fill="#3B1A7A" style="{SANS(800)}">DEVOPS ENGINEER</text>
</g>'''

def svg(w, h, body, label, fonts=(800,)):
    css = "".join(FONTS[f] for f in fonts)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">'
            f'<title>{label}</title><defs><style>{css}</style></defs>{body}</svg>')

# ---- logo + avatar
open(os.path.join(A, "logo.svg"), "w").write(svg(200, 200, tile("a"), "SK logo"))
open(os.path.join(B, "sk-logo.svg"), "w").write(svg(200, 200, tile("a"), "SK logo"))
open(os.path.join(B, "github-avatar.svg"), "w").write(svg(1024, 1024, '<rect width="1024" height="1024" fill="#FFE600"/>' + tile("b", 212, 196, 600), "SK avatar"))

# ---- banner
NAME, SUB = "Suchith K", "DevOps Engineer @ Test Yantra"
STATS = [("2+", "YEARS DEVOPS"), ("15+", "TOOLS"), ("3", "PROJECTS"), ("AWS", "CLOUD")]
cards = ""
for i, (v, l) in enumerate(STATS):
    x = 300 + i * 210
    cards += (f'<rect x="{x}" y="246" width="193" height="72" rx="16" fill="#FFFFFF" fill-opacity=".05" stroke="#8B5CF6" stroke-opacity=".55" stroke-width="1.5"/>'
              f'<text x="{x+96.5}" y="281" text-anchor="middle" font-size="25" fill="#FFFFFF" style="{SANS(800)}">{v}</text>'
              f'<text x="{x+96.5}" y="302" text-anchor="middle" font-size="12.5" letter-spacing="2.2" fill="#C4B5FD" style="{SANS(500)}">{l}</text>')
hero = f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#170D33"/><stop offset=".55" stop-color="#25154F"/><stop offset="1" stop-color="#2F1F46"/></linearGradient>
<radialGradient id="gw" cx=".86" cy=".22" r=".42"><stop offset="0" stop-color="#C98B4E" stop-opacity=".40"/><stop offset="1" stop-color="#C98B4E" stop-opacity="0"/></radialGradient>
<linearGradient id="nm" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFD08A"/><stop offset=".45" stop-color="#F0B7A4"/><stop offset="1" stop-color="#B98AE0"/></linearGradient>
<pattern id="gr" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#8B5CF6" stroke-opacity=".09"/></pattern>
<clipPath id="cp"><rect width="1200" height="360" rx="28"/></clipPath>
</defs>
<g clip-path="url(#cp)"><rect width="1200" height="360" fill="url(#bg)"/><rect width="1200" height="360" fill="url(#gr)"/><rect width="1200" height="360" fill="url(#gw)"/></g>
<rect x=".75" y=".75" width="1198.5" height="358.5" rx="27.5" fill="none" stroke="#3B2A66" stroke-width="1.5"/>
{tile("h", 52, 70, 200)}
<text x="296" y="146" font-size="66" fill="url(#nm)" letter-spacing="-.5" style="{SANS(800)}">{NAME}</text>
<text x="298" y="204" font-size="26" fill="#E3D9FA" style="{SANS(500)}">{SUB}</text>
{cards}'''
open(os.path.join(A, "hero.svg"), "w").write(svg(1200, 360, hero, "Suchith K - DevOps Engineer", (500, 800)))
print("built hero, logo, avatar")
