"""Referee's independent construction of the germ residuals of X116 (no lane code imported).

Source: the frozen Lean term tables `lean/QS/Data/TStar4.lean` (own decoder of the bijective base-24 codes), checked
against `swarm/M146/attach/rows/field.txt` (own sympy parser).  Engine: sympy sparse polynomial rings over QQ.

Construction (different from the lane's): no auxiliary row A and no inverse symbols.  In the chart coordinates
c, d (given by the chart: Z, C, D) and the Euler jets of x, l, p,
  U = c*u = Dc - sigma*c,  W = d*v = Dd + sigma*d    (from D_c = c(u+sigma), D_d = d(v-sigma), checked)
  R = c*r = DU - sigma*U,  H = d*h = DW + sigma*W     (r = Du+u^2, h = Dv+v^2)
  eta = (r-h)/2 = N/(2cd), N = dR - cH                (from D_u - D_v = 2e - u^2 + v^2, checked)
and the residuals
  S = Da - D_a,   F = tcd*((Du - D_u) + (Dv - D_v))/2,   G = (tcd)^2*(D eta - D_e)
where each table monomial is evaluated with its denominators t, c, d tracked exactly and cleared by tcd, (tcd)^2.
D = -(l0/2)*theta, theta t = 2t, theta y_j = y_{j+1}.

Output: review/indep_groups.json, the groups key (i, j', -2h) -> coefficient polynomial in X, L, P, b, q, constants,
with keys of zero coefficient kept; and a comparison with the lane's certificate rows.
"""
from fractions import Fraction
import json
import re
import sys
import time
from pathlib import Path

import sympy as sp
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
LEAN = ROOT / "lean/QS/Data/TStar4.lean"
FIELDTXT = ROOT / "swarm/M146/attach/rows/field.txt"
ALPHA = "t c d a u v e ti ci di dl hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
CONST = ALPHA[10:]
NJ = 5  # jets 0..NJ

t0 = time.time()


def decode_lean():
    text = LEAN.read_text()
    lists = {}
    for m in re.finditer(r"def (\w+) : List \(ℤ × ℕ\) :=\s*\[(.*?)\]", text, re.S):
        lists[m.group(1)] = [(int(a), int(b)) for a, b in re.findall(r"\((-?\d+),\s*(\d+)\)", m.group(2))]
    tables = {}
    for m in re.finditer(r"def (\w+) : TermTable where\s*scale := (\d+) / (\d+)\s*chunks := \[([^\]]*)\]", text):
        scale = Fraction(int(m.group(2)), int(m.group(3)))
        terms = {}
        for ch in m.group(4).split(","):
            for coef, code in lists[ch.strip()]:
                exps = [0] * 24
                n = code
                while n > 0:
                    n -= 1
                    exps[n % 24] += 1
                    n //= 24
                terms[tuple(exps)] = terms.get(tuple(exps), 0) + coef * scale
        tables[m.group(1)] = {k: v for k, v in terms.items() if v}
    return tables


A_RING, *A_GENS = ring(",".join(ALPHA), QQ)
AG = dict(zip(ALPHA, A_GENS))


def table_poly(terms):
    return A_RING({k: QQ(v.numerator, v.denominator) for k, v in terms.items()})


def field_from_lean():
    tabs = decode_lean()
    names = ["D_t", "D_c", "D_d", "D_a", "D_u", "D_v", "D_e"]
    return {n: table_poly(tabs[n]) for n in names}


def field_from_txt():
    out = {}
    syms = {s: sp.Symbol(s) for s in ALPHA}
    for name, body in re.findall(r"^poly (\w+) = ([^;]+);$", FIELDTXT.read_text(), re.M):
        expr = sp.sympify(body.replace("^", "**"), locals=syms)
        out[name] = A_RING.from_expr(expr) if expr != 0 else A_RING(0)
    return out


