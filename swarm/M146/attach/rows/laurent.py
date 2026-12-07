"""Pure-Python loader for field.txt, rows_jet.txt, rows_chart.txt (standard library only; exact, Fraction).

A polynomial is a dict {exponent tuple: Fraction} over the variables ALL (t, c, d may have negative exponents;
in the files they are written with ti, ci, di). Jet variables r2..r6, s2..s6 occur only in rows_jet.txt.

    import laurent
    L = laurent.load(".")              # the directory with the three .txt files
    L.field["t"]                       # D(t), a dict
    L.chart["R3_H04"]                  # a row on the chart
    laurent.ev(L.chart["R1_W12"], pt)  # exact value at a point pt = {name: Fraction} (all of ALL)
    L.D(f)                             # the derivation on Laurent polynomials in ALL (constants have D = 0)
    L.row_from_jets("R1_W12", pt)      # the row from rows_jet.txt via r_{j+1} = (D + u) r_j, at pt

Self-check: python3 laurent.py <dir>
"""
import sys
from fractions import Fraction
from pathlib import Path

CHART = ("t", "c", "d", "a", "u", "v", "e")
CONST = ("dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG")
ALL = CHART + CONST
JETS = tuple(f"{h}{j}" for j in range(2, 7) for h in "rs")
ROWS = ("R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40")
INV = {"ti": "t", "ci": "c", "di": "d"}


def _parse(s, names):
    idx = {n: i for i, n in enumerate(names)}
    out = {}
    s = s.replace(" ", "")
    i, n = 0, len(s)
    while i < n:
        j = i + 1
        while j < n and s[j] not in "+-":
            j += 1
        tok = s[i:j]
        i = j
        sign = -1 if tok[0] == "-" else 1
        tok = tok.lstrip("+-")
        co = Fraction(sign)
        ex = [0] * len(names)
        for f in tok.split("*"):
            if f[0].isdigit():
                co *= Fraction(f)
                continue
            k, _, e = f.partition("^")
            e = int(e) if e else 1
            if k in INV:
                k, e = INV[k], -e
            ex[idx[k]] += e
        key = tuple(ex)
        out[key] = out.get(key, 0) + co
        if out[key] == 0:
            del out[key]
    return out


def _read(path, names):
    out = {}
    for line in Path(path).read_text().splitlines():
        if line.startswith("//") or not line.strip():
            continue
        lhs, rhs = line.split(" = ", 1)
        out[lhs.replace("poly ", "").strip()] = _parse(rhs.rstrip(";"), names)
    return out


def ev(f, pt, names=ALL):
    tot = Fraction(0)
    vals = [Fraction(pt[n]) for n in names]
    for ex, co in f.items():
        term = co
        for v, e in zip(vals, ex):
            if e:
                term *= v ** e
        tot += term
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
            k = tuple(a + b for a, b in zip(k1, k2))
            h[k] = h.get(k, 0) + v1 * v2
    return {k: v for k, v in h.items() if v}


def var(name, names=ALL):
    ex = [0] * len(names)
    ex[names.index(name)] = 1
    return {tuple(ex): Fraction(1)}


def specialize(f, values, names=ALL):
    """Substitute numbers for some variables (dict name -> Fraction); exponents of those become 0."""
    pos = [(names.index(k), Fraction(v)) for k, v in values.items()]
    h = {}
    for ex, co in f.items():
        ex = list(ex)
        for i, val in pos:
            if ex[i]:
                co *= val ** ex[i]
                ex[i] = 0
        k = tuple(ex)
        h[k] = h.get(k, 0) + co
    return {k: v for k, v in h.items() if v}


class Data:
    def __init__(self, d):
        d = Path(d)
        F = _read(d / "field.txt", ALL)
        self.field = {k: F["D_" + k] for k in CHART}
        self.A = F["A"]
        self.chart = _read(d / "rows_chart.txt", ALL)
        self.jet = _read(d / "rows_jet.txt", ALL + JETS)

    def D(self, f, field=None):
        field = field or self.field
        out = {}
        for i, x in enumerate(CHART):
            df = {}
            for ex, co in f.items():
                if ex[i]:
                    k = list(ex)
                    k[i] -= 1
                    df[tuple(k)] = df.get(tuple(k), 0) + co * ex[i]
            if df:
                out = add(out, mul(df, field[x]))
        return out

    def row_from_jets(self, name, pt):
        consts = {k: pt[k] for k in CONST}
        field = {k: specialize(f, consts) for k, f in self.field.items()}
        A = specialize(self.A, consts)
        u, v, e = var("u"), var("v"), var("e")
        r = {2: add(A, e)}
        s = {2: add(A, e, -1)}
        for j in range(2, 6):
            r[j + 1] = add(self.D(r[j], field), mul(u, r[j]))
            s[j + 1] = add(self.D(s[j], field), mul(v, s[j]))
        full = dict(pt)
        for j in range(2, 7):
            full[f"r{j}"], full[f"s{j}"] = ev(r[j], pt), ev(s[j], pt)
        return ev(self.jet[name], full, ALL + JETS)


def load(d):
    return Data(d)


if __name__ == "__main__":
    import random
    L = load(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent)
    random.seed(1)
    pt = {k: Fraction(random.randint(-9, 9) or 1, random.randint(1, 7)) for k in ALL}
    for name in ROWS:
        assert ev(L.chart[name], pt) == L.row_from_jets(name, pt), name
    # u = r1: D u = r2 - u^2, D v = s2 - v^2, e = (r2 - s2)/2
    assert add(L.field["u"], add(add(L.A, var("e")), mul(var("u"), var("u")), -1), -1) == {}
    assert add(L.field["v"], add(add(L.A, var("e"), -1), mul(var("v"), var("v")), -1), -1) == {}
    print("laurent.py self-check passed: chart rows = jet rows at a random point; Du, Dv consistent with A")
