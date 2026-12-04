"""Continuation referee's own engine for the stationary square-root wall (X78 stationary_wall.md).

Shares only the raw rows with the lane: swarm/X64/lane/polys/C3.txt and swarm/X73/brief/res_L45.json.
Frenet dictionary (checked against X64 polys/README level 2 by hand, see report):
  K0=Kb0=1/T, u0=ub0=T, g0=(x+b T^2)/T, gb0=(x-b T^2)/T, Q0=(S+Y)/2, Qb0=(S-Y)/2,
  S=x-l/2, Y=(Z/T+b T^2)/2, i tau = b T^2 - Y, Q_{j+1}=(D+2 i tau)Q_j, Qb_{j+1}=(D-2 i tau)Qb_j, DT=-l T/2.
Here l = Dk/k, Z = T z, z = 2(c-d) - b t, t = T^2.
Two modes:
  face  : x, l, Z exact; D x = h - x^2 + b T Z (level two), D l_k = l_{k+1}, D Z_k = Z_{k+1} (D-jets of Z, not z).
  taylor: x, l, Z are truncated series in T with log variable v; E T = T, E v = 1, D = -(l/2) E; the slope
          equation is NOT substituted (x is differentiated from its own ansatz) and is imposed separately.
Polarized rows: H_{n,v} = sum_j [s^v](1+s)^j (1-s)^(n-j) L{n+1}_H{j}{n-j}; W30 = W12+W21, W31 = -W12+W21.
"""
import json
from fractions import Fraction
from functools import lru_cache
from math import comb
from pathlib import Path
import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

SRC = Path(__import__('os').environ.get('WT', '.') + '')
PROF = "hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()


def load_raw():
    rows = {}
    txt = (SRC / "swarm/X64/lane/polys/C3.txt").read_text().replace("^", "**")
    poly = sp.Poly(sp.sympify(txt))
    gens = [str(g) for g in poly.gens]
    rows["C3"] = [(Fraction(int(sp.Rational(c).p), int(sp.Rational(c).q)), tuple((gens[i], e) for i, e in enumerate(m) if e))
                  for m, c in poly.terms()]
    for name, tl in json.loads((SRC / "swarm/X73/brief/res_L45.json").read_text()).items():
        out = []
        for n, d, f in tl:
            fac = dict(f)
            if "_W" in name:
                assert fac.pop("I") == 1
            else:
                assert "I" not in fac
            out.append((Fraction(n, d), tuple(sorted(fac.items()))))
        rows[name] = out
    return rows


def polar(n, j, v):
    s = sp.Symbol('s')
    return int(sp.Poly(sp.expand((1 + s)**j * (1 - s)**(n - j)), s).coeff_monomial(s**v))


def polarized(raw):
    out = {"C3": [("C3", 1)], "L4_W11": [("L4_W11", 1)], "W30": [("L5_W12", 1), ("L5_W21", 1)],
           "W31": [("L5_W12", -1), ("L5_W21", 1)]}
    assert polar(3, 1, 1) == -1 and polar(3, 2, 1) == 1 and polar(3, 1, 0) == polar(3, 2, 0) == 1
    for n in (3, 4):
        for v in range(n + 1):
            out[f"H{n}{v}"] = [(f"L{n+1}_H{j}{n-j}", polar(n, j, v)) for j in range(n + 1) if polar(n, j, v)]
    return out


class Series:
    """Laurent series in T: m = exponent of c[0]; keep N+1 coefficients."""
    __slots__ = ("m", "c")

    def __init__(self, m, c):
        self.m, self.c = m, c


