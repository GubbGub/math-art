"""
Animated loop: the Thomas attractor drawing itself from a single point.

One point starts just off the origin and is followed forward in time. The
video shows its trail growing: slowly at first while it spirals away from the
origin, then faster as it fills out the pinwheel. It holds the finished shape
for a moment, fades out, and starts again, so it loops.

How it stays fast: a finished frame is just the previous frame plus the newest
piece of trail. So each frame draws only that new piece on a transparent layer
and stacks it on top, instead of redrawing thousands of segments every time.

Run:  python pieces/loop_thomas_draw.py   (writes loops/thomas_draw.mp4 + a poster)
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np
from PIL import Image

from mathart.systems import thomas, integrate
from mathart.render import Canvas, project
from mathart.video import VideoWriter
from thomas import PARAMS, EQUATION

FPS, SIZE = 24, (1920, 1080)
DRAW, HOLD, FADE = 14.0, 1.5, 1.0          # seconds
STEPS = 60_000


def over(dst, src):
    """Paint an RGBA layer (0-255) over an RGB image (float 0-1): the "over" operator."""
    a = src[..., 3:4] / 255.0
    return dst * (1 - a) + src[..., :3] / 255.0 * a


def layer(px, py, t, palette):
    """One transparent frame with only this piece of trail on it."""
    c = Canvas(SIZE, palette)
    c.fig.axes[0].remove()                  # drop the background gradient
    c.fig.patch.set_alpha(0)
    c.glow_lines(px, py, width=0.8, alpha=0.6, t=t)
    c.fig.canvas.draw()
    img = np.asarray(c.fig.canvas.buffer_rgba()).astype(float)
    import matplotlib.pyplot as plt
    plt.close(c.fig)
    return img


def head_sprite(radius):
    """A soft round glow for the moving point."""
    r = np.arange(-radius * 3, radius * 3 + 1)
    d2 = r[:, None] ** 2 + r[None, :] ** 2
    return np.exp(-d2 / (2 * radius ** 2))


if __name__ == "__main__":
    palette = "kintsugi"
    pts = integrate(thomas, (0.1, 0.0, 0.0), dt=0.03, steps=STEPS, **PARAMS)   # no burn-in: start at the point
    u, v = project(pts, azim=45, elev=35.26)

    # the background and labels never change, so render them once
    bgc = Canvas(SIZE, palette)
    px, py = bgc.fit(u, v, (0.30, 0.16, 0.70, 0.90))
    bgc.labels("Thomas attractor", "One point, followed from the start", EQUATION)
    background = bgc.to_array().astype(float) / 255.0

    t = np.linspace(0.3, 1, STEPS)                   # color by time; skip the darkest colors so the start shows
    n_draw, n_hold, n_fade = int(DRAW * FPS), int(HOLD * FPS), int(FADE * FPS)
    # ease in: the first frames add only a few points, so you see where it starts
    ends = (STEPS - 1) * (np.arange(1, n_draw + 1) / n_draw) ** 1.6
    ends = np.maximum(ends.astype(int), 2)

    sprite = head_sprite(radius=5)
    ink = np.array(Image.new("RGB", (1, 1), "#FFF4D6").getpixel((0, 0))) / 255.0
    H = SIZE[1]

    out = ROOT / "loops" / "thomas_draw.mp4"
    video = VideoWriter(out, SIZE, fps=FPS, crf=22)
    acc, start = background.copy(), 0
    for f, end in enumerate(ends):
        if end > start:
            acc = over(acc, layer(px[start:end + 1], py[start:end + 1], t[start:end + 1], palette))
            start = end
        frame = acc.copy()
        # the bright moving point (image rows run top to bottom, so flip y)
        cx, cy, k = int(px[end]), int(H - py[end]), sprite.shape[0] // 2
        ys, xs = slice(cy - k, cy + k + 1), slice(cx - k, cx + k + 1)
        frame[ys, xs] = np.clip(frame[ys, xs] + sprite[..., None] * ink * 0.9, 0, 1)
        video.add((frame * 255).astype(np.uint8))
        if f % 48 == 0:
            print(f"frame {f}/{n_draw}")

    final = (acc * 255).astype(np.uint8)
    Image.fromarray(final).save(ROOT / "loops" / "thomas_draw_poster.jpg", quality=88)
    for _ in range(n_hold):
        video.add(final)
    for i in range(1, n_fade + 1):                   # fade back to the empty background
        a = i / n_fade
        video.add(((acc * (1 - a) + background * a) * 255).astype(np.uint8))
    video.close()
    print("saved", out)
