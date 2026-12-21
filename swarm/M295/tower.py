"""M295: exact check of the mirror tower (NOTES.md, "Mirror tower").

Setting. Phi harmonic near the plane y = 0, odd in y, Phi_y(x,0,z) = g(x,z) > 0, w = 1/g.
Along the field line through (x,0,z), in potential time tau (X_tau = grad Phi/|grad Phi|^2):
    1/|B| = N(tau) = w + N2 tau^2 + N4 tau^4 + ...
Claims checked here (flat 2D operators in (x,z)):
    N2 = -w^2 Lap(w)/2
    N4 = (w^2 K3 + w^3 Lap(w)^2)/4
    3 K3 = Lap(w^2 Lap w)/2 - Hess w(grad w, grad w) + |grad w|^2 Lap(w)/2
           - w grad w . grad Lap(w)/2 - 2 w |Hess w|^2
So a resonant (R-type) curve C needs Lap(w) = 0 and K3 = 0 on C.

Method: w = random rational polynomial of degree 6 (only its 4-jet at the origin matters); the harmonic Phi is
built as the truncated series sum (-1)^j Lap^j(g) y^(2j+1)/(2j+1)!, all arithmetic exact over Q on truncated
polynomials. D = (grad Phi/F).grad is applied four times to F = |grad Phi|^2 and evaluated at the origin.
Truncation: total degree 7 for Phi (one order above what D^4 F at the origin sees: it needs Phi to degree 5).
"""
import random
import sys
import sympy as sp

x, y, z = sp.symbols("x y z")
ORD = 7


def trunc(e, n):
    p = sp.Poly(sp.expand(e), x, y, z)
    return sum(c * x**i * y**j * z**k for (i, j, k), c in p.terms() if i + j + k <= n)


def inv_series(p, n):
    """1/p as a polynomial truncated to total degree n (p(0) != 0)."""
    p0 = p.subs({x: 0, y: 0, z: 0})
    u = trunc(p / p0 - 1, n)
    s, t = sp.Integer(1), sp.Integer(1)
    for _ in range(n):
        t = trunc(-t * u, n)
        s += t
    return trunc(s / p0, n)


def lap2(f):
    return sp.diff(f, x, 2) + sp.diff(f, z, 2)


def one_trial(seed):
    rnd = random.Random(seed)
    w = sp.Integer(rnd.randint(2, 5))
    for i in range(7):
        for k in range(7 - i):
            if i + k == 0:
                continue
            w += sp.Rational(rnd.randint(-6, 6), rnd.randint(3, 9)) * x**i * z**k
    g = inv_series(w, ORD)
    Phi = 0
    Lg = g
    for j in range(4):
        Phi += (-1) ** j * Lg * y ** (2 * j + 1) / sp.factorial(2 * j + 1)
        Lg = lap2(Lg)
    Phi = trunc(Phi, ORD)
    # harmonic up to truncation
    lapPhi = trunc(sp.diff(Phi, x, 2) + sp.diff(Phi, y, 2) + sp.diff(Phi, z, 2), ORD - 3)
    assert lapPhi == 0, "Phi not harmonic to the needed order"
    gx, gy, gz = (sp.diff(Phi, v) for v in (x, y, z))
    n = ORD - 1
    F = trunc(gx**2 + gy**2 + gz**2, n)
    Finv = inv_series(F, n)

    def D(f, m):
        return trunc((gx * sp.diff(f, x) + gy * sp.diff(f, y) + gz * sp.diff(f, z)) * Finv, m)

    d1 = D(F, n - 1)
    d2 = D(d1, n - 2)
    d3 = D(d2, n - 3)
    d4 = D(d3, n - 4)
    at0 = {x: 0, y: 0, z: 0}
    D2F, D4F = d2.subs(at0), d4.subs(at0)
    assert d1.subs(at0) == 0 and d3.subs(at0) == 0

    # predictions
    wx, wz = sp.diff(w, x), sp.diff(w, z)
    wxx, wxz, wzz = sp.diff(w, x, 2), sp.diff(w, x, z), sp.diff(w, z, 2)
    L = wxx + wzz
    hess_gg = wxx * wx**2 + 2 * wxz * wx * wz + wzz * wz**2
    hess2 = wxx**2 + 2 * wxz**2 + wzz**2
    K3 = (lap2(w**2 * L) / 2 - hess_gg + (wx**2 + wz**2) * L / 2
          - w * (wx * sp.diff(L, x) + wz * sp.diff(L, z)) / 2 - 2 * w * hess2) / 3
    N2 = -w**2 * L / 2
    N4 = (w**2 * K3 + w**3 * L**2) / 4
    w0, N20, N40 = (e.subs(at0) for e in (w, N2, N4))
    # F = N^-2 = w^-2 (1 - 2 N2/w tau^2 + (3 N2^2/w^2 - 2 N4/w) tau^4)
    pred2 = 2 * (-2 * N20 / w0**3)
    pred4 = 24 * (3 * N20**2 / w0**4 - 2 * N40 / w0**3)
    ok2 = sp.nsimplify(D2F - pred2) == 0
    ok4 = sp.nsimplify(D4F - pred4) == 0
    return ok2, ok4, D2F, D4F


def main():
    allok = True
    for seed in range(1, 7):
        ok2, ok4, a, b = one_trial(seed)
        print(f"seed {seed}: D^2F(0) = {a}  matches N2 formula: {ok2};  D^4F(0) matches N4 formula: {ok4}")
        allok = allok and ok2 and ok4
    print("ALL OK" if allok else "MISMATCH")
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()
