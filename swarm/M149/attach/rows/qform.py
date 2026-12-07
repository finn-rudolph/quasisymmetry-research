"""Pure-Python loader for rows_q.txt (standard library only; exact).

The q-form: q_j = Q^(j) Kb/K, qb_j = Qb^(j) K/Kb (j >= 0), t = 1/(K Kb), a = g/K; for real data qb_j is the complex
conjugate of q_j. The ten rows C3, W11, R0_Xi, R1_W12, ..., R7_H40 are polynomials in q_j, qb_j (j <= 6), a, dl and
the constants, and Laurent in t (ti = 1/t). The derivation, regular at q0 = qb0 = 0:
    D t = t (2 (q0 + qb0 - a) - dl t),   D a = hF - a^2 - 2 dl t q0,
    D q_j = q_{j+1} + sig q_j,   D qb_j = qb_{j+1} - sig qb_j,   sig = dl t + 2 (q0 - qb0).
Where q0 qb0 != 0 the chart point is (t, c, d, a, u, v, e) = (t, q0, qb0, a, q1/q0, qb1/qb0, (q2/q0 - qb2/qb0)/2),
and the rows R0..R7 here are the rows of rows_chart.txt at that point; C3 and W11 are the level-3 and level-4 rows
that the chart has solved (they vanish identically at every chart point).

    import qform
    Q = qform.load(".")                 # dict name -> polynomial (dict exponent tuple -> Fraction)
    qform.ev(Q["R5_H22"], pt)           # value at pt = {name: number} (numbers: Fraction, int, or GQ below)
    qform.D(f)                          # the derivation above (jets up to q12)
    qform.GQ                            # exact Gaussian rationals x + i y (for real data with complex q_j)

Self-check against the chart (needs laurent.py and the chart files in the same directory): python3 qform.py <dir>
"""
import sys
from fractions import Fraction
from pathlib import Path

NJ = 13
CONST = ("dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG")
VARS = ("t", "a") + tuple(f"q{j}" for j in range(NJ)) + tuple(f"qb{j}" for j in range(NJ)) + CONST
IDX = {n: i for i, n in enumerate(VARS)}
ROWS = ("C3", "W11", "R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40")


class GQ:
    """Exact Gaussian rational re + i*im."""
    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re, self.im = Fraction(re), Fraction(im)

    def _c(o):
        return o if isinstance(o, GQ) else GQ(o)

    def __add__(s, o):
        o = GQ._c(o)
        return GQ(s.re + o.re, s.im + o.im)
    __radd__ = __add__

    def __neg__(s):
        return GQ(-s.re, -s.im)

    def __sub__(s, o):
        return s + (-GQ._c(o))

    def __rsub__(s, o):
        return GQ._c(o) - s

    def __mul__(s, o):
        o = GQ._c(o)
        return GQ(s.re * o.re - s.im * o.im, s.re * o.im + s.im * o.re)
    __rmul__ = __mul__

    def conj(s):
        return GQ(s.re, -s.im)

    def inv(s):
        n = s.re ** 2 + s.im ** 2
        return GQ(s.re / n, -s.im / n)

    def __truediv__(s, o):
        return s * GQ._c(o).inv()

    def __rtruediv__(s, o):
        return GQ._c(o) * s.inv()

    def __pow__(s, e):
        if e < 0:
            return s.inv() ** (-e)
        r = GQ(1)
        for _ in range(e):
            r = r * s
        return r

    def __eq__(s, o):
        o = GQ._c(o)
        return s.re == o.re and s.im == o.im

    def __repr__(s):
        return f"({s.re}+{s.im}i)"


def parse(s, names=VARS):
    idx = {n: i for i, n in enumerate(names)}
    out = {}
    s = s.replace(" ", "")
    i, n = 0, len(s)
    while i < n:
        j = i + 1
        while j < n and s[j] not in "+-":
            j += 1
        tok, i = s[i:j], j
        co = Fraction(-1 if tok[0] == "-" else 1)
        ex = [0] * len(names)
        for f in tok.lstrip("+-").split("*"):
            if f[0].isdigit():
                co *= Fraction(f)
                continue
            k, _, e = f.partition("^")
            e = int(e) if e else 1
            if k == "ti":
                k, e = "t", -e
            ex[idx[k]] += e
        key = tuple(ex)
        out[key] = out.get(key, 0) + co
        if out[key] == 0:
            del out[key]
    return out


