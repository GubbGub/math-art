"""
Rossler attractor wallpaper.

Otto Rossler designed this system in 1976 to be about as simple as a chaotic
flow can be: only one nonlinear term (xz). Most of the time the point spirals
outward in a flat disc. Then it gets flung up and folded back into the middle.
That stretch-and-fold is the basic move behind chaos.

Run:  python pieces/rossler.py           (writes gallery/rossler.png)
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from mathart.systems import rossler, integrate
from mathart.render import Canvas, project

EQUATION = r"$\dot{x}=-y-z,\quad \dot{y}=x+ay,\quad \dot{z}=b+z(x-c)$"


def trail(steps=40_000):
    return integrate(rossler, (1.0, 1.0, 0.0), dt=0.012, steps=steps, burn_in=4_000)


def render(size="mac", palette="ember", azim=30, elev=28, path=None, pts=None):
    pts = trail() if pts is None else pts
    c = Canvas(size, palette)
    u, v = project(pts, azim=azim, elev=elev)
    box = None if c.portrait else (0.28, 0.22, 0.72, 0.86)
    px, py = c.fit(u, v, box)
    c.glow_lines(px, py, width=0.9)
    c.labels("Rössler attractor", "One nonlinear term, stretched and folded · Rössler, 1976", EQUATION)
    return c.save(path or ROOT / "gallery" / f"rossler{'' if size == 'mac' else '_' + size}.png")


if __name__ == "__main__":
    print("saved", render())
