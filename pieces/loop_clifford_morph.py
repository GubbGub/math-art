"""
Animated loop: a Clifford attractor whose parameters travel around a circle.

a and b move around a small circle in parameter space and end where they
started, so the shape morphs continuously and the video loops seamlessly.
Every frame reuses the same starting points, which keeps the motion smooth.

Run:  python pieces/loop_clifford_morph.py   (writes loops/clifford_morph.mp4 + a poster)
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np
from PIL import Image

from mathart.systems import clifford, iterate_map
from mathart.render import Canvas
from mathart.video import VideoWriter

FPS, SECONDS, SIZE = 24, 12, (1920, 1080)
CENTER = (-1.4, 1.6)          # the classic Clifford parameters for a and b
RADIUS = 0.22
C, D = 1.0, 0.7
START = 0.7 * np.pi   # where on the circle the loop (and its poster frame) begins
EQUATION = r"$x' = \sin(ay) + c\cos(ax),\quad y' = \sin(bx) + d\cos(by)$"


def frame(theta):
    a = CENTER[0] + RADIUS * np.cos(theta)
    b = CENTER[1] + RADIUS * np.sin(theta)
    x, y = iterate_map(clifford, (a, b, C, D), seeds=90_000, steps=30, burn_in=15, rng=7)
    c = Canvas(SIZE, "neon")
    # fixed framing: |x| <= 1 + |c| and |y| <= 1 + |d| for every a, b
    k = min(0.62 * c.W / (2 * (1 + C)), 0.74 * c.H / (2 * (1 + D)))
    px, py = c.W / 2 + x * k, c.H * 0.54 + y * k
    c.density(px, py, gamma=0.6)
    c.labels("Clifford attractor", f"a = {a:+.3f}    b = {b:+.3f}    c = {C}    d = {D}", EQUATION)
    return c.to_array()


if __name__ == "__main__":
    out = ROOT / "loops" / "clifford_morph.mp4"
    # LEARN: the fine grain changes every frame, which is expensive to compress.
    # A light temporal denoise (hqdn3d) cuts the file to about a third with no visible loss.
    video = VideoWriter(out, SIZE, fps=FPS, crf=26, vf="hqdn3d=1.5:1.5:6:6")
    n = FPS * SECONDS
    for i in range(n):
        img = frame(START + 2 * np.pi * i / n)
        video.add(img)
        if i == 0:
            Image.fromarray(img).save(ROOT / "loops" / "clifford_morph_poster.jpg", quality=88)
        if i % 48 == 0:
            print(f"frame {i}/{n}")
    video.close()
    print("saved", out)
