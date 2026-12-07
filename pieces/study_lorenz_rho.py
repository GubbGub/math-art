"""
Parameter study: the Lorenz system as rho increases.

Same equations, same sigma = 10 and beta = 8/3. Only rho (how hard the fluid is
being heated, in Lorenz's convection model) changes:

  rho = 14     every trajectory spirals in and comes to rest
  rho = 28     chaos: the familiar butterfly, never repeating
  rho = 99.96  order returns: one long loop that repeats exactly
  rho = 160    a simpler repeating loop

For the periodic panels, the first stretch of the trail is thrown away, so you
see only where the motion ends up. For rho = 14 the spiral itself is the point,
so it's drawn from the start.

Run:  python pieces/study_lorenz_rho.py   (writes gallery/studies/lorenz_rho.png)
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from mathart.systems import lorenz, integrate
from mathart.render import Canvas, project, TITLE_FONT

PANELS = [
    (14,    "comes to rest",           dict(steps=9_000,  burn_in=0)),
    (28,    "chaos",                   dict(steps=30_000, burn_in=20_000)),
    (99.96, "a loop that repeats",     dict(steps=12_000, burn_in=150_000)),
    (160,   "a simpler repeating loop", dict(steps=6_000,  burn_in=150_000)),
]
EQUATION = r"$\dot{x}=\sigma(y-x),\quad \dot{y}=x(\rho-z)-y,\quad \dot{z}=xy-\beta z$"


def render(size="4k", palette="indigo", path=None):
    cv = Canvas(size, palette)
    ink = cv.palette["ink"]
    n = len(PANELS)
    left, right = 0.05, 0.95
    w = (right - left) / n
    for i, (rho, words, run) in enumerate(PANELS):
        start = (10.0, 10.0, 20.0) if rho == 14 else (1.0, 1.0, 1.0)
        pts = integrate(lorenz, start, dt=0.002, rho=rho, **run)
        u, v = project(pts, azim=-60, elev=12)
        box = (left + i * w + w * 0.10, 0.30, left + (i + 1) * w - w * 0.10, 0.86)
        px, py = cv.fit(u, v, box)
        cv.glow_lines(px, py, width=0.8)
        cx = left + (i + 0.5) * w
        cv.fig.text(cx, 0.235, f"ρ = {rho:g}", ha="center", fontsize=18 * cv.s, color=ink,
                    alpha=0.7, fontproperties=TITLE_FONT)
        cv.fig.text(cx, 0.205, words, ha="center", fontsize=13 * cv.s, color=ink,
                    alpha=0.45, fontproperties=TITLE_FONT)
    cv.labels("Lorenz system · parameter study", "σ = 10,  β = 8/3,  ρ increasing to the right", EQUATION)
    out = path or ROOT / "gallery" / "studies" / "lorenz_rho.png"
    return cv.save(out)


if __name__ == "__main__":
    print("saved", render())
