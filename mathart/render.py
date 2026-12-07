"""
Turning points into pictures.

A Canvas is one finished image: a background gradient, the artwork, and labels.
Everything is measured in pixels, so the same piece renders correctly at any
size: a MacBook wallpaper, a 4K screen, a phone, or a video frame.
"""
import numpy as np
import matplotlib

matplotlib.use("Agg")                      # draw to files, never open a window
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.collections import LineCollection
from matplotlib.colors import LinearSegmentedColormap

from .palettes import PALETTES

SIZES = {
    "mac":        (2560, 1664),   # the original Aizawa wallpaper size
    "mac-retina": (5120, 3328),
    "4k":         (3840, 2160),
    "phone":      (1290, 2796),
    "video":      (1920, 1080),
    "square":     (2048, 2048),
    # prints, at 300 dpi
    "print-square": (4800, 4800),  # 16 x 16 in
    "print-poster": (3600, 5400),  # 12 x 18 in, the 2:3 poster ratio (also fits 24 x 36)
}
DPI = 100


def _font(weight="SemiBold"):
    """Inter if it's installed (it is on my Mac), otherwise matplotlib's default."""
    for path in fm.findSystemFonts():
        name = path.replace("\\", "/").split("/")[-1]
        if name.startswith("Inter-") and weight in name and "Italic" not in name:
            return fm.FontProperties(fname=path)
    return fm.FontProperties(weight="bold" if weight != "Regular" else "normal")


TITLE_FONT = _font("SemiBold")


def colormap(palette):
    return LinearSegmentedColormap.from_list(palette, PALETTES[palette]["colors"])


def project(xyz, azim=45.0, elev=20.0):
    """Rotate 3D points and flatten them onto the screen (an orthographic camera).

    LEARN: turn the whole shape around the vertical axis by `azim`, tilt it toward
    you by `elev`, then drop the depth coordinate. Changing `azim` frame by frame
    is what makes the camera orbit in the animated loops.
    """
    p = xyz - (xyz.max(axis=0) + xyz.min(axis=0)) / 2
    a, e = np.radians(azim), np.radians(elev)
    x = p[:, 0] * np.cos(a) - p[:, 1] * np.sin(a)
    y = p[:, 0] * np.sin(a) + p[:, 1] * np.cos(a)
    v = p[:, 2] * np.cos(e) - y * np.sin(e)
    return x, v


