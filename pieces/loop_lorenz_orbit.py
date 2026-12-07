"""
Animated loop: the camera orbits the Lorenz attractor once.

The trail itself never changes; only the viewing angle does, turning a full
360 degrees. Because the last frame lands right next to the first, the video
loops with no visible seam.

Run:  python pieces/loop_lorenz_orbit.py   (writes loops/lorenz_orbit.mp4 + a poster)
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np
from PIL import Image

from mathart.render import Canvas, project
from mathart.video import VideoWriter
from lorenz import trail, EQUATION

FPS, SECONDS, SIZE = 24, 12, (1920, 1080)


def frame(pts, azim, palette="indigo"):
    c = Canvas(SIZE, palette)
    # fit using a fixed scale for every angle, so the shape doesn't "breathe"
    u, v = project(pts, azim=azim, elev=14)
    r = np.abs(pts - (pts.max(0) + pts.min(0)) / 2)[:, :2].max()
    zr = np.ptp(pts[:, 2]) / 2
    k = min(0.27 * c.W / r, 0.27 * c.H / zr)
    px, py = c.W / 2 + u * k, c.H * 0.52 + v * k
    c.glow_lines(px, py, width=0.8)
    c.labels("Lorenz attractor", f"camera at {azim % 360:5.1f}°", EQUATION)
    return c.to_array()


if __name__ == "__main__":
    pts = trail(steps=24_000)
    out = ROOT / "loops" / "lorenz_orbit.mp4"
    video = VideoWriter(out, SIZE, fps=FPS)
    n = FPS * SECONDS
    for i in range(n):
        img = frame(pts, -60 + 360 * i / n)          # i/n never reaches 1, so no repeated frame
        video.add(img)
        if i == 0:
            Image.fromarray(img).save(ROOT / "loops" / "lorenz_orbit_poster.jpg", quality=88)
        if i % 48 == 0:
            print(f"frame {i}/{n}")
    video.close()
    print("saved", out)
