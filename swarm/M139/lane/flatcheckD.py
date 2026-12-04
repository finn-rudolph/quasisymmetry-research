"""[flatcheckD.py: flatcheckC.py adapted to the cubic strain curve of Theorem D (angleD.py, angleD_sym_2.pkl):
c0 := c_K - t e^{-p}/m_K - c2/m_K^2 - c3/m_K^3 with arbitrary functions t, c2, c3.]
End-to-end exact test of the relations on a flat Killing example.

Euclidean R^3, chi = phi + h(R,Z), h = a1 Z + a2 (Z^2 - R^2/2), u = d_phi (Killing).  Shell chart (x,y,z) = (chi,y,psi)
with y = -log(R)/a2, so B(y) = 1 (the gauge of Section 4.2), c_K = N(y) = grad psi . grad y / |grad psi|^2.
For a Killing u every decomposition c_K = c0 + t e^{-p}/m_K with an arbitrary function t(y,z) satisfies the hypothesis
"c - t e^{-p}/m independent of x"; so with c0 := c_K - t e^{-p}/m_K the relations must hold at (v,m) = (r_y, m_K):
   L1 = L2 = 0 (the two first-order relations),  w = W/Delta, k = K/Delta,  Z_a = Z_b = 0.
Exact arithmetic: power series over Q at a rational point where F is a rational square (E = F^{-1/2} rational);
functions of the form A + E*B are differentiated with dE = -dp E.
"""
from fractions import Fraction as Fr
import pickle, sys
from lp import *
from flatcheck import TS
import flatcheck
import angleD as AC

def run(tfun, c2fun, c3fun):
    R0, Z0, a1, a2 = Fr(4, 3), Fr(1, 3), Fr(11, 10), Fr(-9, 20)
    R = TS({(0, 0): R0, (1, 0): Fr(1)}); Z = TS({(0, 0): Z0, (0, 1): Fr(1)})
    h = a1 * Z + a2 * (Z * Z - R * R / 2)
    hR, hZ = h.d(0), h.d(1)
    Fh = TS.const(1) / (R * R) + hR * hR + hZ * hZ
    assert Fh.val() == Fr(25, 16); E0 = Fr(4, 5)
    psiR, psiZ = -(R * hZ), R * hR
    m = psiR * psiR + psiZ * psiZ
    yR, yZ = TS.const(-1) / (a2 * R), TS()
    assert (hR * yR + hZ * yZ - 1).c == {}                               # B(y) = 1
    cK = (psiR * yR + psiZ * yZ) / m
    # the metric dx^2/F + (m/F)(dx - F dy + F c dz)^2 + dz^2/m is Euclidean
    ORD = flatcheck.ORD
    low = lambda t: {k: a for k, a in t.c.items() if k[0] + k[1] <= ORD - 4}
    dx = [TS.const(1), hR, hZ]; dy = [TS(), yR, yZ]; dz = [TS(), psiR, psiZ]
    th = [dx[i] - Fh * dy[i] + Fh * cK * dz[i] for i in range(3)]
    eucl = [[R * R, TS(), TS()], [TS(), TS.const(1), TS()], [TS(), TS(), TS.const(1)]]
    for i in range(3):
        for j in range(3):
            assert low(dx[i] * dx[j] / Fh + (m / Fh) * th[i] * th[j] + dz[i] * dz[j] / m - eucl[i][j]) == {}, (i, j)
    J = yR * psiZ - yZ * psiR
    Dy = lambda g: (psiZ * g.d(0) - psiR * g.d(1)) / J
    Dz = lambda g: (yR * g.d(1) - yZ * g.d(0)) / J
    py, pz = Dy(Fh) / (2 * Fh), Dz(Fh) / (2 * Fh)
    def jet(g, i, j):
        for _ in range(i): g = Dy(g)
        for _ in range(j): g = Dz(g)
        return g
    # pairs (A, Bc) representing A + E*Bc
    def dpair(pair, which):
        A, Bc = pair
        d = Dy if which == 0 else Dz
        return (d(A), d(Bc) - (py if which == 0 else pz) * Bc)
    t = tfun(R, Z); c2 = c2fun(R, Z); c3 = c3fun(R, Z)
    c0 = (cK - c2 / (m * m) - c3 / (m * m * m), -(t / m))
    Za, ea, Zb, eb, Delta, Wn, Kn = PK
    allv = set()
    for pol in (Za, Zb, Delta, Wn, Kn, AC.L1, AC.L2): allv |= pol.vars()
    ry, rz = Dy(m) / (2 * m), Dz(m) / (2 * m)
    val = {("m", ()): m.val(), ("v", ()): ry.val(), ("w", ()): ry.val(), ("k", ()): (rz + cK * ry).val(), ("E", ()): E0}
    for vr in allv:
        name, idx = vr
        if name == "p":
            i, j = idx
            val[vr] = (jet(py, i - 1, j) if i >= 1 else jet(pz, 0, j - 1)).val()
        elif name == "t":
            val[vr] = jet(t, *idx).val()
        elif name == "c2":
            val[vr] = jet(c2, *idx).val()
        elif name == "c3":
            val[vr] = jet(c3, *idx).val()
        elif name == "c0":
            pr = c0
            for _ in range(idx[0]): pr = dpair(pr, 0)
            for _ in range(idx[1]): pr = dpair(pr, 1)
            val[vr] = pr[0].val() + E0 * pr[1].val()
    def ev(pol):
        tot = Fr(0)
        for mono, cf in pol.d.items():
            term = cf
            for vr, e in mono: term *= val[vr] ** e
            tot += term
        return tot
    res = {"L1": ev(AC.L1), "L2": ev(AC.L2), "Z_a": ev(Za), "Z_b": ev(Zb),
           "w - W/Delta": val[("w", ())] - ev(Wn) / ev(Delta), "k - K/Delta": val[("k", ())] - ev(Kn) / ev(Delta)}
    P = val[("p", (0, 1))] + val[("c0", (0, 0))] * val[("p", (1, 0))]
    S = 2 * P + val[("c0", (1, 0))]
    return res, P, S, val[("t", (0, 0))]

if __name__ == "__main__":
    PK = pickle.load(open("angleD_sym_2.pkl", "rb"))
    ok = True
    zero = lambda R, Z: TS()
    cases = [("t = 2/3, c2 = c3 = 0", lambda R, Z: TS.const(Fr(2, 3)), zero, zero),
             ("t = -5/4, c2 = 1/3, c3 = -2/7", lambda R, Z: TS.const(Fr(-5, 4)), lambda R, Z: TS.const(Fr(1, 3)), lambda R, Z: TS.const(Fr(-2, 7))),
             ("t = 1/2 + R Z - Z^2/3, c2 = R - Z^2/5, c3 = 1/4 + R Z/3", lambda R, Z: Fr(1, 2) + R * Z - Z * Z / 3,
              lambda R, Z: R - Z * Z / 5, lambda R, Z: Fr(1, 4) + R * Z / 3)]
    for nm, tfun, c2fun, c3fun in cases:
        res, P, S, t0 = run(tfun, c2fun, c3fun)
        good = all(x == 0 for x in res.values()) and P * S != 0
        ok &= good
        print("flat Killing example, %s: t P S = %.4g; L1, L2, Z_a, Z_b, w - W/Delta, k - K/Delta all exactly 0: %s" % (nm, float(t0 * P * S), good))
        if not good: print("    ", {k: float(x) for k, x in res.items()})
    assert ok
    print("end-to-end flat test of the cubic strain-curve relations passed")
