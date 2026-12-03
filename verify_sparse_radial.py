"""Numerical checks of two finite ingredients in the smooth-shell proof."""

import math
from fractions import Fraction


def bump(x):
    if x <= 0 or x >= 1:
        return 0.0
    return math.exp(4.0 - 1.0 / (x * (1.0 - x)))


def rotate(state, phase):
    u, v = state
    c, s = math.cos(phase), math.sin(phase)
    return c * u + s * v, c * v - s * u


def propagate(state, k, amplitude, steps):
    step = 1.0 / steps

    def rhs(x, u, v):
        return k * v, (amplitude * bump(x) / k - k) * u

    def advance(initial, slope, scale):
        return tuple(v + scale * d for v, d in zip(initial, slope))

    for i in range(steps):
        x = i * step
        s1 = rhs(x, *state)
        s2 = rhs(x + step / 2, *advance(state, s1, step / 2))
        s3 = rhs(x + step / 2, *advance(state, s2, step / 2))
        s4 = rhs(x + step, *advance(state, s3, step))
        state = advance(state, tuple((a + 2*b + 2*c + d)/6
                                     for a, b, c, d in zip(s1, s2, s3, s4)), step)
    return state


def transfer_checks():
    largest_fraction = 0.0
    refinement_error = 0.0
    # k, old amplitude, core scattering phase and shell strength vary independently.
    for k in (1.0, 1.4, 2.0):
        for phase in (0.0, 0.3, 1.02, 2.6):
            for norm in (0.03, 1.0, 42.0):
                initial = rotate((0.0, norm), phase)
                for a in (0.003, 0.04, 0.2):
                    coarse = propagate(initial, k, a, 64)
                    fine = propagate(initial, k, a, 128)
                    error = math.dist(fine, rotate(initial, k)) / norm
                    # The exact upper bound uses ||W||_1 <= width * max W = 1.
                    bound = math.expm1(abs(a) / k)
                    largest_fraction = max(largest_fraction, error / bound)
                    refinement_error = max(refinement_error, math.dist(fine, coarse) / norm)
                    assert error < bound
                    ratio = norm / math.hypot(*fine)
                    assert abs(math.log(ratio)) <= abs(a) / k
    assert refinement_error < 2e-8
    print(f"108 transfers, max observed error / Gronwall bound = {largest_fraction:.6f}")
    print(f"max relative change on doubling RK4 resolution = {refinement_error:.3e}")


def flux_checks():
    # k in [1,2], angular coordinate is uniform in [-1,1].
    # Each k is a conditional energy, so mixtures may use arbitrary weights.
    k_min, k_max = 1, 2
    lower_bound = Fraction(k_min, 8*k_max)
    midpoint_count = 40000
    for k in (Fraction(1), Fraction(5, 4), Fraction(7, 4), Fraction(2)):
        upper = k_min / (2 * k)
        lower = k_min / (4 * k)
        exact_mass = (upper - lower) / 2
        # Count angular midpoints crossing between the two times directly.
        upper, lower = float(upper), float(lower)
        count = sum(lower < (2*i+1)/midpoint_count - 1 <= upper
                    for i in range(midpoint_count))
        measured = count / midpoint_count
        assert abs(float(exact_mass) - measured) <= 1.0 / midpoint_count
        assert exact_mass >= lower_bound
        print(f"k = {str(k):>3}: direct angular fraction {measured:.6f}, exact {exact_mass}")
    print(f"uniform positive lower bound for all spectral weights = {lower_bound}")


if __name__ == "__main__":
    transfer_checks()
    flux_checks()
    print("PASS")
