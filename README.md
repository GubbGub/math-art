# Math Art

A collection of generative artworks built from mathematical systems, dynamical equations, and computational visualization.

This project explores the beauty of chaos, flow fields, attractors, and emergent structure through code. Each piece starts from a mathematical model and is rendered into an image or animation that feels both scientific and artistic.

![Lorenz attractor](gallery/lorenz.png)

## Gallery

### Attractors

| | |
|---|---|
| ![Lorenz](gallery/lorenz.png) | ![Rössler](gallery/rossler.png) |
| **Lorenz attractor** (1963). Edward Lorenz found it while simplifying a model of air convection. Two starting points that are almost the same drift apart quickly: the "butterfly effect". | **Rössler attractor** (1976). Built to be about as simple as a chaotic flow can be: only one nonlinear term. The point spirals outward, gets flung up, and folds back in. |
| ![Aizawa](aizawa_wallpaper.png) | ![Clifford](clifford_wallpaper.png) |
| **Aizawa attractor**. The original piece: a dense, ribbon-like structure in glacier blue. The usual name is probably a mix-up: the equations [aren't in Yoji Aizawa's papers](https://arxiv.org/abs/1905.08828), and they're a version of a system William Langford introduced in 1984 to study how a torus breaks down into chaos. | **Clifford attractor**. A map rather than a flow, plotted point by point into a neon, floral structure. |
| ![Thomas](gallery/thomas.png) | ![Halvorsen](gallery/halvorsen.png) |
| **Thomas attractor** (1999). The same rule on every axis, only rotated. Seen straight down its diagonal, the symmetry shows as a six-armed pinwheel. *b* is friction; at *b* = 0.18 the point never settles. | **Halvorsen attractor**. Also symmetric across the three axes, but built from squares instead of sines. It folds into a three-lobed knot, one lobe per axis. |
| ![Dadras](gallery/dadras.png) | |
| **Dadras attractor** (2009). Two scrolls joined at a sharp waist. The faint outer arcs are rare long excursions before the point falls back in. | |

### Palettes

The same Peter de Jong attractor in every palette in [`mathart/palettes.py`](mathart/palettes.py). The math never changes; only the color does.

![de Jong in seven palettes](gallery/de_jong_palettes.png)

Full-size versions are in [`gallery/palettes/`](gallery/palettes/).

### Animated loops

All three loops are seamless: the last frame leads straight back into the first.

[![Thomas drawing itself](loops/thomas_draw_poster.jpg)](loops/thomas_draw.mp4)

**[Thomas, drawing itself](loops/thomas_draw.mp4)**. One point starts just off the origin and its trail grows into the pinwheel: slowly at first while it spirals out, then faster. It holds, fades, and starts again.

| [![Lorenz orbit](loops/lorenz_orbit_poster.jpg)](loops/lorenz_orbit.mp4) | [![Clifford morph](loops/clifford_morph_poster.jpg)](loops/clifford_morph.mp4) |
|---|---|
| **[Lorenz orbit](loops/lorenz_orbit.mp4)**. The camera circles the attractor once, 360° in 12 seconds. | **[Clifford morph](loops/clifford_morph.mp4)**. Parameters *a* and *b* travel around a small circle and return to the start, so the shape keeps reshaping itself. |

### Parameter studies

Same equations, different numbers.

![Lorenz rho study](gallery/studies/lorenz_rho.png)

**Lorenz, as ρ increases.** At ρ = 14 every trajectory spirals in and comes to rest. At ρ = 28 it's chaos. At ρ = 99.96 and ρ = 160, order comes back as loops that repeat exactly.

![Clifford parameter grid](gallery/studies/clifford_grid.png)

**Clifford, across a grid of (a, b).** Small steps in the parameters can turn a full, cloudy shape into a few thin threads.

![Logistic map bifurcation diagram](gallery/logistic_bifurcation.png)

**The logistic map, x' = r x (1 − x).** For each r (left to right), run the rule a long time and plot every value x keeps visiting. One value, then two at r = 3, four near 3.449, eight, and so on until the splits pile up around 3.57 and it becomes chaos. The clear stripes inside the chaos are windows where order briefly returns; the widest, near 3.83, cycles through 3 values.

### Wallpapers

Ready-to-use wallpapers in [`wallpapers/`](wallpapers/), one folder per piece (Aizawa, Lorenz, Rössler, de Jong, Thomas, Halvorsen, Dadras, and the logistic map):

| File | Size | For |
|---|---|---|
| `mac-retina.png` | 5120 × 3328 | MacBook, same shape as the original Aizawa wallpaper |
| `4k.png` | 3840 × 2160 | most desktop monitors |
| `phone.png` | 1290 × 2796 | iPhone, with the art kept clear of the clock and the home bar |

### Prints

Print-ready files in [`prints/`](prints/), the same eight pieces at 300 dpi. They're saved as high-quality JPEG, which is what most print shops ask for.

| File | Size | Prints at |
|---|---|---|
| `square.jpg` | 4800 × 4800 | 16 × 16 in |
| `poster.jpg` | 3600 × 5400 | 12 × 18 in, the 2:3 poster ratio (scales up to 24 × 36 in) |

On the tall formats (phone and poster), Lorenz stands upright and the bifurcation diagram turns so that *r* runs from bottom to top.

## How it works

There are two kinds of system here, drawn in two different ways.

**Flows** (Lorenz, Rössler, Aizawa, Thomas, Halvorsen, Dadras) are differential equations: they say how fast a point is moving at every moment. One point is followed forward in tiny time steps with 4th-order Runge–Kutta, and its path is drawn as a single glowing line that runs from dark to bright.

**Maps** (Clifford, de Jong, logistic) jump straight from one point to the next. Hundreds of thousands of points are started at once and iterated together, then the image counts how many land on each pixel. A log scale keeps the faint outer wisps visible next to the crowded core, like a long-exposure photo.

## Project structure

```text
math-art/
├── mathart/                  the shared toolkit
│   ├── systems.py            the equations, plus the RK4 integrator and map iteration
│   ├── render.py             canvas, glow lines, density, labels, export sizes
│   ├── palettes.py           named palettes and their background gradients
│   └── video.py              pipes frames into an MP4 with ffmpeg
├── pieces/                   one script per artwork
│   ├── lorenz.py, rossler.py, aizawa.py
│   ├── thomas.py, halvorsen.py, dadras.py
│   ├── de_jong_palettes.py
│   ├── logistic_bifurcation.py
│   ├── loop_lorenz_orbit.py, loop_clifford_morph.py, loop_thomas_draw.py
│   └── study_lorenz_rho.py, study_clifford_grid.py
├── export_wallpapers.py      every piece at every wallpaper or print size
├── gallery/                  the rendered images
├── loops/                    the animated loops (MP4) and their posters
├── wallpapers/               ready-to-use wallpapers
├── prints/                   300 dpi square and poster prints
├── aizawa_wallpaper.py       the original Aizawa piece
└── clifford_attractor.py     the original Clifford piece
```

## Setup

Install dependencies (the loops also need [ffmpeg](https://ffmpeg.org/)):

```bash
pip install numpy scipy matplotlib pillow
```

Render any piece:

```bash
python pieces/lorenz.py                 # one wallpaper   -> gallery/lorenz.png
python pieces/de_jong_palettes.py       # all palettes    -> gallery/palettes/
python pieces/loop_lorenz_orbit.py      # an animated loop -> loops/lorenz_orbit.mp4
python pieces/study_lorenz_rho.py       # a parameter study -> gallery/studies/
python export_wallpapers.py             # every wallpaper at every size
python export_wallpapers.py lorenz phone   # or just one piece and one size
python export_wallpapers.py --prints    # square and poster prints
```

The original pieces still run on their own:

```bash
python aizawa_wallpaper.py
python clifford_attractor.py
```

Text uses the Inter font when it's installed and falls back to the default font when it isn't.

## Adding a new piece

1. Add the equations to `mathart/systems.py`.
2. Copy `pieces/lorenz.py` (for a flow) or `pieces/de_jong_palettes.py` (for a map), and swap in the new system, title and equation.
3. Add it to `PIECES` in `export_wallpapers.py` to get every wallpaper size.

## Ideas for what's next

- a Lyapunov fractal: the logistic map, but alternating between two values of r
- a "butterfly effect" loop: two Lorenz trails that start a hair apart and slowly separate
- a light, print-friendly palette for every piece

## License

This project is intended for personal, artistic, and educational exploration. If you reuse any of the visuals, please credit the project and original author.