def check_structure(fd):
    g = AG
    t, c, d, a, u, v, e, dl, hF = (g[s] for s in "t c d a u v e dl hF".split())
    sigma = dl * t + 2 * (c - d)
    assert fd["D_t"] == t * (2 * (c + d - a) - dl * t)
    assert fd["D_c"] == c * (u + sigma)
    assert fd["D_d"] == d * (v - sigma)
    assert fd["D_a"] == hF - a ** 2 - 2 * dl * t * c
    assert fd["D_u"] - fd["D_v"] == 2 * e - u ** 2 + v ** 2
    Q = fd["D_u"] + fd["D_v"] + u ** 2 + v ** 2
    assert Q.degree(g["e"]) <= 0 and Q.degree(g["u"]) <= 1 and Q.degree(g["v"]) <= 1, "Q structure"
    # degrees of D_e in e
    assert fd["D_e"].degree(g["e"]) <= 1
    return Q


# ---- jet ring -------------------------------------------------------------------------------------------------
JNAMES = ["T"] + [f"{y}{j}" for y in "XLP" for j in range(NJ + 1)] + CONST
J_RING, *J_GENS = ring(",".join(JNAMES), QQ)
JG = dict(zip(JNAMES, J_GENS))
IDX = {n: i for i, n in enumerate(JNAMES)}


def theta(f):
    out = 2 * JG["T"] * f.diff(JG["T"])
    for y in "XLP":
        for j in range(NJ + 1):
            df = f.diff(JG[f"{y}{j}"])
            if df:
                assert j < NJ, "jet overflow"
                out += JG[f"{y}{j + 1}"] * df
    return out


def Dj(f):
    return -JG["L0"] * theta(f) / 2


def chart_cd(chart):
    T, X0, L0, P0, dl = JG["T"], JG["X0"], JG["L0"], JG["P0"], JG["dl"]
    s = X0 - L0 / 2
    if chart == "Z":
        c = X0 / 2 - L0 / 4 + P0 / 4 - dl * T / 8
    elif chart == "C":
        c = P0
    elif chart == "D":
        c = s - P0
    d = s - c
    return c, d


def evaluate(poly, K, pieces):
    """Evaluate an alphabet-ring polynomial times (t c d)^K with denominators tracked by exponent."""
    T, c, d, a, U, W, N2 = pieces  # N2 = N/2 = c d eta
    const = {n: JG[n] for n in CONST}
    out = J_RING(0)
    cache = {}

    def pw(name, base, k):
        key = (name, k)
        if key not in cache:
            cache[key] = base ** k
        return cache[key]

    for exps, coef in poly.items():
        e = dict(zip(ALPHA, exps))
        pt = K + e["t"] - e["ti"]
        pc = K + e["c"] - e["ci"] - e["u"] - e["e"]
        pd = K + e["d"] - e["di"] - e["v"] - e["e"]
        assert min(pt, pc, pd) >= 0, ("not cleared", exps)
        term = J_RING(coef)
        term *= pw("T", T, pt) * pw("c", c, pc) * pw("d", d, pd) * pw("a", a, e["a"])
        term *= pw("U", U, e["u"]) * pw("W", W, e["v"]) * pw("N2", N2, e["e"])
        for n in CONST:
            if e[n]:
                term *= const[n] ** e[n]
        out += term
    return out


def residuals(chart, fd, Q):
    T, X0, L0, dl = JG["T"], JG["X0"], JG["L0"], JG["dl"]
    c, d = chart_cd(chart)
    a = X0 - dl * T / 2
    sigma = dl * T + 2 * (c - d)
    # consistency of the t component: D t = D_t holds identically in the chart
    Dt_field = T * (2 * (c + d - a) - dl * T)
    assert Dj(T) == Dt_field, "D t identity"
    U = Dj(c) - sigma * c
    W = Dj(d) + sigma * d
    R = Dj(U) - sigma * U
    H = Dj(W) + sigma * W
    N = d * R - c * H
    N2 = N / 2
    pieces = (T, c, d, a, U, W, N2)
    S = Dj(a) - evaluate(fd["D_a"], 0, pieces)
    F = (T * d * R + T * c * H - evaluate(Q, 1, pieces)) / 2
    # (tcd)^2 D(eta), eta = N/(2cd):  t^2 (DN*cd - N*D(cd)) / 2
    cd = c * d
    G = T ** 2 * (Dj(N) * cd - N * Dj(cd)) / 2 - evaluate(fd["D_e"], 2, pieces)
    return {"S": S, "F": F, "G": G}


