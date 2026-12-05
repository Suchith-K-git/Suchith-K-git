"""Single source of truth for the look of every graphic. Change the palette here, then run
python scripts/build_static.py (hero, headings, about, stack) and python scripts/generate.py
(snake, stats, achievements; also runs hourly in GitHub Actions)."""
import os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
FONTS = open(os.path.join(ROOT, "scripts", "fonts.css")).read()

# ---- palette: deep purple + gold (matches the TrainWithShubham-style profile) ---------------------------------------------
BG, PANEL, LINE = "#0F0A1E", "#1A1033", "#3B2A66"
FG, MUT = "#F3EEFF", "#A99BC9"
ACC, ACC2 = "#A78BFA", "#F9C74F"                      # steel blue, muted teal
MID = "#D49BD0"                                       # gradient midpoint
LEVELS = ["#1A1033", "#4A2F8F", "#6D4AC2", "#A78BFA", "#E9DDFF"]

esc = lambda s: html.escape(str(s), quote=True)

CSS = f"""{FONTS}
.d{{font-family:'SKDisplay','Barlow Condensed','Arial Narrow',Impact,sans-serif;font-weight:700}}
.m{{font-family:'SKMono','JetBrains Mono',ui-monospace,Menlo,Consolas,monospace;font-weight:400}}
@keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}
@keyframes fu{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:translateY(0)}}}}
@keyframes pulse{{0%,100%{{opacity:.5}}50%{{opacity:1}}}}
.cur{{animation:blink 1.1s steps(1) infinite}}
.fu{{animation:fu .7s ease both}}
.pl{{animation:pulse 2.6s ease-in-out infinite}}
@keyframes flow{{to{{stroke-dashoffset:-32}}}}
.flow{{animation:flow 1.4s linear infinite}}
@media (prefers-reduced-motion:reduce){{.cur,.fu,.pl,.flow{{animation:none!important}}}}"""

GRAD = (f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{ACC}"/>'
        f'<stop offset=".52" stop-color="{MID}"/><stop offset="1" stop-color="#F9C74F"/></linearGradient>')

def page(w, h, label, inner, extra_css="", defs="", rx=20):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(label)}">'
            f'<title>{esc(label)}</title><defs><style>{CSS}\n{extra_css}</style>{GRAD}{defs}</defs>'
            f'<rect width="{w}" height="{h}" rx="{rx}" fill="{BG}"/>{inner}</svg>')

def save(name, s):
    with open(os.path.join(ASSETS, name), "w") as f: f.write(s)
    print("wrote", name, len(s))

def title(x, y, text, size=30):
    """Section title with the gradient underline used across the profile."""
    return (f'<text x="{x}" y="{y}" class="d" font-size="{size}" fill="{FG}" letter-spacing="1">{esc(text)}</text>'
            f'<rect x="{x}" y="{y+10}" width="44" height="3" rx="1.5" fill="url(#g)"/>')
