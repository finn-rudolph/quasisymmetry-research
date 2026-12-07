"""Generator side (M152): series of the field residuals and rows at a curve place of pole type (ii), canonical chart.

Engine: the brief's truncated-Laurent engine (swarm/M152/brief/curve_pole_ii.py, relative precision N+1 for every
series) with ALL constants symbolic and the chart-form rows (rows_chart.txt via laurent.py).  The checker (check.py)
recomputes everything from the jet-form rows (rows_jet.txt) with its own parser and absolute-precision series.

Place (X73 type (ii), X75 alternative 2): uniformizer p, t = -p^2/4, D = V(p) d/dp, V = 1 + v1 p + ...,
x = a + dl t/2 = x0 + x1 p + ..., w = c - d = w0 + w1 p + ..., c + d = V/p + x (from Dt/t), u = Dc/c - sigma,
v = Dd/d + sigma, e = Du + u^2 - A.  Residuals: Da, Dv, De (the field equations not used to define the chart) and the
eight rows.

Usage (library): eqs = equations(N, rows=[...]) -> {name[e]: fmpq_mpoly}, ctx, names
"""
import sys
import time
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
ROWS = ROOT / "swarm" / "M146" / "attach" / "rows"
sys.path.insert(0, str(ROWS))
import laurent  # noqa: E402  (parser only)

CONST = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
# weights (R2) of the constants; unknowns: x_j, w_j weight 1+j, v_j weight j (p has weight -1)
CONST_WEIGHT = {"dl": 3, "hF": 2, "hFF": 2, "hFFF": 2, "hFFFF": 2, "omF": 0, "lFF": 0, "mFFF": 0, "omG": -1,
                "lFG": -1, "mFFG": -1, "lGG": -2, "mFGG": -2, "mGGG": -3}


def ring(N, extra=()):
    unk = [f"v{i}" for i in range(1, N + 1)] + [f"w{i}" for i in range(N + 1)] + [f"x{i}" for i in range(N + 1)]
    names = unk + CONST + list(extra)
    return fmpq_mpoly_ctx.get(tuple(names), "degrevlex"), names


def weights(names):
    w = {}
    for n in names:
        if n in CONST_WEIGHT:
            w[n] = CONST_WEIGHT[n]
        elif n[0] in "xw" and n[1:].isdigit():
            w[n] = 1 + int(n[1:])
        elif n[0] == "v" and n[1:].isdigit():
            w[n] = int(n[1:])
        elif n[0] == "W" and n[1:].isdigit():
            w[n] = int(n[1:]) - 2
    return w