class Engine:
    def __init__(self, names, N, zero, one):
        self.N, self.zero, self.one = N, zero, one
        self.names = names

    def S(self, m, coeffs):
        c = list(coeffs)[:self.N + 1]
        c += [self.zero] * (self.N + 1 - len(c))
        return Series(m, c)

    def add(self, a, b, sb=1):
        m = min(a.m, b.m)
        c = [self.zero] * (self.N + 1)
        for k in range(self.N + 1):
            i = k - (a.m - m)
            if 0 <= i <= self.N:
                c[k] += a.c[i]
            j = k - (b.m - m)
            if 0 <= j <= self.N and b.c[j]:
                c[k] += sb * b.c[j]
        return Series(m, c)

    def scal(self, a, s):
        return Series(a.m, [s * x for x in a.c])

    def mul(self, a, b):
        c = [self.zero] * (self.N + 1)
        for i, x in enumerate(a.c):
            if not x:
                continue
            for j in range(self.N + 1 - i):
                y = b.c[j]
                if y:
                    c[i + j] += self.trunc(x * y)
        return Series(a.m + b.m, c)

    def trunc(self, p):
        return p


def make_taylor(L, A, N, order=2, logs=True, linear=False, rate=None):
    """Taylor-ansatz engine. A: None for symbolic amplitude 'A' else a rational number.
    linear=True adds first-order perturbations e*(dx q^r, dl q^r, dz q^r) on top of the baseline, with E q^r = r q^r;
    only e-degree <= 1 is kept."""
    names = ["A", "b", "v", "e", "r", "x1", "l1", "z1", "x20", "x21", "l20", "l21", "z20", "z21",
             "dx", "dl", "dz"] + PROF
    R = fmpq_mpoly_ctx.get(tuple(names))
    G = dict(zip(names, R.gens()))
    zero, one = R.constant(0), R.constant(1)
    eng = Engine(names, N, zero, one)
    ie, iv = names.index("e"), names.index("v")
    if linear:
        def trunc(p):
            if p.degrees()[ie] <= 1:
                return p
            return R.from_dict({ex: c for ex, c in p.to_dict().items() if ex[ie] <= 1})
        eng.trunc = trunc
    amp = G["A"] if A is None else one * A
    Lc = one * L

    def E(s):
        out = []
        for i, c in enumerate(s.c):
            if not c:
                out.append(zero)
                continue
            d = (s.m + i) * c + c.derivative(iv)
            if linear:
                d += G["r"] * G["e"] * c.derivative(ie)
            out.append(d)
        return Series(s.m, out)

    def ser(c0, c1, c2):
        cs = [c0]
        if order >= 1:
            cs.append(c1)
        if order >= 2:
            cs.append(c2)
        return eng.S(0, cs)

    x = ser(one, G["x1"], G["x20"] + (G["x21"] * G["v"] if logs else zero))
    l = ser(Lc, G["l1"], G["l20"] + (G["l21"] * G["v"] if logs else zero))
    Z = ser(amp, G["z1"], G["z20"] + (G["z21"] * G["v"] if logs else zero))
    if linear:
        x.c[0] += G["e"] * G["dx"]
        l.c[0] += G["e"] * G["dl"]
        Z.c[0] += G["e"] * G["dz"]
    T = eng.S(1, [one])
    iT = eng.S(-1, [one])
    T2 = eng.S(2, [one])
    b = G["b"]
    mhalf_l = eng.scal(l, fmpq(-1, 2))

    def D(s):
        return eng.mul(mhalf_l, E(s))

    S_ = eng.add(x, eng.scal(l, fmpq(1, 2)), -1)
    Y = eng.scal(eng.add(eng.mul(Z, iT), eng.scal(T2, b)), fmpq(1, 2))
    spn = eng.add(eng.scal(T2, b), Y, -1)
    val = {"K0": iT, "Kb0": iT, "u0": T, "ub0": T,
           "g0": eng.mul(eng.add(x, eng.scal(T2, b)), iT), "gb0": eng.mul(eng.add(x, eng.scal(T2, b), -1), iT)}
    q = eng.scal(eng.add(S_, Y), fmpq(1, 2))
    qb = eng.scal(eng.add(S_, Y, -1), fmpq(1, 2))
    for j in range(8):
        val[f"Q{j}"], val[f"Qb{j}"] = q, qb
        q = eng.add(D(q), eng.scal(eng.mul(spn, q), 2))
        qb = eng.add(D(qb), eng.scal(eng.mul(spn, qb), -2))
    prof = {p: G[p] for p in PROF}
    prof["hF"] = one
    # slope: D x - (h - x^2 + b T Z) = 0
    slope = eng.add(D(x), eng.add(eng.add(eng.S(0, [one]), eng.mul(x, x), -1), eng.scal(eng.mul(T, Z), b)), -1)
    return dict(R=R, G=G, eng=eng, val=val, prof=prof, slope=slope, D=D, E=E, x=x, l=l, Z=Z)


