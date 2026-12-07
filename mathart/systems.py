"""
The math. Two kinds of system live here:

FLOWS  (Lorenz, Rossler, Aizawa) are differential equations: they say how fast
       a point is moving at every moment. We follow one point forward in tiny
       time steps with RK4 and get a single long, smooth trail.

MAPS   (Clifford, de Jong) jump straight from one point to the next.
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
    return ((z - b) * x - d * y,
            d * x + (z - b) * y,
            c + a * z - z ** 3 / 3 - (x * x + y * y) * (1 + e * z) + f * z * x ** 3)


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
