"""
Halvorsen attractor wallpaper.

Also cyclically symmetric, but built from squares instead of sines. Seen down
its diagonal it reads as a three-lobed knot; every lobe belongs to one axis.

Run:  python pieces/halvorsen.py            (writes gallery/halvorsen.png)
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from mathart.systems import halvorsen, integrate
from mathart.render import Canvas, project

PARAMS = {"a": 1.4}
EQUATION = r"$\dot{x}=-ax-4y-4z-y^2$  (and cyclically for y, z)"


def trail(steps=60_000):
    return integrate(halvorsen, (-1.48, -1.51, 2.04), dt=0.004, steps=steps, burn_in=20_000, **PARAMS)


def render(size="mac", palette="aurora", azim=45, elev=35.26, path=None, pts=None):
    pts = trail() if pts is None else pts
    c = Canvas(size, palette)
    u, v = project(pts, azim=azim, elev=elev)
    box = (0.30, 0.20, 0.70, 0.88) if c.wide else None
    px, py = c.fit(u, v, box)
    c.glow_lines(px, py, width=0.8, alpha=0.6)
    c.labels("Halvorsen attractor", "Three lobes, one per axis, a = 1.4 · Halvorsen", EQUATION)
    return c.save(path or ROOT / "gallery" / f"halvorsen{'' if size == 'mac' else '_' + size}.png")


if __name__ == "__main__":
    print("saved", render())
