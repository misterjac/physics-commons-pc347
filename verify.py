"""Numerical checks of PC-347. Run with python3 -I verify.py (standard library)."""

import cmath
import math
import sys


def simpson_grid(lo, hi, intervals):
    """Nodes and weights for the composite Simpson rule."""
    assert intervals > 0 and intervals % 2 == 0
    step = (hi - lo) / intervals
    for i in range(intervals + 1):
        weight = 1 if i in (0, intervals) else (4 if i % 2 else 2)
        yield lo + i * step, weight * step / 3


def fourier_packet(p):
    """Unnormalized double bump in momentum, with smooth, disjoint supports."""
    center, width, amplitude = (1.55, 1.0, 1.0) if p > 0 else (-1.25, 0.62, 0.66)
    u = (p - center) / width
    if abs(u) >= 1:
        return 0j
    return amplitude * math.exp(-1 / (1 - u * u)) * cmath.exp(1j * (0.32 * p * p - 2.4 * p))


def free_window(distance, n_p, n_t):
    # m = hbar = 1. A normalized transverse factor drops out of all plane integrals.
    # Directions are coherent in the true current, separate outcome channels in ABK.
    time_lo, time_hi = 0.54, 0.75
    nodes = []
    norm = 0.0
    for lo, hi in ((-1.87, -0.63), (0.55, 2.55)):
        for p, w in simpson_grid(lo, hi, n_p):
            phi = fourier_packet(p)
            norm += w * abs(phi) ** 2
            nodes.append((p, -0.5 * p * p, math.sqrt(abs(p)), w * phi * cmath.exp(1j * distance * p)))
    limit = sum(w * abs(fourier_packet(p)) ** 2 for p, w in
                simpson_grid(1 / time_hi, 1 / time_lo, n_p)) / norm

    flux_mass, abk_mass = 0.0, 0.0
    for t, w in simpson_grid(distance * time_lo, distance * time_hi, n_t):
        wave, momentum_wave = 0j, 0j
        negative, positive = 0j, 0j
        for p, frequency, speed_root, amplitude in nodes:
            v = amplitude * cmath.exp(1j * t * frequency)
            wave += v
            momentum_wave += p * v
            if p < 0:
                negative += speed_root * v
            else:
                positive += speed_root * v
        flux_mass += w * (wave.conjugate() * momentum_wave).real
        abk_mass += w * (abs(negative) ** 2 + abs(positive) ** 2)
    scale = 2 * math.pi * norm
    return abk_mass / scale, flux_mass / scale, limit


def test_far_field():
    print("Free plane, scaled time window [0.54 L, 0.75 L], m = hbar = 1")
    print(" L       ABK mass       flux mass    momentum limit    |ABK-flux|")
    errors = []
    for distance in (20, 80, 320):
        abk, flux, limit = free_window(distance, 480, 120)
        errors.append((abs(abk - limit), abs(flux - limit), abs(abk - flux)))
        print(f"{distance:3d}   {abk:13.9f}   {flux:13.9f}   {limit:13.9f}   {errors[-1][2]:.3e}")
    refined = free_window(320, 960, 240)
    change = max(abs(a - b) for a, b in zip(refined, (abk, flux, limit)))
    print(f"Maximum change after doubling both quadrature grids at L=320: {change:.3e}")
    assert change < 1e-8
    assert all(all(x < y for x, y in zip(late, early)) for early, late in zip(errors, errors[1:]))
    assert errors[-1][0] < 0.015 and errors[-1][1] < 0.015 and errors[-1][2] < 1e-4


# Two-by-two matrices as row-major tuples. The two sites lie on opposite sides
# of a plane. Gauge transformations are independent phases on both sites.
IDENTITY = (1, 0, 0, 1)
BEFORE = (1, 0, 0, 0)
ZERO = (0, 0, 0, 0)


def multiply(a, b):
    return (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3],
            a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3])


def adjoint(a):
    return (a[0].conjugate(), a[2].conjugate(), a[1].conjugate(), a[3].conjugate())


def add(a, b, weight=1):
    return tuple(x + weight * y for x, y in zip(a, b))