def equations(N, rows=None, verbose=True):
    ctx, names = ring(N)
    G = dict(zip(names, ctx.gens()))

    def R(x):
        return ctx.constant(fmpq(x)) if isinstance(x, (int, fmpq)) else x

    class S:
        __slots__ = ("val", "co")

        def __init__(self, val, co):
            self.val = val
            self.co = (list(co) + [R(0)] * (N + 1))[: N + 1]

        @staticmethod
        def const(x, val=0):
            return S(val, [R(x)])

        def __add__(self, o):
            if not isinstance(o, S):
                o = S.const(o)
            m = min(self.val, o.val)
            co = [R(0)] * (N + 1)
            for s in (self, o):
                for j, c in enumerate(s.co):
                    k = s.val - m + j
                    if k <= N:
                        co[k] += c
            return S(m, co)

        __radd__ = __add__

        def __neg__(self):
            return S(self.val, [-c for c in self.co])

        def __sub__(self, o):
            return self + (-o)

        def __mul__(self, o):
            if not isinstance(o, S):
                return S(self.val, [c * o for c in self.co])
            co = [R(0)] * (N + 1)
            for i, a in enumerate(self.co):
                if a == 0:
                    continue
                for j in range(N + 1 - i):
                    b = o.co[j]
                    if b != 0:
                        co[i + j] += a * b
            return S(self.val + o.val, co)

        __rmul__ = __mul__

        def inv(self):
            a0 = self.co[0]
            assert a0.is_constant() and a0 != 0
            a0i = fmpq(1) / a0.leading_coefficient()
            out = [R(a0i)]
            for k in range(1, N + 1):
                s = R(0)
                for j in range(1, k + 1):
                    s += self.co[j] * out[k - j]
                out.append(-s * a0i)
            return S(-self.val, out)

        def deriv(self):
            return S(self.val - 1, [c * (self.val + j) for j, c in enumerate(self.co)])

    t0 = time.time()
    V = S(0, [R(1)] + [G[f"v{i}"] for i in range(1, N + 1)])
    x = S(0, [G[f"x{i}"] for i in range(N + 1)])
    w = S(0, [G[f"w{i}"] for i in range(N + 1)])
    pinv = S(-1, [R(1)])
    t = S(2, [R(fmpq(-1, 4))])
    ti = S(-2, [R(-4)])
    dl = G["dl"]

    def D(f):
        return f.deriv() * V

    cpd = V * pinv + x
    c = (cpd + w) * fmpq(1, 2)
    d = (cpd - w) * fmpq(1, 2)
    ci, di = c.inv(), d.inv()
    a = x - t * (dl * fmpq(1, 2))
    sig = t * dl + w * 2
    u = D(c) * ci - sig
    vq = D(d) * di + sig
    VAL = {"t": t, "c": c, "d": d, "a": a, "u": u, "v": vq}
    INVS = {"t": ti, "c": ci, "d": di}
    pw = {}

    def power(name, e):
        key = (name, e)
        if key not in pw:
            if e == 0:
                pw[key] = S.const(1)
            elif e > 0:
                pw[key] = power(name, e - 1) * VAL[name]
            else:
                pw[key] = power(name, e + 1) * INVS[name]
        return pw[key]

    def evaluate(poly):
        groups = {}
        for ex, co in poly.items():
            cst = R(fmpq(co.numerator, co.denominator))
            key = []
            for name, e in zip(laurent.ALL, ex):
                if e == 0:
                    continue
                if name in G:
                    cst = cst * G[name] ** e
                else:
                    key.append((name, e))
            key = tuple(key)
            groups[key] = groups.get(key, R(0)) + cst
        tot = None
        for key, cst in groups.items():
            term = S.const(1)
            for name, e in key:
                term = term * power(name, e)
            term = term * cst
            tot = term if tot is None else tot + term
        return tot

    field = laurent._read(ROWS / "field.txt", laurent.ALL)
    A = evaluate(field["A"])
    eta = D(u) + u * u - A
    VAL["e"] = eta
    res = {"Da": D(a) - (S.const(G["hF"]) - a * a - t * c * (2 * dl)),
           "Dv": D(vq) - (A - eta - vq * vq),
           "De": D(eta) - evaluate(field["D_e"])}
    allrows = laurent._read(ROWS / "rows_chart.txt", laurent.ALL)
    for name in rows if rows is not None else list(allrows):
        t1 = time.time()
        res[name] = evaluate(allrows[name])
        if verbose:
            print(f"  series {name}: {len(allrows[name])} terms, {time.time()-t1:.1f} s", flush=True)
    eqs = {}
    for name, s in res.items():
        for j, cf in enumerate(s.co):
            eqs[f"{name}[{s.val + j}]"] = cf
    if verbose:
        print(f"series done in {time.time()-t0:.1f} s; nominal valuations " +
              ", ".join(f"{k} {s.val}" for k, s in res.items()), flush=True)
    return eqs, ctx, names, {k: s.val for k, s in res.items()}


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    eqs, ctx, names, vals = equations(N, sys.argv[2:] or None)
    for k, f in eqs.items():
        s = str(f)
        print(f"{k}: {len(f)} terms  {s[:150]}")
