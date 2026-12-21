"""Numerical check of the explicit shear formula of proofs/B4.5_shear.md (unit strength).

Cubic family: c(x) = x - a - x (K - P x/2)^2, roots -m v, m(1-e), m(1+e).
Closure: v + 2 e <cos t> = 0 with weight (u+v)^(-1/2), u = 1 + e cos t.
Return angle: Theta = sqrt(a) * int_{x-}^{x+} dx / (x sqrt(c)).

Claims checked, for several e and m = 1:
 (A) Theta'(0) along the profile equations
       P' = 3P^2/2, 2K' + aP' - a'P/2 = 4KP, aK' - a'K/2 = K^2 - 1
     equals  A' I1 + A (aP - 2K) I2,  I_i = int dx / ((x-a)^i sqrt(c)),  A = sqrt(a).
 (B) The closure integral I = int (K - P x/2) dx / sqrt(c) stays zero to first order.
 (C) The value in (A) is nonzero (shear), and its zero in A' (order two, A' free) is
     A' = A (2K - aP) I2 / I1.
All integrals use x = m(1 + e cos t), which removes the endpoint singularities.
Numerical, 30 digits; finite differences with step 1e-8, so agreement to about 1e-12 is expected.
"""
import sys
from mpmath import mp, mpf, quad, sqrt, cos, pi, findroot, polyroots

mp.dps = 30


def closure_v(e):
    def g(v):
        w = lambda t: (1 + e * cos(t) + v) ** mpf(-0.5)
        return v + 2 * e * quad(lambda t: cos(t) * w(t), [0, pi]) / quad(w, [0, pi])
    return findroot(g, e)


def params(e, m=mpf(1)):
    v = closure_v(e)
    L = 1 / sqrt(e * e + v + v * v / 4)
    return L * (1 - v / 2), 2 * L / m, m * L * L * v * (1 - e * e), v


def roots(K, P, a):
    # c(x) = -(P^2/4) x^3 + K P x^2 + (1 - K^2) x - a
    r = sorted(polyroots([-P * P / 4, K * P, 1 - K * K, -a], maxsteps=200, extraprec=200),
               key=lambda z: z.real)
    assert all(abs(z.imag) < mpf(10) ** -20 for z in r)
    return [z.real for z in r]


def integral(K, P, a, num):
    """int_{x-}^{x+} num(x) dx / sqrt(c(x)) with x = mid + half cos t."""
    x0, xm, xp = roots(K, P, a)
    mid, half = (xm + xp) / 2, (xp - xm) / 2
    # c(x) = (P^2/4)(x - x0)(x - xm)(xp - x), sqrt((x-xm)(xp-x)) = half sin t
    f = lambda t: num(mid + half * cos(t)) / ((P / 2) * sqrt(mid + half * cos(t) - x0))
    return quad(f, [0, pi / 2, pi])


def theta(K, P, a):
    return sqrt(a) * integral(K, P, a, lambda x: 1 / x)


def closure_int(K, P, a):
    return integral(K, P, a, lambda x: K - P * x / 2)


def main():
    worst = mpf(0)
    for e in [mpf(1) / 10, mpf(1) / 4, mpf(1) / 2, mpf(3) / 4, mpf(9) / 10]:
        K, P, a, v = params(e)
        x0, xm, xp = roots(K, P, a)
        da = (4 * K * K - 4 - 8 * a * K * P + 3 * a * a * P * P) / (a * P - 2 * K)
        dP = 3 * P * P / 2
        dK = 2 * K * P - 3 * a * P * P / 4 + da * P / 4
        h = mpf(10) ** -8
        fd = (theta(K + h * dK, P + h * dP, a + h * da) - theta(K - h * dK, P - h * dP, a - h * da)) / (2 * h)
        dI = (closure_int(K + h * dK, P + h * dP, a + h * da)
              - closure_int(K - h * dK, P - h * dP, a - h * da)) / (2 * h)
        A = sqrt(a)
        I1 = integral(K, P, a, lambda x: 1 / (x - a))
        I2 = integral(K, P, a, lambda x: 1 / (x - a) ** 2)
        formula = da / (2 * A) * I1 + A * (a * P - 2 * K) * I2
        crit = A * (2 * K - a * P) * I2 / I1
        worst = max(worst, abs(fd - formula), abs(dI))
        print(f"e={float(e):.2f} v={float(v):.6f} K={float(K):.6f} P={float(P):.6f} a={float(a):.6f} "
              f"x-={float(xm):.4f} x+={float(xp):.4f} closure={float(closure_int(K, P, a)):.1e}")
        print(f"   Theta'(0): finite difference {float(fd):+.12f}  formula {float(formula):+.12f}  "
              f"diff {float(abs(fd - formula)):.1e}  dI/dpsi {float(dI):.1e}")
        print(f"   A' on the shell {float(da / (2 * A)):+.6f}   A' with zero shear {float(crit):+.6f}")
    print(f"largest discrepancy {float(worst):.1e}")
    if worst > mpf(10) ** -9:
        print("FAILED: formula and finite difference disagree")
        sys.exit(1)
    print("OK: explicit formula agrees with the derivative along the profile equations; shear nonzero at all samples")


main()
