"""
Export wallpapers at every size from one command.

    python export_wallpapers.py                  every piece, every size
    python export_wallpapers.py lorenz phone     just one piece and/or size

Sizes (see SIZES in mathart/render.py):
    mac-retina  5120 x 3328   MacBook, the same shape as the original Aizawa wallpaper
    4k          3840 x 2160   most desktop monitors
    phone       1290 x 2796   iPhone (Pro Max size; it crops cleanly on smaller ones)

Files land in wallpapers/<piece>/<size>.png
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "pieces"))
sys.path.insert(0, str(ROOT))

import aizawa, lorenz, rossler, de_jong_palettes

PIECES = {
    "aizawa":  (aizawa.render, aizawa.trail),
    "lorenz":  (lorenz.render, lorenz.trail),
    "rossler": (rossler.render, rossler.trail),
    "de_jong": (de_jong_palettes.render, de_jong_palettes.points),
}
SIZES = ["mac-retina", "4k", "phone"]


def main(args):
    pieces = [a for a in args if a in PIECES] or list(PIECES)
    sizes = [a for a in args if a in SIZES] or SIZES
    for name in pieces:
        render, data = PIECES[name]
        pts = data()                                   # simulate once, draw at every size
        for size in sizes:
            out = ROOT / "wallpapers" / name / f"{size}.png"
            out.parent.mkdir(parents=True, exist_ok=True)
            render(size=size, path=out, pts=pts)
            print("saved", out.relative_to(ROOT))


if __name__ == "__main__":
    main(sys.argv[1:])
