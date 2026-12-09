"""
Aizawa attractor, rebuilt on the shared toolkit.

Same equations, parameters and colors as the original aizawa_wallpaper.py in the
repo root, but drawn in one pass instead of 150,000 separate line segments.
That makes it fast enough to export at every wallpaper size.

About the name: "Aizawa attractor" is the common name, but the equations don't
appear in Yoji Aizawa's papers (Fleurantin and Mireles James, 2020,
arXiv:1905.08828). They're a version of a system William Langford introduced in
1984 to study how a torus breaks down into chaos, so the label credits Langford.

Run:  python pieces/aizawa.py            (writes gallery/aizawa.png)
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from mathart.systems import aizawa, integrate
from mathart.render import Canvas, project

EQUATION = r"$\dot{z} = c + az - \frac{z^3}{3} - (x^2+y^2)(1+ez) + fzx^3$"


def trail(steps=60_000):
    return integrate(aizawa, (0.1, 0.0, 0.0), dt=0.0025, steps=steps, burn_in=4_000)


def render(size="mac", palette="glacier", azim=225, elev=20, path=None, pts=None):
    pts = trail() if pts is None else pts
    c = Canvas(size, palette)
    u, v = project(pts, azim=azim, elev=elev)
    box = (0.33, 0.30, 0.67, 0.80) if c.wide else None
    px, py = c.fit(u, v, box)
    c.glow_lines(px, py, width=0.9)
    c.labels("Aizawa attractor", "A torus breaking into chaos · after Langford, 1984", EQUATION)
    return c.save(path or ROOT / "gallery" / f"aizawa{'' if size == 'mac' else '_' + size}.png")


if __name__ == "__main__":
    print("saved", render())
