"""
Lorenz attractor wallpaper.

Edward Lorenz found this system in 1963 while simplifying a model of air
convection. With sigma=10, rho=28, beta=8/3, two trajectories that start almost
together drift apart quickly. That's the "butterfly effect", and the shape it
traces looks like a butterfly too.

Run:  python pieces/lorenz.py            (writes gallery/lorenz.png)
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from mathart.systems import lorenz, integrate
from mathart.render import Canvas, project

EQUATION = r"$\dot{x}=\sigma(y-x),\quad \dot{y}=x(\rho-z)-y,\quad \dot{z}=xy-\beta z$"


def trail(steps=36_000):
    return integrate(lorenz, (0.1, 0.0, 0.0), dt=0.0025, steps=steps, burn_in=2_000)


def render(size="mac", palette="indigo", azim=-60, elev=12, path=None, pts=None):
    pts = trail() if pts is None else pts
    c = Canvas(size, palette)
    u, v = project(pts, azim=azim, elev=elev)
    box = None if c.portrait else (0.26, 0.24, 0.74, 0.84)
    px, py = c.fit(u, v, box, rotate=c.portrait)   # on a phone, stand the wings up
    c.glow_lines(px, py, width=0.9)
    c.labels("Lorenz attractor", "Convection, simplified until it became chaos · Lorenz, 1963", EQUATION)
    return c.save(path or ROOT / "gallery" / f"lorenz{'' if size == 'mac' else '_' + size}.png")


if __name__ == "__main__":
    print("saved", render())