class Canvas:
    def __init__(self, size="mac", palette="glacier"):
        self.W, self.H = SIZES[size] if isinstance(size, str) else size
        self.portrait = self.H > self.W
        self.wide = self.W / self.H > 1.3              # a screen, not a square or a print
        self.palette = PALETTES[palette]
        self.cmap = colormap(palette)
        # s: how big a "pixel" of design is here, relative to the 2560-wide Mac wallpaper
        self.s = (self.W / 1290 * 0.9) if self.portrait else min(self.W, self.H * 1.5385) / 2560

        self.fig = plt.figure(figsize=(self.W / DPI, self.H / DPI), dpi=DPI)
        bg = self.fig.add_axes([0, 0, 1, 1])
        bottom, top = self.palette["bg"]
        bg.imshow(np.linspace(0, 1, 1024).reshape(-1, 1), aspect="auto", origin="lower",
                  extent=[0, 1, 0, 1], cmap=LinearSegmentedColormap.from_list("bg", [bottom, top]))
        bg.set_axis_off()
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, self.W)
        self.ax.set_ylim(0, self.H)
        self.ax.set_axis_off()
        self.ax.patch.set_alpha(0)

    # ------------------------------------------------------------ layout
    def fit(self, u, v, box=None, rotate=False):
        """Scale points to fill a box on the canvas, keeping their shape.
        box = (left, bottom, right, top) as fractions of the canvas."""
        if rotate:
            u, v = -v, u
        if box is None:
            box = ((0.12, 0.30, 0.88, 0.80) if self.portrait else
                   (0.18, 0.18, 0.82, 0.88) if self.wide else
                   (0.14, 0.24, 0.86, 0.90))           # square: leave a band for the labels
        x0, y0, x1, y1 = box[0] * self.W, box[1] * self.H, box[2] * self.W, box[3] * self.H
        k = min((x1 - x0) / np.ptp(u), (y1 - y0) / np.ptp(v))
        cu, cv = (u.max() + u.min()) / 2, (v.max() + v.min()) / 2
        return (x0 + x1) / 2 + (u - cu) * k, (y0 + y1) / 2 + (v - cv) * k

    # ------------------------------------------------------------ drawing
    def glow_lines(self, px, py, width=1.0, alpha=0.7, glow=True, t=None):
        """A trail drawn as one line through every point, colored from dark to bright
        along its length. Two faint, wide passes underneath make it glow."""
        seg = np.stack([np.column_stack([px[:-1], py[:-1]]),
                        np.column_stack([px[1:], py[1:]])], axis=1)
        colors = self.cmap(np.linspace(0, 1, len(seg)) if t is None else t[:-1])
        lw = 1.9 * self.s * width                      # points; matches the Aizawa line weight
        passes = [(lw * 5, 0.025), (lw * 2.4, 0.07), (lw, alpha)] if glow else [(lw, alpha)]
        for w, a in passes:
            c = colors.copy()
            c[:, 3] = a
            self.ax.add_collection(LineCollection(seg, colors=c, linewidths=w, capstyle="round"))

    def density(self, px, py, gamma=0.5, scale=1.0, contrast=1.0, vmax=None):
        """Count how many points land on each pixel, then color by the count.

        LEARN: maps produce millions of points that land on top of each other.
        A log scale keeps the rare outer wisps visible next to the crowded core,
        like a long-exposure photo."""
        w, h = int(self.W * scale), int(self.H * scale)
        hist, _, _ = np.histogram2d(py, px, bins=(h, w), range=[[0, self.H], [0, self.W]])
        level = np.log1p(hist * contrast)
        # vmax fixes the brightness scale across video frames, so they don't flicker
        level /= (np.log1p(vmax * contrast) if vmax else level.max()) or 1
        level = np.clip(level, 0, 1)
        level **= gamma
        rgba = self.cmap(level)
        rgba[..., 3] = np.clip(level * 1.6, 0, 1)
        self.ax.imshow(rgba, origin="lower", extent=[0, self.W, 0, self.H],
                       interpolation="antialiased", zorder=2)

    def level_grid(self):
        """An empty brightness grid the size of the canvas, for pieces that build
        their density image in parts (like a grid of small attractors)."""
        return np.zeros((self.H, self.W))

    def add_level(self, level, px, py, box_px, gamma=0.55):
        """Count points inside one rectangle of the canvas and write the brightness there,
        scaled to that rectangle's own range (so faint and dense panels both show up)."""
        x0, y0, x1, y1 = (int(round(v)) for v in box_px)
        hist, _, _ = np.histogram2d(py, px, bins=(y1 - y0, x1 - x0), range=[[y0, y1], [x0, x1]])
        lv = np.log1p(hist)
        lv /= lv.max() or 1
        level[y0:y1, x0:x1] = np.maximum(level[y0:y1, x0:x1], lv ** gamma)

    def show_level(self, level):
        rgba = self.cmap(level)
        rgba[..., 3] = np.clip(level * 1.6, 0, 1)
        self.ax.imshow(rgba, origin="lower", extent=[0, self.W, 0, self.H],
                       interpolation="antialiased", zorder=2)

    # ------------------------------------------------------------ text
    def labels(self, title, subtitle=None, equation=None):
        """Title and subtitle bottom-left, equation bottom-right, kept clear of the Dock
        (Mac) or the home bar (phone)."""
        ink = self.palette["ink"]
        px_to_pt = 72 / DPI
        title_px, sub_px, eq_px = 31 * self.s, 22 * self.s, 27 * self.s
        if self.portrait:
            x, ys = 0.08, (0.135, 0.115, 0.085)
            self.fig.text(x, ys[0], title.upper(), fontsize=title_px * px_to_pt, color=ink,
                          alpha=0.6, fontproperties=TITLE_FONT)
            if subtitle:
                self.fig.text(x, ys[1], subtitle, fontsize=sub_px * px_to_pt, color=ink,
                              alpha=0.45, fontproperties=TITLE_FONT)
            if equation:
                self.fig.text(x, ys[2], equation, fontsize=eq_px * px_to_pt, color=ink, alpha=0.5)
            return
        self.fig.text(0.06, 0.11, title.upper(), fontsize=title_px * px_to_pt, color=ink,
                      alpha=0.55, fontproperties=TITLE_FONT)
        if subtitle:
            self.fig.text(0.06, 0.08, subtitle, fontsize=sub_px * px_to_pt, color=ink,
                          alpha=0.45, fontproperties=TITLE_FONT)
        if equation:
            self.fig.text(0.94, 0.08, equation, fontsize=eq_px * px_to_pt, color=ink,
                          alpha=0.55, ha="right", va="bottom")

    def save(self, path):
        self.fig.savefig(path, dpi=DPI)
        plt.close(self.fig)
        return path

    def to_array(self):
        """The finished frame as an RGB array (used for video frames)."""
        self.fig.canvas.draw()
        img = np.asarray(self.fig.canvas.buffer_rgba())[..., :3].copy()
        plt.close(self.fig)
        return img
