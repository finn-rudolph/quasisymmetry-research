"""End-to-end exact test of Lemma 3, Lemma 4 and Lemma 5 on a genuinely flat example (independent of lp.riemann).

Euclidean R^3 in cylindrical coordinates (R, phi, Z), chi = phi + h(R,Z) with h an axisymmetric harmonic polynomial,
B = grad chi, u = d_phi (a Killing field; u.B = 1, div u = 0, [u,B] = 0).  Then
    F = 1/R^2 + E,  E = |grad h|^2,  d psi = R (h_R dZ - h_Z dR),  m = |grad psi|^2 = R^2 E,
and (x, y, z) = (chi, h, psi) is a zero-shift chart (grad h is orthogonal to grad psi), with f = F/B(y) = F/E:
    dx^2/F + (m/F)(dx - f dy)^2 + dz^2/m = dR^2 + dZ^2 + R^2 dphi^2          (checked below, exactly).
Everything is a rational function of (R,Z); derivatives are taken exactly with truncated power series over Q at a
rational point.  Since u is Killing, m does not depend on x: v = w = r_y.  The five equations of Lemma 4 and the two
relations Z_a = Z_b = 0 of Lemma 5 must hold.  (No closed axis here: this is a local test of the formulas.)
"""
from fractions import Fraction as Fr
import pickle, sys
from lp import *
import torusB as TB

ORD = 8
class TS:
    """truncated power series in (dR, dZ) over Q, total degree <= ORD"""
    __slots__ = ("c",)
    def __init__(self, c=None): self.c = c or {}
    @staticmethod
    def const(a): return TS({(0, 0): Fr(a)}) if a != 0 else TS()
    def __add__(self, o):
        if not isinstance(o, TS): o = TS.const(o)
        r = dict(self.c)
        for k, a in o.c.items():
            t = r.get(k, 0) + a
            if t == 0: r.pop(k, None)
            else: r[k] = t
        return TS(r)
    __radd__ = __add__
    def __neg__(self): return TS({k: -a for k, a in self.c.items()})
    def __sub__(self, o): return self + (-(o if isinstance(o, TS) else TS.const(o)))
    def __rsub__(self, o): return (-self) + o
    def __mul__(self, o):
        if not isinstance(o, TS): return TS({k: a * Fr(o) for k, a in self.c.items()}) if o != 0 else TS()
        r = {}
        for (i, j), a in self.c.items():
            for (k, l), b in o.c.items():
                if i + j + k + l <= ORD:
                    t = r.get((i + k, j + l), 0) + a * b
                    if t == 0: r.pop((i + k, j + l), None)
                    else: r[(i + k, j + l)] = t
        return TS(r)
    __rmul__ = __mul__
    def inv(self):
        a0 = self.c[(0, 0)]
        e = (self - TS.const(a0)) * (Fr(-1) / a0)          # 1/a = (1/a0) * sum e^k
        r, pw = TS.const(1), TS.const(1)
        for _ in range(ORD):
            pw = pw * e
            r = r + pw
        return r * (Fr(1) / a0)
    def __truediv__(self, o):
        if not isinstance(o, TS): return self * (Fr(1) / Fr(o))
        return self * o.inv()
    def d(self, which):
        r = {}
        for (i, j), a in self.c.items():
            if which == 0 and i > 0: r[(i - 1, j)] = a * i
            if which == 1 and j > 0: r[(i, j - 1)] = a * j
        return TS(r)
    def val(self): return self.c.get((0, 0), Fr(0))

