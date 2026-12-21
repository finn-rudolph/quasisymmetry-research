"""Scan of the shear proof of proofs/B4.5_shear.md over the shape parameter e (unit strength, m = 1).

For each e on a grid, with v = v(e) the closure root and theta_1 = (K1, P1, a1) from (B):
  formula  = A' I1 + A (aP - 2K) I2                         (C)
  e1       = D e(theta_0) theta_1, by central differences of e = (x+ - x-)/(x+ + x-)
  dTh/de   = d/de of Theta~(e, v(e)) = sqrt(v(1-e^2)) int dt/(u sqrt(u+v)), central differences
Checks, which are the steps D2, D3, D5 and the conclusion of Step D:
  (1) dTh/de > 0;  (2) e1 != 0;  (3) formula = dTh/de * e1;  (4) formula != 0;
  (5) v'(e) > v/e  (D3.1), from the same differences.
Numerical, 25 digits, central differences with step 1e-7: agreement to about 1e-10 is expected.
"""
import sys
from mpmath import mp, mpf, quad, sqrt, cos, pi, findroot, polyroots

mp.dps = 25
H = mpf(10) ** -7


def closure_v(e, guess=None):
    def g(v):
        w = lambda t: (1 + e * cos(t) + v) ** mpf(-0.5)
        return v + 2 * e * quad(lambda t: cos(t) * w(t), [0, pi]) / quad(w, [0, pi])
    return findroot(g, guess if guess is not None else e * e / 2 + mpf(10) ** -3)


def shape(e, v, m=mpf(1)):
    L = 1 / sqrt(e * e + v + v * v / 4)
    return L * (1 - v / 2), 2 * L / m, m * L * L * v * (1 - e * e)


def roots(K, P, a):
    r = sorted(polyroots([-P * P / 4, K * P, 1 - K * K, -a], maxsteps=300, extraprec=300),
               key=lambda z: z.real)
    assert all(abs(z.imag) < mpf(10) ** -15 for z in r)
    return [z.real for z in r]


def integral(K, P, a, num):
    x0, xm, xp = roots(K, P, a)
    mid, half = (xm + xp) / 2, (xp - xm) / 2
    f = lambda t: num(mid + half * cos(t)) / ((P / 2) * sqrt(mid + half * cos(t) - x0))
    return quad(f, [0, pi / 2, pi])


def ecc(K, P, a):
    _, xm, xp = roots(K, P, a)
    return (xp - xm) / (xp + xm)


def theta_tilde(e, v):
    return sqrt(v * (1 - e * e)) * quad(lambda t: 1 / ((1 + e * cos(t)) * sqrt(1 + e * cos(t) + v)),
                                        [0, pi / 2, pi])


def main():
    ok = True
    worst = mpf(0)
    smallest = None
    grid = [mpf(k) / 50 for k in range(1, 50, 2)]          # e = 0.02, 0.06, ..., 0.98
    print(" e      v(e)      Theta'(0)     dTheta~/de    e1          rel.diff  v'-v/e")
    for e in grid:
        v = closure_v(e)
        K, P, a = shape(e, v)
        da = (4 * K * K - 4 - 8 * a * K * P + 3 * a * a * P * P) / (a * P - 2 * K)
        dP = 3 * P * P / 2
        dK = 2 * K * P - 3 * a * P * P / 4 + da * P / 4
        A = sqrt(a)
        I1 = integral(K, P, a, lambda x: 1 / (x - a))
        I2 = integral(K, P, a, lambda x: 1 / (x - a) ** 2)
        formula = da / (2 * A) * I1 + A * (a * P - 2 * K) * I2
        e1 = (ecc(K + H * dK, P + H * dP, a + H * da) - ecc(K - H * dK, P - H * dP, a - H * da)) / (2 * H)
        vp, vm = closure_v(e + H, v), closure_v(e - H, v)
        dth = (theta_tilde(e + H, vp) - theta_tilde(e - H, vm)) / (2 * H)
        vdot = (vp - vm) / (2 * H)
        rel = abs(formula - dth * e1) / abs(formula)
        worst = max(worst, rel)
        smallest = abs(formula) if smallest is None else min(smallest, abs(formula))
        good = dth > 0 and e1 != 0 and rel < mpf(10) ** -6 and vdot > v / e and 0 < v < 2 * e
        ok = ok and good
        print(f"{float(e):.2f}  {float(v):.6f}  {float(formula):+.6f}  {float(dth):+.6f}  {float(e1):+.6f}  "
              f"{float(rel):.1e}   {float(vdot - v / e):+.4f}" + ("" if good else "   <-- FAIL"))
    print(f"largest relative difference between (C) and dTheta~/de * e1: {float(worst):.1e}")
    print(f"smallest |Theta'(0)| on the grid: {float(smallest):.4f}")
    if not ok:
        print("FAILED")
        sys.exit(1)
    print("OK: on the grid dTheta~/de > 0, e1 != 0, v' > v/e, and (C) = dTheta~/de * e1")


main()
