"""
Export wallpapers and prints at every size from one command.

    python export_wallpapers.py                  every piece, every wallpaper size
    python export_wallpapers.py lorenz phone     just one piece and/or size
    python export_wallpapers.py --prints         square and poster prints instead

Sizes (see SIZES in mathart/render.py):
    mac-retina  5120 x 3328   MacBook, the same shape as the original Aizawa wallpaper
    4k          3840 x 2160   most desktop monitors
    phone       1290 x 2796   iPhone (Pro Max size; it crops cleanly on smaller ones)

Prints (300 dpi, saved as high-quality JPEG, which print shops expect):
    print-square  4800 x 4800   16 x 16 in
    print-poster  3600 x 5400   12 x 18 in, the 2:3 poster ratio (scales to 24 x 36)

Files land in wallpapers/<piece>/<size>.png and prints/<piece>/<square|poster>.jpg
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "pieces"))
sys.path.insert(0, str(ROOT))

from PIL import Image

import aizawa, lorenz, rossler, de_jong_palettes, thomas, halvorsen, dadras, logistic_bifurcation

PIECES = {
    "aizawa":  (aizawa.render, aizawa.trail),
    "lorenz":  (lorenz.render, lorenz.trail),
    "rossler": (rossler.render, rossler.trail),
    "de_jong": (de_jong_palettes.render, de_jong_palettes.points),
    "thomas":    (thomas.render, thomas.trail),
    "halvorsen": (halvorsen.render, halvorsen.trail),
    "dadras":    (dadras.render, dadras.trail),
    "logistic":  (logistic_bifurcation.render, logistic_bifurcation.points),
}
SIZES = ["mac-retina", "4k", "phone"]
PRINTS = ["print-square", "print-poster"]


def main(args):
    prints = "--prints" in args
    allowed = PRINTS if prints else SIZES
    pieces = [a for a in args if a in PIECES] or list(PIECES)
    sizes = [a for a in args if a in allowed] or allowed
    for name in pieces:
        render, data = PIECES[name]
        pts = data()                                   # simulate once, draw at every size
        for size in sizes:
            if prints:
                out = ROOT / "prints" / name / f"{size.removeprefix('print-')}.jpg"
                out.parent.mkdir(parents=True, exist_ok=True)
                tmp = out.with_suffix(".tmp.png")
                render(size=size, path=tmp, pts=pts)
                # quality 95 with no chroma subsampling: no visible loss, a fraction of the PNG size
                Image.open(tmp).convert("RGB").save(out, quality=95, subsampling=0, dpi=(300, 300))
                tmp.unlink()
            else:
                out = ROOT / "wallpapers" / name / f"{size}.png"
                out.parent.mkdir(parents=True, exist_ok=True)
                render(size=size, path=out, pts=pts)
            print("saved", out.relative_to(ROOT))


if __name__ == "__main__":
    main(sys.argv[1:])
