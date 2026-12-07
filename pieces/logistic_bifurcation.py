"""
Bifurcation diagram of the logistic map.

x' = r x (1 - x) is about the simplest rule there is: a population that grows
by a factor r but is held back as it gets crowded. For each value of r (left to
right), run the rule a long time, throw away the start, and plot every value x
keeps visiting (bottom to top).

Below r = 3 it settles on one value. At r = 3 it splits into two, then four
near 3.449, then eight, faster and faster, until about r = 3.57 the splits pile
up and it becomes chaos. Robert May made this famous in 1976. The thin clear
stripes inside the chaos are "windows" where order briefly returns; the widest,
near r = 3.83, cycles through 3 values.

Run:  python pieces/logistic_bifurcation.py   (writes gallery/logistic_bifurcation.png)
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np

from mathart.systems import logistic_bifurcation
from mathart.render import Canvas, TITLE_FONT, DPI

R_MIN, R_MAX = 2.8, 4.0
EQUATION = r"$x_{n+1} = r\,x_n\,(1 - x_n)$"
MARKS = [(3.0, "r = 3"), (3.449, "3.449"), (3.5699, "3.57"), (3.8284, "3.83"), (4.0, "4")]


def points():
    return logistic_bifurcation(R_MIN, R_MAX, columns=6000, seeds=6, steps=300)


def render(size="mac", palette="paper", path=None, pts=None):
    r, x = points() if pts is None else pts
    c = Canvas(size, palette)
    # Stretch to fill the box instead of keeping proportions: r and x are
    # different quantities, so there's no "true" shape to preserve.
    if c.portrait:                       # phone and poster: r runs bottom to top
        x0, y0, x1, y1 = 0.10 * c.W, 0.22 * c.H, 0.90 * c.W, 0.86 * c.H
        px = x0 + x * (x1 - x0)
        py = y0 + (r - R_MIN) / (R_MAX - R_MIN) * (y1 - y0)
    else:
        x0, y0, x1, y1 = (0.06, 0.24, 0.94, 0.90) if c.wide else (0.08, 0.26, 0.92, 0.90)
        x0, x1, y0, y1 = x0 * c.W, x1 * c.W, y0 * c.H, y1 * c.H
        px = x0 + (r - R_MIN) / (R_MAX - R_MIN) * (x1 - x0)
        py = y0 + x * (y1 - y0)
    # count on a grid no bigger than the 2560-wide wallpaper, so a 4800 px print
    # gets the same density instead of spreading the same points over more pixels
    c.density(px, py, gamma=0.45, contrast=0.5, scale=min(1.0, 2560 / max(c.W, c.H)))

    if not c.portrait:                   # small tick labels under the landmarks
        for value, text in MARKS:
            fx = (x0 + (value - R_MIN) / (R_MAX - R_MIN) * (x1 - x0)) / c.W
            c.fig.text(fx, y0 / c.H - 0.025, text, ha="center", va="top", color=c.palette["ink"],
                       alpha=0.4, fontsize=18 * c.s * 72 / DPI, fontproperties=TITLE_FONT)
    c.labels("Logistic map", "One value, then 2, 4, 8 ... then chaos · May, 1976", EQUATION)
    return c.save(path or ROOT / "gallery" / f"logistic_bifurcation{'' if size == 'mac' else '_' + size}.png")


if __name__ == "__main__":
    print("saved", render())
