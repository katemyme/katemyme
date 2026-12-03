"""Crea profile-summary-card-output/mono/ a partir del tema 'dark', en escala de grises."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "profile-summary-card-output"
SRC, DST = ROOT / "dark", ROOT / "mono"
DST.mkdir(exist_ok=True)

THEME = {"#151515": "#0a0a0a", "#79ff97": "#f5f5f5", "#9f9f9f": "#8a8a8a"}
RAMP = ["#f5f5f5", "#bdbdbd", "#8a8a8a", "#5c5c5c", "#3a3a3a", "#262626"]
KEEP = {"#0a0a0a", "#f5f5f5", "#8a8a8a", "#fff", "#ffffff", "#000000", "#000"}

for svg in SRC.glob("*.svg"):
    s = svg.read_text(encoding="utf-8")
    for a, b in THEME.items():
        s = re.sub(a, b, s, flags=re.I)
    # colores de lenguajes -> rampa de grises, en orden de aparición
    order = []
    for c in re.findall(r"fill(?:=\"|: )(#[0-9a-fA-F]{3,6})", s):
        if c.lower() not in KEEP and c.lower() not in order:
            order.append(c.lower())
    for i, c in enumerate(order):
        s = re.sub(re.escape(c), RAMP[i % len(RAMP)], s, flags=re.I)
    # borde visible y discreto
    s = s.replace('stroke="#000000" stroke-width="1" fill="#0a0a0a" stroke-opacity="0"',
                  'stroke="#262626" stroke-width="1" fill="#0a0a0a" stroke-opacity="1"')
    (DST / svg.name).write_text(s, encoding="utf-8")
print("mono listo:", sorted(p.name for p in DST.glob("*.svg")))
