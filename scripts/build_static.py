#!/usr/bin/env python3
"""Builds the hand-authored graphics: hero, section headings, about, stack.
Edit the content below and run: python scripts/build_static.py   (standard library only)"""
import os, json
from theme import *

ICONS = json.load(open(os.path.join(ROOT, "scripts", "icons.json")))
CW = 8.4   # JetBrains Mono advance width at 14px

# ------------------------------------------------------------------ about
def icon(kind, cx, cy, col):
    p = {"game": '<rect x="2" y="7" width="20" height="11" rx="5.5"/><path d="M7 10v5M4.5 12.5h5"/><circle cx="16" cy="11.5" r=".9"/><circle cx="18.6" cy="14" r=".9"/>',
         "travel": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
         "photo": '<path d="M3 8h4l2-3h6l2 3h4v11H3z"/><circle cx="12" cy="13" r="3.5"/>'}[kind]
    return (f'<circle cx="{cx}" cy="{cy}" r="30" fill="{col}" fill-opacity=".10" stroke="{col}" stroke-opacity=".5"/>'
            f'<svg x="{cx-17}" y="{cy-17}" width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{p}</svg>')
lines = [("$ whoami", None), ("suchith k · devops engineer @ Test Yantra", FG), (None, None),
         ("$ cat focus.txt", None), ("AWS · Terraform · Docker · Kubernetes", FG), ("Jenkins CI/CD · SonarQube · Trivy · OWASP", FG), (None, None),
         ("$ echo $LOCATION", None), ("Bengaluru, Karnataka, India", FG)]
term = ""
for i, (t, c) in enumerate(lines):
    if t is None: continue
    term += f'<text x="64" y="{126+i*30}" class="m" font-size="18" fill="{c or ACC2}" xml:space="preserve">{esc(t)}</text>'
term += f'<text x="64" y="{126+9*30}" class="m" font-size="18" fill="{ACC2}">$</text><rect class="cur" x="86" y="{126+9*30-16}" width="10" height="20" fill="{ACC2}"/>'
side = ""
for i, (k, t, s, col) in enumerate([("game", "Gaming", "Off-duty mode", ACC), ("travel", "Traveling", "New places, fresh ideas", ACC2), ("photo", "Photography", "Framing the world", ACC)]):
    y = 170 + i * 92
    side += icon(k, 830, y, col) + f'<text x="880" y="{y-2}" class="d" font-size="30" fill="{FG}">{t}</text><text x="880" y="{y+22}" class="m" font-size="15" fill="{MUT}">{s}</text>'
about = (f'<rect x="30" y="20" width="700" height="410" rx="16" fill="{PANEL}" stroke="{LINE}" stroke-width="1.5"/>'
         f'<circle cx="62" cy="52" r="6" fill="{ACC2}" opacity=".9"/><circle cx="84" cy="52" r="6" fill="{ACC}" opacity=".7"/><circle cx="106" cy="52" r="6" fill="{ACC}" opacity=".35"/>'
         f'<text x="700" y="57" text-anchor="end" class="m" font-size="14" fill="{MUT}">~/about.sh</text><line x1="30" y1="78" x2="730" y2="78" stroke="{LINE}"/>{term}'
         f'<rect x="760" y="20" width="410" height="410" rx="16" fill="{PANEL}" stroke="{LINE}" stroke-width="1.5"/>{title(796, 66, "BEYOND THE TERMINAL")}{side}')
save("about.svg", page(1200, 450, "About Suchith", about))

# ------------------------------------------------------------------ stack
HEX = {"AWS": "FF9900", "Nexus": "4FB3FF", "Helm": "5FA8FF", "Trivy": "6F9BFF", "Jira": "2684FF", "Kubernetes": "4C8DFF", "OWASP": "C7D6E4", "Git": "F4623A", "Docker": "2496ED", "Linux": "F2F8FF", "Bash": "A6E22E", "GitHub Actions": "6BA6FF", "Maven": "F0708F", "Prometheus": "E6522C", "Ansible": "EE5A5A", "Terraform": "A98BEA"}
STACK = [
    ("CLOUD & IAC",    [("AWS", "AWS"), ("Terraform", "Terraform")]),
    ("CONTAINERS",     [("Docker", "Docker"), ("Kubernetes", "Kubernetes"), ("Helm", "Helm")]),
    ("CI/CD & BUILD",  [("Jenkins", "Jenkins"), ("Maven", "Maven"), ("Nexus", "Nexus"), ("Git", "Git"), ("GitHub Actions", "GitHub Actions")]),
    ("DEVSECOPS",      [("SonarQube", "SonarQube"), ("Trivy", "Trivy"), ("OWASP", "OWASP Dependency-Check")]),
    ("MONITORING",     [("Prometheus", "Prometheus"), ("Grafana", "Grafana")]),
    ("SCRIPTING & OS", [("Python", "Python"), ("Bash", "Shell Scripting"), ("Linux", "Linux"), ("Ansible", "Ansible")]),
    ("TRACKING",       [("Jira", "Jira")]),
]
W, X0, XC, ROW, TOP, CH, IC = 1200, 28, 270, 76, 28, 46, 24
out = ""
for r, (cat, items) in enumerate(STACK):
    y = TOP + r * ROW
    out += (f'<rect x="{X0}" y="{y}" width="{W-2*X0}" height="{ROW-12}" rx="16" fill="{PANEL}" stroke="{LINE}" stroke-width="1.5"/>'
            f'<rect x="{X0}" y="{y+16}" width="4" height="{ROW-12-32}" rx="2" fill="{ACC if r%2==0 else ACC2}"/>'
            f'<text x="{X0+30}" y="{y+(ROW-12)/2+5}" class="m" font-size="14" fill="{ACC if r%2==0 else ACC2}" letter-spacing="2">{esc(cat)}</text>')
    x = XC
    for key, label in items:
        ic = ICONS[key]; col = "#" + HEX.get(key, ic["hex"]); w = 14 + IC + 10 + len(label) * CW + 16
        cy = y + (ROW - 12 - CH) / 2
        out += (f'<g class="fu" style="animation-delay:{r*0.08:.2f}s"><rect x="{x:.1f}" y="{cy:.1f}" width="{w:.1f}" height="{CH}" rx="12" fill="{BG}" stroke="{LINE}" stroke-width="1.5"/>'
                f'<svg x="{x+14:.1f}" y="{cy+(CH-IC)/2:.1f}" width="{IC}" height="{IC}" viewBox="0 0 24 24"><path d="{ic["path"]}" fill="{col}"/></svg>'
                f'<text x="{x+14+IC+10:.1f}" y="{cy+CH/2+5:.1f}" class="m" font-size="14" fill="{FG}">{esc(label)}</text></g>')
        x += w + 10
    assert x - 10 <= W - X0 - 16, f"row {cat} overflows ({x:.0f})"
H = TOP + len(STACK) * ROW + 4
save("stack.svg", page(W, H, "Technology stack", out))