def run(R0, Z0, a1, a2, a3):
    R = TS({(0, 0): Fr(R0), (1, 0): Fr(1)}); Z = TS({(0, 0): Fr(Z0), (0, 1): Fr(1)})
    h = a1 * Z + a2 * (Z * Z - R * R / 2) + a3 * (Z * Z * Z - Fr(3, 2) * Z * R * R)
    assert (h.d(0).d(0) + h.d(0) / R + h.d(1).d(1)).c == {}            # h harmonic
    hR, hZ = h.d(0), h.d(1)
    E = hR * hR + hZ * hZ
    F = TS.const(1) / (R * R) + E
    psiR, psiZ = -(R * hZ), R * hR                                      # d psi = mu(B, u, .)
    assert (psiR.d(1) - psiZ.d(0)).c == {}                              # closed
    m = psiR * psiR + psiZ * psiZ
    f = F / E
    # Lemma 3: the metric dx^2/F + (m/F)(dx - f dy)^2 + dz^2/m in the coframe (dphi, dR, dZ)
    dx = [TS.const(1), hR, hZ]; dy = [TS(), hR, hZ]; dz = [TS(), psiR, psiZ]
    th = [dx[i] - f * dy[i] for i in range(3)]
    eucl = [[R * R, TS(), TS()], [TS(), TS.const(1), TS()], [TS(), TS(), TS.const(1)]]
    def low(t): return {k: a for k, a in t.c.items() if k[0] + k[1] <= ORD - 3}
    for i in range(3):
        for j in range(3):
            gij = dx[i] * dx[j] / F + (m / F) * th[i] * th[j] + dz[i] * dz[j] / m
            assert low(gij - eucl[i][j]) == {}, (i, j)
    # coordinate vector fields d_y, d_z of the chart (y, z) = (h, psi) of the (R, Z) half plane
    J = hR * psiZ - hZ * psiR
    Dy = lambda g: (psiZ * g.d(0) - psiR * g.d(1)) / J
    Dz = lambda g: (hR * g.d(1) - hZ * g.d(0)) / J
    assert low(Dy(h) - 1) == {} and low(Dz(h)) == {} and low(Dy(psiZ * 0 + psiR * 0)) == {}
    py, pz = Dy(F) / (2 * F), Dz(F) / (2 * F)
    sy, sz = Dy(f) / f, Dz(f) / f
    ry, rz = Dy(m) / (2 * m), Dz(m) / (2 * m)
    assert low(Dy(pz) - Dz(py)) == {}                                   # d_y, d_z commute
    jets = {"m": m, "q": f * f / F, "v": ry, "w": ry, "k": rz,
            "py": py, "pz": pz, "pyy": Dy(py), "pyz": Dz(py), "pzz": Dz(pz),
            "pyyy": Dy(Dy(py)), "pyyz": Dy(Dz(py)), "pyzz": Dy(Dz(pz)),
            "sy": sy, "sz": sz, "syy": Dy(sy), "syz": Dz(sy), "szz": Dz(sz),
            "syyz": Dy(Dz(sy)), "syzz": Dy(Dz(sz))}
    val = {n: t.val() for n, t in jets.items()}
    Dk, vy, Dv = Dy(rz).val(), Dy(ry).val(), Dy(ry).val()               # D = d_y on x-independent functions
    def ev(pol, extra=None):
        vv = dict(val); vv.update(extra or {})
        tot = Fr(0)
        for mono, c in pol.d.items():
            t = c
            for (n, _), e in mono: t *= vv[n] ** e
            tot += t
        return tot
    X1, X2 = TB.V("X1"), TB.V("X2")
    res = {"E11": ev(TB.E11), "E23": ev(TB.E23), "E13": ev(TB.E13(X1), {"X1": Dk}),
           "E12": ev(TB.E12(X2), {"X2": vy}), "E32": Dv - ev(TB.Psi)}
    Za, Zb, Delta, Wn, Kn = pickle.load(open("relB.pkl", "rb"))
    res["Z_a"] = ev(Za); res["Z_b"] = ev(Zb)
    res["w - W_n/Delta"] = val["w"] - ev(Wn) / ev(Delta)
    res["k - K_n/Delta"] = val["k"] - ev(Kn) / ev(Delta)
    nondeg = val["py"] * val["pz"] * val["sz"]
    return res, nondeg, val

if __name__ == "__main__":
    ok = True
    for (R0, Z0, a1, a2, a3) in [(Fr(3, 2), Fr(1, 3), Fr(1, 2), Fr(1, 5), Fr(1, 7)),
                                 (Fr(5, 4), Fr(-2, 3), Fr(-1, 3), Fr(2, 5), Fr(0)),
                                 (Fr(2), Fr(1, 2), Fr(1), Fr(-1, 4), Fr(1, 9))]:
        res, nondeg, val = run(R0, Z0, a1, a2, a3)
        good = all(t == 0 for t in res.values()) and nondeg != 0
        ok &= good
        print("flat Killing example at (R,Z)=(%s,%s): p_y p_z s_z = %.4g, m = %.4g; residuals of E11,E23,E13,E12,E32, Z_a, Z_b, w, k all exactly 0: %s"
              % (R0, Z0, float(nondeg), float(val["m"]), good))
        if not good: print("   ", {k: float(t) for k, t in res.items()})
    assert ok
    print("end-to-end flat test passed")
