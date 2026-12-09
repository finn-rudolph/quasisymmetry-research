"""M176 referee: own check of Lemma I (first coefficients at a type-(ii) germ in the canonical chart), chart form.

Independent code (no laurent.py, no M152 engine, no lane code): own regex parser of the frozen row files
(swarm/M146/attach/rows/rows_chart.txt, field.txt), own truncated Laurent series over Q with absolute-precision
tracking, exact rational arithmetic at random rational points (all 14 constants and all free chart coefficients
random).  Canonical chart (b400eeac_place.md Sec. 6): t = -p^2/4, D = V d/dp, V = 1 + v1 p + ..., x = x0 + x1 p + ...,
w = c - d = w0 + w1 p + ..., c + d = V/p + x, a = x - dl t/2, sigma = dl t + 2 w, u = Dc/c - sigma,
v = Dd/d + sigma, eta = Du + u^2 - A.  Checked at each point:
  [p^-5] R1 = 0,  [p^-4] R1 = -60 v1  (v1 random),
  at v1 = 0:  2 [p^0](Dv - D_v) - 1/12 [p^-3] R1 + [p^0](Da - D_a) = 2 x0^2 - hF.
A polynomial identity checked at random points (Schwartz-Zippel), exact arithmetic; not a symbolic proof.
Run: SW_MEM_GB=1 swarm/sw run M176 swarm/M176/review/own_lemma_I.py [npoints]
"""
import random
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ROWS = ROOT / "swarm/M146/attach/rows"
CONST = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]


def read_polys(path):
    out = {}
    for name, body in re.findall(r"poly\s+(\w+)\s*=\s*([^;]+);", path.read_text()):
        terms = []
        for sgn, mono in re.findall(r"([+-]?)([^+-]+)", body.replace("\n", "")):
            coef = Fr(-1 if sgn == "-" else 1)
            ex = {}
            for fac in mono.split("*"):
                fac = fac.strip()
                if re.fullmatch(r"\d+(/\d+)?", fac):
                    coef *= Fr(fac)
                    continue
                m = re.fullmatch(r"([A-Za-z]\w*)(\^(\d+))?", fac)
                assert m, fac
                ex[m.group(1)] = ex.get(m.group(1), 0) + int(m.group(3) or 1)
            terms.append((coef, ex))
        out[name] = terms
    return out


class L:
    """Truncated Laurent series: coefficients c[k] for val <= k < prec (absolute precision prec)."""

    def __init__(self, co, prec):
        self.co = {k: v for k, v in co.items() if v != 0 and k < prec}
        self.prec = prec

    @staticmethod
    def const(c, prec):
        return L({0: Fr(c)}, prec)

    def val(self):
        return min(self.co) if self.co else self.prec

    def __add__(self, o):
        if not isinstance(o, L):
            o = L.const(o, 10 ** 6)
        prec = min(self.prec, o.prec)
        co = dict(self.co)
        for k, v in o.co.items():
            co[k] = co.get(k, 0) + v
        return L(co, prec)

    __radd__ = __add__

    def __neg__(self):
        return L({k: -v for k, v in self.co.items()}, self.prec)

    def __sub__(self, o):
        return self + (-o)

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, L):
            return L({k: v * o for k, v in self.co.items()}, self.prec)
        prec = min(self.val() + o.prec, o.val() + self.prec)
        co = {}
        for i, a in self.co.items():
            for j, b in o.co.items():
                if i + j < prec:
                    co[i + j] = co.get(i + j, 0) + a * b
        return L(co, prec)

    __rmul__ = __mul__

    def inv(self):
        v = self.val()
        assert v < self.prec
        rel = self.prec - v                     # relative precision
        a0 = self.co[v]
        b = [Fr(1) / a0]
        for n in range(1, rel):
            s = sum(self.co.get(v + j, 0) * b[n - j] for j in range(1, n + 1))
            b.append(-s / a0)
        return L({-v + n: b[n] for n in range(rel)}, -v + rel)

    def dp(self):
        return L({k - 1: k * v for k, v in self.co.items() if k != 0}, self.prec - 1)

    def __getitem__(self, k):
        assert k < self.prec, ("coefficient beyond precision", k, self.prec)
        return self.co.get(k, Fr(0))


