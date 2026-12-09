"""
The math. Two kinds of system live here:

FLOWS  (Lorenz, Rossler, Aizawa, Thomas, Halvorsen, Dadras) are differential equations: they say how fast
       a point is moving at every moment. We follow one point forward in tiny
       time steps with RK4 and get a single long, smooth trail.

MAPS   (Clifford, de Jong, logistic) jump straight from one point to the next.
       We start thousands of points at once and iterate them all together,
       then count where they land. The counts become a brightness image.
"""
import numpy as np

# ---------------------------------------------------------------- flows

def lorenz(x, y, z, sigma=10.0, rho=28.0, beta=8.0 / 3.0):
    return sigma * (y - x), x * (rho - z) - y, x * y - beta * z


def rossler(x, y, z, a=0.2, b=0.2, c=5.7):
    return -y - z, x + a * y, b + z * (x - c)


def aizawa(x, y, z, a=0.95, b=0.7, c=0.6, d=3.5, e=0.25, f=0.1):
    """Usually called the Aizawa attractor, but it's a version of the system
    William Langford introduced in 1984; the equations aren't in Aizawa's papers."""
    return ((z - b) * x - d * y,
            d * x + (z - b) * y,
            c + a * z - z ** 3 / 3 - (x * x + y * y) * (1 + e * z) + f * z * x ** 3)


def thomas(x, y, z, b=0.208186):
    """Thomas (1999): the same rule on every axis, just rotated, so the shape is
    symmetric under swapping x -> y -> z. b is a friction term; lower it and the
    motion gets wilder (at b = 0 it becomes a random walk with no friction at all)."""
    return np.sin(y) - b * x, np.sin(z) - b * y, np.sin(x) - b * z


def halvorsen(x, y, z, a=1.89):
    """Halvorsen: also cyclically symmetric, but with squares instead of sines.
    It folds into three linked lobes, one per axis."""
    return (-a * x - 4 * y - 4 * z - y * y,
            -a * y - 4 * z - 4 * x - z * z,
            -a * z - 4 * x - 4 * y - x * x)


def dadras(x, y, z, a=3.0, b=2.7, c=1.7, d=2.0, e=9.0):
    """Dadras-Momeni (2009): a two-scroll attractor that looks like two
    interlocking wings seen edge-on."""
    return y - a * x + b * y * z, c * y - x * z + z, d * x * y - e * z


def integrate(f, start, dt, steps, burn_in=0, **params):
    """Follow one point with 4th-order Runge-Kutta. Returns an array of shape (steps, 3).

    LEARN: RK4 takes four slope samples per step and averages them, so it stays
    accurate with much bigger steps than the simple "position += velocity * dt".
    Plain Python floats are used on purpose: for one point they're faster than numpy.
    """
    x, y, z = map(float, start)
    out = np.empty((steps, 3))
    h2, h6 = dt / 2, dt / 6
    for i in range(burn_in + steps):
        k1 = f(x, y, z, **params)
        k2 = f(x + h2 * k1[0], y + h2 * k1[1], z + h2 * k1[2], **params)
        k3 = f(x + h2 * k2[0], y + h2 * k2[1], z + h2 * k2[2], **params)
        k4 = f(x + dt * k3[0], y + dt * k3[1], z + dt * k3[2], **params)
        x += h6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        y += h6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        z += h6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])
        if i >= burn_in:
            out[i - burn_in] = (x, y, z)
    return out

# ---------------------------------------------------------------- maps

def clifford(x, y, a, b, c, d):
    return np.sin(a * y) + c * np.cos(a * x), np.sin(b * x) + d * np.cos(b * y)


def de_jong(x, y, a, b, c, d):
    return np.sin(a * y) - np.cos(b * x), np.sin(c * x) - np.cos(d * y)


def logistic_bifurcation(r_min=2.8, r_max=4.0, columns=8000, seeds=8, steps=400, burn_in=1000, rng=0):
    """The logistic map x' = r x (1 - x), run for every r across a range at once.

    LEARN: for each r we throw away the first `burn_in` steps (the transient) and
    keep the rest, which is wherever x settles. Plot those against r and you get
    the bifurcation diagram: one value, then 2, 4, 8... then chaos."""
    g = np.random.default_rng(rng)
    r = np.repeat(np.linspace(r_min, r_max, columns), seeds)
    x = g.uniform(0.05, 0.95, r.size)
    for _ in range(burn_in):
        x = r * x * (1 - x)
    xs = np.empty((steps, r.size))
    for i in range(steps):
        x = r * x * (1 - x)
        xs[i] = x
    return np.broadcast_to(r, xs.shape).ravel(), xs.ravel()


def iterate_map(f, params, seeds=200_000, steps=60, burn_in=20, rng=0):
    """Start many points at random and iterate them all together.
    Returns flat x, y arrays of every visited point after the burn-in."""
    g = np.random.default_rng(rng)
    x = g.uniform(-1, 1, seeds)
    y = g.uniform(-1, 1, seeds)
    xs, ys = [], []
    for i in range(burn_in + steps):
        x, y = f(x, y, *params)
        if i >= burn_in:
            xs.append(x.copy())
            ys.append(y.copy())
    return np.concatenate(xs), np.concatenate(ys)
