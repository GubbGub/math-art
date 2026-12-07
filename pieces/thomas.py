"""
Thomas attractor wallpaper.

René Thomas (1999). The same rule on every axis, only rotated, so the shape has
three-fold symmetry. b is friction: at b = 0.18 a point wanders between the
arms of a pinwheel and never settles. Looking straight down the x = y = z
diagonal (azim 45, elev 35.26) lines the three axes up and shows the symmetry.

Run:  python pieces/thomas.py            (writes gallery/thomas.png)
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from mathart.systems import thomas, integrate
from mathart.render import Canvas, project

PARAMS = {"b": 0.18}
EQUATION = r"$\dot{x}=\sin y-bx,\quad \dot{y}=\sin z-by,\quad \dot{z}=\sin x-bz$"


def trail(steps=120_000):
    return integrate(thomas, (0.1, 0.0, 0.0), dt=0.03, steps=steps, burn_in=20_000, **PARAMS)


def render(size="mac", palette="kintsugi", azim=45, elev=35.26, path=None, pts=None):
    pts = trail() if pts is None else pts
    c = Canvas(size, palette)
    u, v = project(pts, azim=azim, elev=elev)
    box = (0.30, 0.20, 0.70, 0.88) if c.wide else None
    px, py = c.fit(u, v, box)
    c.glow_lines(px, py, width=0.7, alpha=0.55)
    c.labels("Thomas attractor", "Cyclically symmetric, with friction b = 0.18 · Thomas, 1999", EQUATION)
    return c.save(path or ROOT / "gallery" / f"thomas{'' if size == 'mac' else '_' + size}.png")


if __name__ == "__main__":
    print("saved", render())
