"""Numerical cross-check of the transmitted Bloch current (standard library)."""

import cmath
import math


EPSILON = 0.04


def mode(k, cutoff):
    """Lowest Fourier-Galerkin eigenpair by Sturm count and inverse iteration."""
    ps = [n+k for n in range(-cutoff, cutoff+1)]
    ds = [p*p/2 for p in ps]
    b = EPSILON/2
    low, high = -EPSILON, .2
    for _ in range(52):
        trial = (low+high)/2
        pivot = ds[0]-trial
        negative = int(pivot < 0)
        for d in ds[1:]:
            if abs(pivot) < 1e-18:
                pivot = -1e-18
            pivot = d-trial-b*b/pivot
            negative += int(pivot < 0)
        if negative:
            high = trial
        else:
            low = trial
    e = (low+high)/2
    pivots = [ds[0]-e+1.e-6]
    for d in ds[1:]:
        pivots.append(d-e+1.e-6-b*b/pivots[-1])
    v = [0.] * len(ds)
    v[cutoff] = 1.
    for _ in range(4):
        for i in range(1, len(ds)):
            v[i] -= b*v[i-1]/pivots[i-1]
        v[-1] /= pivots[-1]
        for i in reversed(range(len(ds)-1)):
            v[i] = (v[i]-b*v[i+1])/pivots[i]
        norm = math.sqrt(sum(x*x for x in v))
        v = [x/norm for x in v]
    group = sum(p*x*x for p, x in zip(ps, v))
    factor = 1/math.sqrt(2*math.pi)
    return e, group, factor*sum(v), factor*sum(p*x for p, x in zip(ps, v))


def root(v, band, cutoff):
    low, high = ((.12, .32), (.42, .499))[band]
    for _ in range(50):
        mid = (low+high)/2
        too_slow = mode(mid, cutoff)[1] < v
        if too_slow == (band == 0):
            low = mid
        else:
            high = mid
    return (low+high)/2


def curvature(k, cutoff):
    delta = 2.e-5
    return (mode(k+delta, cutoff)[1]-mode(k-delta, cutoff)[1])/(2*delta)


def bump(x):
    return 0 if abs(x) >= 1 else math.exp(1-1/(1-x*x))


def experiment():
    v, cutoff = .2, 6
    ks = [root(v, i, cutoff) for i in range(2)]
    modes = [mode(k, cutoff) for k in ks]
    for i, k in enumerate(ks):
        assert abs(k-root(v, i, cutoff+3)) < 1.e-12
        e, vg, u, d = modes[i]
        assert abs(2*math.pi*u*d-vg) < 1.e-11
        print(f"branch {i+1}: k={k:.10f}, E={e:.10f}, v={vg:.10f}, "
              f"local phase slope={d/u:.8f}")
    a, b = modes
    det = -(a[2]*b[3]-b[2]*a[3])**2/4
    assert det < -.001
    print(f"Point-current determinant at cell phase 0: {det:.9f}.")
    # One fixed smoothly supported transmitted state for all detector positions.
    widths = [.065, .014]
    heights = [math.sqrt(abs(curvature(k,cutoff))) for k in ks]
    spectral = []
    norm2 = 0
    for k0, width, height in zip(ks, widths, heights):
        samples = 720
        dk = 2*width/samples
        for s in range(samples):
            k = k0-width+(s+.5)*dk
            e, vg, u, d = mode(k,cutoff)
            f = height*bump((k-k0)/width)
            spectral.append((k, e, f*u*dk, f*d*dk))
            norm2 += f*f*dk
    # This normalization is for the purely periodic experiment. In the interface
    # experiment the incoming normalization changes every answer by one common factor.
    y_a, y_b = 4.85, 5.15
    negative = []
    for n in (256, 1024, 4096):
        distance = 2*math.pi*n
        times = max(200, int(distance * .1*(y_b-y_a)*20/(2*math.pi)))
        dy = (y_b-y_a)/times
        psi = [0j] * times
        derivative = [0j] * times
        for k, e, fu, fd in spectral:
            phase = cmath.exp(1j*distance*(k-(y_a+dy/2)*e))
            step = cmath.exp(-1j*distance*dy*e)
            for idx in range(times):
                psi[idx] += fu*phase
                derivative[idx] += 1j*fd*phase
                phase *= step
        density = [distance*(p.conjugate()*dp).imag/norm2 for p, dp in zip(psi, derivative)]
        mass = -sum(min(0., z) for z in density)*dy
        assert mass > 0
        negative.append(mass)
        print(f"plane L/(2pi)={n:4d}: signed mass={sum(density)*dy:.8f}, "
              f"negative mass={mass:.8f}")
    # Independent limit by the analytic phase average, integrated across this window.
    expected = 0
    for j in range(41):
        y = y_a+(j+.5)*(y_b-y_a)/41
        pairs = []
        for i in range(2):
            k = root(1/y, i, cutoff)
            e, vg, u, d = mode(k,cutoff)
            f = heights[i]*bump((k-ks[i])/widths[i])
            c = f*math.sqrt(2*math.pi/(y*abs(curvature(k,cutoff))))
            pairs.append((c*u, c*d))
        (u1,d1), (u2,d2) = pairs
        diag, osc = u1*d1+u2*d2, abs(u1*d2+u2*d1)
        assert 0 < diag < osc
        expected += (math.sqrt(osc*osc-diag*diag) - diag*math.acos(diag/osc))/math.pi
    expected *= (y_b-y_a)/(41*norm2)
    assert abs(negative[-1]/expected-1) < .04
    print(f"Analytic phase average for this packet/window: negative mass={expected:.8f}.")
    print("PASS")


if __name__ == "__main__":
    experiment()