b, q, X, L, P = sp.symbols("b q X L P")
CSYM = tuple(sp.symbols(CONST))


def groups(poly):
    out = {}
    for exps, coef in poly.items():
        e = dict(zip(JNAMES, exps))
        i = sum(e[f"L{j}"] for j in range(NJ + 1))
        jp = sum(e[f"P{j}"] for j in range(NJ + 1))
        key = (i, jp, -2 * e["T"])
        out.setdefault(key, 0)
        if any(e[f"X{j}"] for j in range(1, NJ + 1)):
            continue
        li = sum(j * e[f"L{j}"] for j in range(NJ + 1))
        pi = sum(j * e[f"P{j}"] for j in range(NJ + 1))
        val = sp.Rational(int(coef.numerator), int(coef.denominator)) * X ** e["X0"] * L ** i * (-b) ** li \
            * P ** jp * (-q) ** pi
        for n, s in zip(CONST, CSYM):
            val *= s ** e[n]
        out[key] += val
    return {k: sp.expand(v) for k, v in out.items()}


def main():
    fl = field_from_lean()
    ft = field_from_txt()
    for n, p in fl.items():
        assert ft[n] == p, f"Lean table {n} differs from field.txt"
    print("Lean tables (own decoder) = field.txt (own parser) for all seven components")
    Q = check_structure(fl)
    print("structure: D_t, D_c, D_d, D_a forms; D_u - D_v = 2e - u^2 + v^2; Q = D_u + D_v + u^2 + v^2 free of e;"
          " D_e affine in e")
    lane = {ch: json.loads((HERE.parent / f"certificate_{ch}.json").read_text()) for ch in "ZCD"}
    allg = {}
    for chart in "ZCD":
        rs = residuals(chart, fl, Q)
        maxjet = 0
        for nm, p in rs.items():
            for exps in p.keys():
                e = dict(zip(JNAMES, exps))
                for y in "XLP":
                    for j in range(NJ + 1):
                        if e[f"{y}{j}"]:
                            maxjet = max(maxjet, j)
        gr = {nm: groups(p) for nm, p in rs.items()}
        allg[chart] = gr
        print(f"chart {chart}: terms", {nm: len(p) for nm, p in rs.items()}, "max jet index", maxjet,
              "groups", {nm: len(g) for nm, g in gr.items()}, f"({time.time() - t0:.1f}s)")
        # compare with the lane's certificate rows
        loc = {str(s): s for s in (b, q, X, L, P) + CSYM}
        for nm, rows in lane[chart]["rows"].items():
            mine = gr[nm]
            theirs = {tuple(k): sp.sympify(v, locals=loc) for k, v in rows}
            same_keys = set(mine) == set(theirs)
            same_coeffs = same_keys and all(sp.expand(mine[k] - theirs[k]) == 0 for k in mine)
            print(f"   {nm}: keys equal {same_keys}, coefficients equal {same_coeffs}")
            assert same_keys and same_coeffs
        for nm in gr:
            if nm not in lane[chart]["rows"]:
                print(f"   {nm}: not in the lane's {chart} certificate (extra row of mine)")
    out = {ch: {nm: [[list(k), str(v)] for k, v in sorted(g.items())] for nm, g in gr.items()}
           for ch, gr in allg.items()}
    (HERE / "indep_groups.json").write_text(json.dumps(out, indent=0) + "\n")
    print(f"wrote indep_groups.json; total {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
