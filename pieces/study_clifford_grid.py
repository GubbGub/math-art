"""
Parameter study: the Clifford attractor across a grid of (a, b) values.

Same equations in every cell. Only a (left to right) and b (bottom to top)
change, while c = 1.0 and d = 0.7 stay fixed. Small changes in the parameters
can tear a smooth ribbon into dust, or fold it into something new.

Run:  python pieces/study_clifford_grid.py   (writes gallery/studies/clifford_grid.png)
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np
from mathart.systems import clifford, iterate_map
from mathart.render import Canvas, TITLE_FONT

A_VALUES = np.linspace(-1.9, -1.0, 6)
B_VALUES = np.linspace(1.1, 2.0, 4)
C, D = 1.0, 0.7
EQUATION = r"$x' = \sin(ay) + c\cos(ax),\quad y' = \sin(bx) + d\cos(by)$"


def render(size="4k", palette="glacier", path=None):
    cv = Canvas(size, palette)
    level = cv.level_grid()
    cols, rows = len(A_VALUES), len(B_VALUES)
    left, right, bottom, top = 0.07, 0.95, 0.20, 0.95
    cw, ch = (right - left) / cols, (top - bottom) / rows
    ink = cv.palette["ink"]
    for j, b in enumerate(B_VALUES):
        for i, a in enumerate(A_VALUES):
            x, y = iterate_map(clifford, (a, b, C, D), seeds=60_000, steps=30, burn_in=15, rng=1)
            box = (left + i * cw + cw * 0.08, bottom + j * ch + ch * 0.12,
                   left + (i + 1) * cw - cw * 0.08, bottom + (j + 1) * ch - ch * 0.04)
            px, py = cv.fit(x, y, box)
            cv.add_level(level, px, py, (box[0] * cv.W, box[1] * cv.H, box[2] * cv.W, box[3] * cv.H))
            cv.fig.text(left + (i + 0.5) * cw, bottom + j * ch + ch * 0.03, f"a = {a:.2f}   b = {b:.2f}",
                        ha="center", fontsize=11 * cv.s, color=ink, alpha=0.4, fontproperties=TITLE_FONT)
    cv.show_level(level)
    cv.fig.text(left, 0.155, "a  →", fontsize=14 * cv.s, color=ink, alpha=0.5, fontproperties=TITLE_FONT)
    cv.fig.text(0.035, (bottom + top) / 2, "b  →", rotation=90, va="center", fontsize=14 * cv.s, color=ink, alpha=0.5,
                fontproperties=TITLE_FONT)
    cv.labels("Clifford attractor · parameter study", f"c = {C},  d = {D},  a and b varied", EQUATION)
    out = path or ROOT / "gallery" / "studies" / "clifford_grid.png"
    return cv.save(out)


if __name__ == "__main__":
    print("saved", render())
