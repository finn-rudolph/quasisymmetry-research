"""Exact check of identity (E) of proof.md (Lemma 3.1) at rational sample points.

(E):  a d(beta) - da ^ beta = 0,  X = grad(Ft_0) x grad(Ft_1),  a = B.X,  beta = i_X i_B Omega = (B x X)^flat,
with Ft_0 = |B|^2, Ft_{k+1} = (B/|B|^2).grad(Ft_k).  As a vector identity: a curl(b) - grad(a) x b = 0, b = B x X.
T = det(grad Ft_0, grad Ft_1, grad Ft_2) is the rank condition.

Method: jets (truncated Taylor polynomials) over Q at points where sin and cos of the coordinates are rational.
E and T need three derivatives of B; jets are kept to order ORDER (default 5) and the values are compared with the
run at ORDER-1.  Exact at the sample points only; this is not a symbolic identity.

1. ABC Beltrami field with C = 0 (curl B = B, y-translation symmetry, B.e_y a flux function): T = 0 and E = 0.
2. A y-invariant divergence-free field that is not an equilibrium: T = 0 but E != 0.
   So (E) is not a consequence of the rank condition.
3. ABC (2,3,5): T != 0 (no symmetry), the brief's rank test on this code path.
"""
import itertools
import sys
from fractions import Fraction as Q

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 5


class Jet:
    __slots__ = ("c", "d")

    def __init__(self, c, d):
        self.c = {k: v for k, v in c.items() if v != 0 and sum(k) <= d}
        self.d = d

    @staticmethod
    def const(v, d):
        return Jet({(0, 0, 0): Q(v)}, d)

    def _co(self, o):
        return o if isinstance(o, Jet) else Jet.const(o, self.d)

    def __add__(self, o):
        o = self._co(o)
        c = dict(self.c)
        for k, v in o.c.items():
            c[k] = c.get(k, 0) + v
        return Jet(c, min(self.d, o.d))

    __radd__ = __add__

    def __neg__(self):
        return Jet({k: -v for k, v in self.c.items()}, self.d)

    def __sub__(self, o):
        return self + (-self._co(o))

    def __rsub__(self, o):
        return self._co(o) - self

    def __mul__(self, o):
        o = self._co(o)
        d = min(self.d, o.d)
        c = {}
        for k1, v1 in self.c.items():
            s1 = sum(k1)
            for k2, v2 in o.c.items():
                if s1 + sum(k2) <= d:
                    k = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2])
                    c[k] = c.get(k, 0) + v1 * v2
        return Jet(c, d)

    __rmul__ = __mul__

    def inv(self):
        f0 = self.c[(0, 0, 0)]
        g = (self - f0) * Q(-1, 1) * (Q(1) / f0)
        term = Jet.const(1, self.d)
        tot = Jet.const(1, self.d)
        for _ in range(self.d):
            term = term * g
            tot = tot + term
        return tot * (Q(1) / f0)

    def __truediv__(self, o):
        return self * self._co(o).inv()

    def diff(self, i):
        c = {}
        for k, v in self.c.items():
            if k[i]:
                kk = list(k)
                kk[i] -= 1
                c[tuple(kk)] = v * k[i]
        return Jet(c, self.d - 1)

    def val(self):
        return self.c.get((0, 0, 0), Q(0))


def var(i, d):
    k = [0, 0, 0]
    k[i] = 1
    return Jet({tuple(k): Q(1)}, d)


def sincos(i, s0, c0, d):
    """Jets of sin and cos of coordinate i about a point with sin = s0, cos = c0."""
    h = var(i, d)
    sh, ch, p, f = Jet.const(0, d), Jet.const(1, d), Jet.const(1, d), 1
    for n in range(1, d + 1):
        p = p * h
        f *= n
        t = p * Q(1, f)
        if n % 2:
            sh = sh + t * (-1) ** (n // 2)
        else:
            ch = ch + t * (-1) ** (n // 2)
    return s0 * ch + c0 * sh, c0 * ch - s0 * sh


def grad(f):
    return [f.diff(i) for i in range(3)]


def cross(u, v):
    return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


def curl(u):
    return [u[2].diff(1) - u[1].diff(2), u[0].diff(2) - u[2].diff(0), u[1].diff(0) - u[0].diff(1)]


def analyse(Bf, pt, d):
    sc = [sincos(i, Q(*pt[i][0]), Q(*pt[i][1]), d) for i in range(3)]
    B = Bf(sc)
    F = dot(B, B)
    Ft = [F]
    for _ in range(2):
        Ft.append(dot(B, grad(Ft[-1])) / F)
    g = [grad(f) for f in Ft]
    T = dot(g[0], cross(g[1], g[2])).val()
    X = cross(g[0], g[1])
    a = dot(B, X)
    b = cross(B, X)
    cb, ga = curl(b), grad(a)
    gab = cross(ga, b)
    E = [(a * cb[i] - gab[i]).val() for i in range(3)]
    divB = sum(B[i].diff(i) for i in range(3)).val()
    cB = curl(B)
    ff = [(cB[i] - B[i]).val() for i in range(3)]
    return dict(T=T, E=E, X=[c.val() for c in X], divB=divB, ff=ff)


A_, B_, C_ = 2, 3, 5
fields = {
    "1. ABC (2,3,0), curl B = B, y-symmetric": lambda sc: [
        A_ * sc[2][0], B_ * sc[0][0] + A_ * sc[2][1], B_ * sc[0][1]],
    "2. y-invariant, divergence-free, not an equilibrium": lambda sc: [
        A_ * sc[2][0], B_ * sc[0][0] + A_ * sc[2][1] + sc[0][1] * sc[2][0], B_ * sc[0][1]],
    "3. ABC (2,3,5), curl B = B, no symmetry": lambda sc: [
        A_ * sc[2][0] + C_ * sc[1][1], B_ * sc[0][0] + A_ * sc[2][1], C_ * sc[1][0] + B_ * sc[0][1]],
}
# (sin, cos) rational pairs
circ = [((3, 5), (4, 5)), ((5, 13), (12, 13)), ((8, 17), (15, 17)), ((-7, 25), (24, 25)), ((20, 29), (-21, 29)),
        ((12, 37), (35, 37))]
pts = [p for p in itertools.permutations(circ, 3)][:: 17][:6]

ok = True
for name, Bf in fields.items():
    print(name)
    nT = nE = 0
    for pt in pts:
        r = analyse(Bf, pt, ORDER)
        r2 = analyse(Bf, pt, ORDER - 1)
        stable = (r["T"], r["E"]) == (r2["T"], r2["E"])
        ok &= stable
        nT += r["T"] == 0
        nE += all(e == 0 for e in r["E"])
        print(f"  pt sin/cos={pt}: div B={r['divB']}, curlB-B zero={all(v == 0 for v in r['ff'])}, "
              f"X_x,X_z zero={r['X'][0] == 0 and r['X'][2] == 0}, T={float(r['T']):.6g}, "
              f"|E|max={max(abs(float(e)) for e in r['E']):.6g}, order-stable={stable}")
    print(f"  T = 0 exactly at {nT}/{len(pts)} points; E = 0 exactly at {nE}/{len(pts)} points")
    if name.startswith("1"):
        ok &= nT == len(pts) and nE == len(pts)
    if name.startswith("2"):
        ok &= nT == len(pts) and nE == 0
    if name.startswith("3"):
        ok &= nT == 0
print("RESULT:", "as expected" if ok else "UNEXPECTED")
raise SystemExit(0 if ok else 3)