def conjugate(u, a):
    return multiply(multiply(u, a), adjoint(u))


def inverse(a):
    determinant = a[0] * a[3] - a[1] * a[2]
    return tuple(z / determinant for z in (a[3], -a[1], -a[2], a[0]))


def difference(a, b):
    return max(abs(x - y) for x, y in zip(a, b))


def min_eigenvalue(a):
    assert difference(a, adjoint(a)) < 1e-12
    half_trace = (a[0].real + a[3].real) / 2
    radius = math.hypot((a[0].real - a[3].real) / 2, abs(a[1]))
    return half_trace - radius


def propagators(steps, reference):
    # Construct every U(n,reference) explicitly, also for n < reference.
    u = [None] * (len(steps) + 1)
    u[reference] = IDENTITY
    for i in range(reference, len(steps)):
        u[i + 1] = multiply(steps[i], u[i])
    for i in reversed(range(reference)):
        u[i] = multiply(adjoint(steps[i]), u[i + 1])
    return u


def finite_horizon(steps, reference, widths, c):
    u = propagators(steps, reference)
    cumulative = [None] * len(u)
    cumulative[-1] = IDENTITY
    gramian = ZERO
    for i in reversed(range(len(steps))):
        gramian = add(gramian, conjugate(adjoint(u[i]), BEFORE), widths[i] / c)
        cumulative[i] = inverse(add(IDENTITY, gramian))
    # First bin collects pre-window mass. At the numerical upper cutoff the
    # remaining dwell integral vanishes, hence F_N = I by construction.
    bins = [cumulative[0]] + [add(b, a, -1) for a, b in zip(cumulative, cumulative[1:])]
    return cumulative, bins


def test_resolvent():
    steps = []
    widths = []
    gauges = []
    for n in range(24):
        gauges.append((cmath.exp(0.13j * n*n), 0, 0, cmath.exp(-0.21j * n + 0.03j * n*n)))
        if n == 23:
            break
        widths.append(0.11 + 0.025 * (n % 5))
        angle = 0.42 + 0.17 * math.sin(0.4 * n)
        rotation = (math.cos(angle), -math.sin(angle), math.sin(angle), math.cos(angle))
        phase = (cmath.exp(0.2j * n), 0, 0, cmath.exp(-0.08j * n*n))
        steps.append(multiply(phase, rotation))
    gauged_steps = [multiply(multiply(gauges[n+1], step), adjoint(gauges[n]))
                    for n, step in enumerate(steps)]
    ref, shifted, c = 4, 17, 0.73
    cdf, bins = finite_horizon(steps, ref, widths, c)
    gauged, _ = finite_horizon(gauged_steps, ref, widths, c)
    translated, _ = finite_horizon(steps, shifted, widths, c)
    transport = propagators(steps, ref)[shifted]
    gauge_error = max(difference(b, conjugate(gauges[ref], a)) for a, b in zip(cdf, gauged))
    time_error = max(difference(b, conjugate(transport, a)) for a, b in zip(cdf, translated))
    total = ZERO
    for effect in bins:
        total = add(total, effect)
    minimum = min(min_eigenvalue(effect) for effect in bins)
    norm_error = difference(total, IDENTITY)
    print("Time-dependent two-site model, 23 intervals, sitewise time-dependent gauge")
    print(f"Gauge covariance residual (maximum absolute entry): {gauge_error:.3e}")
    print(f"Preparation-time covariance residual (maximum absolute entry): {time_error:.3e}")
    print(f"Minimum bin eigenvalue: {minimum:.3e}")
    print(f"Finite-window normalization residual (including lower-end mass): {norm_error:.3e}")
    assert max(gauge_error, time_error, norm_error) < 1e-12 and minimum > -1e-12
    # Ensure this model distinguishes a conjugated observable from an unchanged matrix.
    assert max(difference(a, b) for a, b in zip(cdf, gauged)) > 1e-2
    assert max(difference(a, b) for a, b in zip(cdf, translated)) > 1e-2


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that verification assertions are enabled.")
    print(f"Python {sys.version.split()[0]}, standard library")
    test_far_field()
    test_resolvent()
    print("PASS")
