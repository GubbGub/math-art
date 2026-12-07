"""
Dadras attractor wallpaper.

Sara Dadras and Hamid Reza Momeni (2009). Two scrolls joined at a sharp
waist, like a pair of wings seen from the side. The faint outer arcs are rare
long excursions the point takes before it falls back into the scrolls.

Run:  python pieces/dadras.py            (writes gallery/dadras.png)
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from mathart.systems import dadras, integrate
from mathart.render import Canvas, project

PARAMS = {}
EQUATION = r"$\dot{x}=y-ax+byz,\quad \dot{y}=cy-xz+z,\quad \dot{z}=dxy-ez$"


def trail(steps=60_000):
    return integrate(dadras, (1.0, 1.0, 1.0), dt=0.004, steps=steps, burn_in=20_000, **PARAMS)


def render(size="mac", palette="neon", azim=200, elev=25, path=None, pts=None):
    pts = trail() if pts is None else pts
    c = Canvas(size, palette)
    u, v = project(pts, azim=azim, elev=elev)
    box = (0.24, 0.22, 0.76, 0.86) if c.wide else None
    px, py = c.fit(u, v, box)
    c.glow_lines(px, py, width=0.8, alpha=0.6)
    c.labels("Dadras attractor", "Two scrolls joined at a waist · Dadras and Momeni, 2009", EQUATION)
    return c.save(path or ROOT / "gallery" / f"dadras{'' if size == 'mac' else '_' + size}.png")


if __name__ == "__main__":
    print("saved", render())