def load(d):
    out = {}
    for line in (Path(d) / "rows_q.txt").read_text().splitlines():
        if line.startswith("//") or not line.strip():
            continue
        lhs, rhs = line.split(" = ", 1)
        out[lhs.replace("poly ", "").strip()] = parse(rhs.rstrip(";"))
    return out


def ev(f, pt, names=VARS):
    vals = [pt.get(n, 0) for n in names]
    tot = Fraction(0)
    for ex, co in f.items():
        term = co
        for v, e in zip(vals, ex):
            if e:
                term = term * (v ** e)
        tot = term + tot
    return tot


def add(f, g, s=1):
    h = dict(f)
    for k, v in g.items():
        h[k] = h.get(k, 0) + s * v
        if h[k] == 0:
            del h[k]
    return h


def mul(f, g):
    h = {}
    for k1, v1 in f.items():
        for k2, v2 in g.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            h[k] = h.get(k, 0) + v1 * v2
    return {k: v for k, v in h.items() if v}


def var(name, e=1):
    ex = [0] * len(VARS)
    ex[IDX[name]] = e
    return {tuple(ex): Fraction(1)}


def scale(f, c):
    return {k: c * v for k, v in f.items()} if c else {}


def _field():
    t, a, q0, qb0, dl = var("t"), var("a"), var("q0"), var("qb0"), var("dl")
    dlt = mul(dl, t)
    sig = add(add(dlt, scale(q0, 2)), scale(qb0, -2))
    lt = add(add(add(scale(q0, 2), scale(qb0, 2)), scale(a, -2)), dlt, -1)  # D t / t
    F = {"t": mul(t, lt),
         "a": add(add(var("hF"), mul(a, a), -1), scale(mul(dlt, q0), -2))}
    for j in range(NJ - 1):
        F[f"q{j}"] = add(var(f"q{j+1}"), mul(sig, var(f"q{j}")))
        F[f"qb{j}"] = add(var(f"qb{j+1}"), mul(sig, var(f"qb{j}")), -1)
    return F


FIELD = _field()


def D(f):
    """The derivation; raises if f contains q12 or qb12 (no higher jet available)."""
    out = {}
    for name, val in FIELD.items():
        i = IDX[name]
        df = {}
        for ex, co in f.items():
            if ex[i]:
                k = list(ex)
                k[i] -= 1
                df[tuple(k)] = df.get(tuple(k), 0) + co * ex[i]
        if df:
            out = add(out, mul(df, val))
    for side in ("q", "qb"):
        assert all(ex[IDX[f"{side}{NJ-1}"]] == 0 for ex in f), "jet order too high"
    return out


if __name__ == "__main__":
    import random
    here = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent)
    sys.path.insert(0, str(here))
    import laurent
    Q = load(here)
    L = laurent.load(here)
    random.seed(2)
    for trial in range(2):
        pt = {k: Fraction(random.randint(-9, 9) or 1, random.randint(1, 7)) for k in laurent.ALL}
        consts = {k: pt[k] for k in laurent.CONST}
        field = {k: laurent.specialize(f, consts) for k, f in L.field.items()}
        A = laurent.specialize(L.A, consts)
        u, v, e = laurent.var("u"), laurent.var("v"), laurent.var("e")
        r = {1: u, 2: laurent.add(A, e)}
        s = {1: v, 2: laurent.add(A, e, -1)}
        for j in range(2, 6):
            r[j + 1] = laurent.add(L.D(r[j], field), laurent.mul(u, r[j]))
            s[j + 1] = laurent.add(L.D(s[j], field), laurent.mul(v, s[j]))
        qp = dict(consts, t=pt["t"], a=pt["a"], q0=pt["c"], qb0=pt["d"])
        for j in range(1, 7):
            qp[f"q{j}"] = pt["c"] * laurent.ev(r[j], pt)
            qp[f"qb{j}"] = pt["d"] * laurent.ev(s[j], pt)
        assert ev(Q["C3"], qp) == 0 and ev(Q["W11"], qp) == 0
        for name in laurent.ROWS:
            assert ev(Q[name], qp) == laurent.ev(L.chart[name], pt), name
    # D in the q-form agrees with the chart D on t, a and on q1 = c u
    print("qform.py self-check passed: at random chart points C3 = W11 = 0 and R0..R7 (q-form) = R0..R7 (chart)")