def make_face(N):
    """Face engine: exact x, l-jets, Z-jets; level-two substitution for D x."""
    names = ["x", "b", "h"] + [f"l{k}" for k in range(9)] + [f"Z{k}" for k in range(9)] + PROF
    R = fmpq_mpoly_ctx.get(tuple(names))
    G = dict(zip(names, R.gens()))
    zero, one = R.constant(0), R.constant(1)
    eng = Engine(names, N, zero, one)
    ix = names.index("x")
    x, b, h = G["x"], G["b"], G["h"]

    def Dc(c):
        """D of a coefficient polynomial (no explicit T), returned as series (m=0)."""
        d0 = zero
        for k in range(8):
            for st in ("l", "Z"):
                i = names.index(f"{st}{k}")
                dc = c.derivative(i)
                if dc:
                    d0 += dc * G[f"{st}{k+1}"]
        cx = c.derivative(ix)
        d0 += cx * (h - x * x)
        return eng.S(0, [d0, cx * b * G["Z0"]])

    l0 = G["l0"]

    def D(s):
        out = eng.S(s.m, [])
        for i, c in enumerate(s.c):
            if not c:
                continue
            dc = Dc(c)
            dc.m = s.m + i
            out = eng.add(out, dc)
            out = eng.add(out, eng.S(s.m + i, [-(s.m + i) * c * l0 / 2]))
        return out

    T = eng.S(1, [one])
    iT = eng.S(-1, [one])
    T2 = eng.S(2, [one])
    Zs = eng.S(0, [G["Z0"]])
    xs = eng.S(0, [x])
    ls = eng.S(0, [l0])
    S_ = eng.add(xs, eng.scal(ls, fmpq(1, 2)), -1)
    Y = eng.scal(eng.add(eng.mul(Zs, iT), eng.scal(T2, b)), fmpq(1, 2))
    spn = eng.add(eng.scal(T2, b), Y, -1)
    val = {"K0": iT, "Kb0": iT, "u0": T, "ub0": T,
           "g0": eng.mul(eng.add(xs, eng.scal(T2, b)), iT), "gb0": eng.mul(eng.add(xs, eng.scal(T2, b), -1), iT)}
    q = eng.scal(eng.add(S_, Y), fmpq(1, 2))
    qb = eng.scal(eng.add(S_, Y, -1), fmpq(1, 2))
    for j in range(8):
        val[f"Q{j}"], val[f"Qb{j}"] = q, qb
        q = eng.add(D(q), eng.scal(eng.mul(spn, q), 2))
        qb = eng.add(D(qb), eng.scal(eng.mul(spn, qb), -2))
    prof = {p: G[p] for p in PROF}
    prof["hF"] = h
    return dict(R=R, G=G, eng=eng, val=val, prof=prof)


def evaluate(ctx, raw, comb_):
    """Polarized row as a Series aligned to the nominal minimum over all its monomials."""
    eng, val, prof = ctx["eng"], ctx["val"], ctx["prof"]
    cache = {}

    def prod(keys):
        if keys in cache:
            return cache[keys]
        if not keys:
            r = eng.S(0, [eng.one])
        else:
            r = eng.mul(prod(keys[:-1]), val[keys[-1]])
        cache[keys] = r
        return r
    total = None
    for rname, w in comb_:
        groups = {}
        for c, mon in raw[rname]:
            pref = eng.one * fmpq(c.numerator, c.denominator) * w
            keys = []
            for v, e in mon:
                if v in prof:
                    pref = pref * prof[v]**e
                else:
                    keys += [v] * e
            k = tuple(sorted(keys))
            groups[k] = groups.get(k, eng.zero) + pref
        for k, pref in groups.items():
            if not pref:
                continue
            s = eng.scal(prod(k), pref)
            total = s if total is None else eng.add(total, s)
    return total