def evaluate(terms, val, cst, prec):
    tot = L({}, prec)
    cache = {}
    for coef, ex in terms:
        c = coef
        ser = None
        for v, e in ex.items():
            if v in cst:
                c *= cst[v] ** e
            else:
                key = (v, e)
                if key not in cache:
                    s = val[v]
                    for _ in range(e - 1):
                        s = s * val[v]
                    cache[key] = s
                ser = cache[key] if ser is None else ser * cache[key]
        tot = tot + (L.const(c, prec) if ser is None else ser * c)
    return tot


field = read_polys(ROWS / "field.txt")
R1 = read_polys(ROWS / "rows_chart.txt")["R1_W12"]
print(f"R1_W12: {len(R1)} terms")
NT = 14                                     # power-series terms of V, x, w (absolute precision p^NT)


def point(rng, v1zero):
    q = lambda: Fr(rng.randint(-30, 30), rng.randint(1, 9))
    cst = {n: q() for n in CONST}
    if cst["dl"] == 0:
        cst["dl"] = Fr(1)
    xs = [q() for _ in range(NT)]
    ws = [q() for _ in range(NT)]
    vs = [Fr(1), Fr(0) if v1zero else q()] + [q() for _ in range(NT - 2)]
    V = L({k: vs[k] for k in range(NT)}, NT)
    x = L({k: xs[k] for k in range(NT)}, NT)
    w = L({k: ws[k] for k in range(NT)}, NT)
    D = lambda f: V * f.dp()
    pinv = L({-1: Fr(1)}, 10 ** 6)
    t = L({2: Fr(-1, 4)}, 10 ** 6)
    ti = L({-2: Fr(-4)}, 10 ** 6)
    cpd = V * pinv + x
    c = (cpd + w) * Fr(1, 2)
    d = (cpd - w) * Fr(1, 2)
    ci, di = c.inv(), d.inv()
    a = x - t * (cst["dl"] / 2)
    sig = t * cst["dl"] + w * 2
    u = D(c) * ci - sig
    v = D(d) * di + sig
    base = {"t": t, "ti": ti, "c": c, "ci": ci, "d": d, "di": di, "a": a, "u": u, "v": v}
    Aser = evaluate(field["A"], base, cst, 10 ** 6)
    eta = D(u) + u * u - Aser
    base["e"] = eta
    r1 = evaluate(R1, base, cst, 10 ** 6)
    resv = D(v) - evaluate(field["D_v"], base, cst, 10 ** 6)
    resa = D(a) - evaluate(field["D_a"], base, cst, 10 ** 6)
    return cst, xs, vs, r1, resv, resa


rng = random.Random(1760)
npts = int(sys.argv[1]) if len(sys.argv) > 1 else 4
ok = True
for i in range(npts):
    cst, xs, vs, r1, resv, resa = point(rng, v1zero=False)
    c5, c4 = r1[-5], r1[-4]
    good = c5 == 0 and c4 == -60 * vs[1]
    print(f"point {i} (v1 = {vs[1]}): R1 precision p^{r1.prec}; [p^-5]R1 = {c5}; [p^-4]R1 + 60 v1 = {c4 + 60 * vs[1]}"
          f" -> {'OK' if good else 'FAIL'}")
    ok &= good
    cst, xs, vs, r1, resv, resa = point(rng, v1zero=True)
    comb = 2 * resv[0] - r1[-3] / 12 + resa[0]
    target = 2 * xs[0] ** 2 - cst["hF"]
    good = comb == target
    print(f"point {i} (v1 = 0): precisions R1 p^{r1.prec}, Dv-D_v p^{resv.prec}, Da-D_a p^{resa.prec};"
          f" combination = {comb}, 2 x0^2 - hF = {target} -> {'OK' if good else 'FAIL'}")
    ok &= good
print("Lemma I (chart form) at random points:", "HOLDS" if ok else "FAILS")
sys.exit(0 if ok else 1)
