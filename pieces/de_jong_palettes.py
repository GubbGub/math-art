"""
Peter de Jong attractor, in seven palettes.

A map, not a flow: each point jumps straight to its next position. Start
millions of points, let them jump, and count how many land on each pixel.
The same counts are then colored with every palette in mathart/palettes.py,
so the only thing that changes between the images is the color.

Run:  python pieces/de_jong_palettes.py
      writes gallery/palettes/de_jong_<palette>.png and gallery/de_jong_palettes.png
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np
from PIL import Image

from mathart.systems import de_jong, iterate_map
from mathart.render import Canvas
from mathart.palettes import PALETTES

PARAMS = (1.4, -2.3, 2.4, -2.1)        # a, b, c, d
EQUATION = r"$x' = \sin(ay) - \cos(bx),\quad y' = \sin(cx) - \cos(dy)$"


def points():
    return iterate_map(de_jong, PARAMS, seeds=250_000, steps=60)


def render(size="mac", palette="indigo", path=None, pts=None):
    x, y = points() if pts is None else pts
    c = Canvas(size, palette)
    box = None if c.portrait else (0.30, 0.20, 0.70, 0.88)
    px, py = c.fit(x, y, box)
    c.density(px, py, gamma=0.55)
    c.labels("Peter de Jong attractor",
             f"a = {PARAMS[0]},  b = {PARAMS[1]},  c = {PARAMS[2]},  d = {PARAMS[3]} · palette: {palette}", EQUATION)
    out = path or ROOT / "gallery" / "palettes" / f"de_jong_{palette}{'' if size == 'mac' else '_' + size}.png"
    pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
    return c.save(out)


def contact_sheet(files, out, cols=4, thumb=(640, 416), gap=16, bg=(12, 12, 14)):
    rows = -(-len(files) // cols)
    sheet = Image.new("RGB", (cols * thumb[0] + (cols + 1) * gap, rows * thumb[1] + (rows + 1) * gap), bg)
    for i, f in enumerate(files):
        im = Image.open(f).convert("RGB").resize(thumb, Image.LANCZOS)
        sheet.paste(im, (gap + (i % cols) * (thumb[0] + gap), gap + (i // cols) * (thumb[1] + gap)))
    sheet.save(out)
    return out


if __name__ == "__main__":
    pts = points()
    files = [render(palette=name, pts=pts) for name in PALETTES]
    print("saved", len(files), "palettes;", contact_sheet(files, ROOT / "gallery" / "de_jong_palettes.png"))
