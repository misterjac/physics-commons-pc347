"""Reproduce the clock and logarithmic-flux checks with Python's standard library."""

import cmath
import math
import sys


def integrate(function, lo, hi, n):
    """Composite Simpson rule with an even number of subintervals."""
    assert n > 0 and n % 2 == 0
    step = (hi - lo) / n
    terms = [function(lo), function(hi)]
    for j in range(1, n):
        terms.append((4 if j % 2 else 2) * function(lo + step * j))
    return step * math.fsum(terms) / 3


def normal(x):
    return math.exp(-0.5 * x*x) / math.sqrt(2 * math.pi)


# The Hilbert space is l^2(Z), evolution by one period is the bilateral shift
# S|j> = |j-1>, and the clock is Q({j}) = |j><j|. Only the chosen initial
# vector has finite support. No wraparound or finite-volume clock is used.
SITES = (-4, -1, 0, 2, 7)
raw = (0.32 - 0.11j, 0.27 + 0.46j, 0.72 - 0.13j, -0.21 + 0.37j, 0.14 - 0.18j)
length = math.sqrt(sum(abs(z)**2 for z in raw))
STATE = tuple(z / length for z in raw)


def arc_kernel(j, k):
    # Matrix of the Fourier projection on 0 < theta < pi: the integral of
    # exp(i (j-k) theta)/(2 pi). The complementary mark is the other arc.
    n = j - k
    if n == 0:
        return 0.5
    return 1j / (math.pi * n) if n % 2 else 0


def plus_probability(amplitudes, sites):
    return sum((a.conjugate() * arc_kernel(j, k) * b).real
               for j, a in zip(sites, amplitudes) for k, b in zip(sites, amplitudes))


def joint(x, w, sites):
    # Density in x=t/w. sqrt(w A_w(wx)) acts diagonally in the clock basis.
    weighted = [z * math.sqrt(normal(x - j/w)) for j, z in zip(sites, STATE)]
    plus = plus_probability(weighted, sites)
    minus = sum(abs(z)**2 for z in weighted) - plus
    assert min(plus, minus) > -2e-15
    return plus, minus


def clock_test():
    undisturbed = plus_probability(STATE, SITES)
    # Separate numerical Fourier-space calculation of the undisturbed mark.
    fourier_mass = integrate(lambda theta: abs(sum(
        z * cmath.exp(-1j*j*theta) for j, z in zip(SITES, STATE)
    ))**2 / (2 * math.pi), 0.0, math.pi, 2048)
    assert abs(undisturbed - fourier_mass) < 1e-10
    # [Q({0}), M_plus]_{0,-1} is nonzero.
    commutator = abs(arc_kernel(0, -1))
    lag = 3
    shifted_sites = tuple(j - lag for j in SITES)
    covariance = max(abs(a - b) for w in (1, 3, 12) for x in (-1.9, 0, 0.41, 2.7)
                     for a, b in zip(joint(x, w, shifted_sites), joint(x + lag/w, w, SITES)))
    assert covariance < 1e-14 and commutator > 0.3
    print("Bilateral-shift clock on l^2(Z), two complementary momentum-arc marks")
    print(f"|[Q(0), M+]_(0,-1)| = {commutator:.9f}, undisturbed Pr(+) = {undisturbed:.9f}")
    print(f"Clock/mark covariance residual after three periods: {covariance:.3e}")
    print("  w      joint TV      mark drift   RMS(t/L) for L=w^2")
    errors = []
    for w in (1, 2, 4, 8, 16, 32, 64):
        # Gaussian omitted tails are bounded by the Gaussian mass beyond 10
        # standard deviations, both for the joint law and the comparison law.
        lo = min(0, min(SITES)/w) - 10
        hi = max(0, max(SITES)/w) + 10

        def distance(x):
            plus, minus = joint(x, w, SITES)
            target = normal(x)
            return (abs(plus - undisturbed*target) + abs(minus - (1-undisturbed)*target)) / 2

        tv = integrate(distance, lo, hi, 3072)
        plus_mass = integrate(lambda x: joint(x, w, SITES)[0], lo, hi, 1024)
        drift = abs(plus_mass - undisturbed)
        # Exact Gaussian overlap gives the independently calculated post-clock
        # mark probability; every off-diagonal term is attenuated by the clock.
        exact = sum((a.conjugate() * arc_kernel(j, k) * b).real *
                    math.exp(-((j-k)/w)**2/8)
                    for j, a in zip(SITES, STATE) for k, b in zip(SITES, STATE))
        assert abs(plus_mass - exact) < 1e-12
        mean_square_j = sum(j*j*abs(a)**2 for j, a in zip(SITES, STATE))
        rms = math.sqrt(w*w + mean_square_j) / w**2
        if w == 64:
            finer = integrate(distance, lo, hi, 6144)
            assert abs(tv - finer) < 2e-7
        errors.append((tv, rms))
        print(f"{w:3d}    {tv:10.7f}    {drift:10.7f}    {rms:12.8f}")
    assert all(t2 < t1 and r2 < r1 for (t1, r1), (t2, r2) in zip(errors, errors[1:]))
    assert errors[-1][0] < 0.01 and rms < 0.016
    print(f"TV quadrature change at w=64 after grid doubling: {abs(tv-finer):.3e}")


def velocity(log_time):
    return 1.2 + 0.4 * math.sin(log_time)


def flight_test(y):
    # Smooth compact support in positive flight time per distance.
    u = (y - 0.85) / 0.36
    return math.exp(-1 / (1 - u*u)) if abs(u) < 1 else 0.0


def actual_crossing_mark(log_distance):
    # z(T)=T v(log T) increases strictly since 1.2-0.4*sqrt(2)>0.
    # Its physical outward current is a unit atom at the unique crossing.
    lo, hi = log_distance - math.log(1.6), log_distance - math.log(0.8)
    for _ in range(60):
        mid = (lo + hi) / 2
        if mid + math.log(velocity(mid)) < log_distance:
            lo = mid
        else:
            hi = mid
    return flight_test(math.exp((lo + hi) / 2 - log_distance))


def log_flux_test():
    print("Kinematic check of the logarithmic-flux identity for a classical path")
    print("z(T) = T (1.2 + 0.4 sin(log T)), one outward crossing per plane")
    print(" periods + remainder    avg physical flux   avg velocity mark     residual")
    for count, remainder in ((1, 0.0), (1, 1.1), (4, 1.1), (16, 1.1)):
        upper = 2*math.pi*count + remainder
        n = count * 512
        flux = integrate(actual_crossing_mark, 0, upper, n) / upper
        mark = integrate(lambda a: flight_test(1/velocity(a)), 0, upper, n) / upper
        error = abs(flux - mark)
        print(f"{count:7d} + {remainder:<6.1f}      {flux:.9f}         {mark:.9f}       {error:.3e}")
        if remainder == 0.0:
            assert error < 1e-9
        elif count == 1:
            boundary = upper * error
            assert boundary > 1e-3
        else:
            # Periodicity leaves the same unnormalized boundary discrepancy.
            assert abs(upper * error - boundary) < 1e-7


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that the verification assertions are enabled.")
    print(f"Python {sys.version.split()[0]}, standard library")
    clock_test()
    log_flux_test()
    print("PASS")
