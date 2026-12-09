"""Referee spot-check of lean/QS/Data/CertBranchExamples.lean against the source JSON.

Independent of lean/gen/cert_branch.py: decodes the Lean literals, parses the JSON strings with sympy,
and compares up to one positive rational scale per polynomial (per identity for cofactors).
Run: SW_CORES=0-3 SW_MEM_GB=5 swarm/sw run X93 swarm/X93/review/spotcheck.py
"""
import json
import re
from fractions import Fraction
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
LEAN = (ROOT / "lean/QS/Data/CertBranchExamples.lean").read_text()
STATIC = json.loads((ROOT / "swarm/M152/cert/static_M148_prop2.json").read_text())
ALT3 = json.loads((ROOT / "swarm/M155/cert/alt3_finite.json").read_text())

COEF = re.compile(r"\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)")


def terms(lit):
    out = []
    for kind, c, m in COEF.findall(lit):
        c = int(c)
        out.append((c if kind == "ofNat" else -c - 1, int(m)))
    return out


def poly_def(name):
    m = re.search(rf"def {name} : CPoly :=\n  (\[.*?\])\n\n", LEAN, re.S)
    assert m, name
    return terms(m.group(1))


def cof_def(name):
    m = re.search(rf"def {name} : List \(GenRef × CPoly\) :=\n  (.*?)\n\n", LEAN, re.S)
    assert m, name
    body = m.group(1)
    parts = re.split(r"\((\.eq|\.hyp) (\d+), ", body)[1:]
    return [((parts[i], int(parts[i + 1])), terms(parts[i + 2])) for i in range(0, len(parts), 3)]


def decode(ts, syms):
    n = len(syms)
    p = sp.Integer(0)
    for c, m in ts:
        mon = sp.Integer(c)
        for i in range(n):
            e = m // 256**i % 256
            if e:
                mon *= syms[i] ** e
        assert m < 256**n, "code out of scope"
        p += mon
    return sp.expand(p)


def ratio(a, b):
    """a = r*b for a rational r (None if not proportional)."""
    a, b = sp.expand(a), sp.expand(b)
    if b == 0:
        return None if a != 0 else 0
    gens = sorted(a.free_symbols | b.free_symbols, key=str)
    if not gens:
        return sp.Rational(a, b)
    pa = sp.Poly(a, *gens)
    pb = sp.Poly(b, *gens)
    lm = pb.monoms()[0]
    r = sp.Rational(pa.coeff_monomial(lm), pb.coeff_monomial(lm))
    return r if sp.expand(a - r * b) == 0 else None


report = []

# ---- M152 static Prop. 2
vs = STATIC["ring"]["vars"]
syms = sp.symbols(vs)
loc = dict(zip(vs, syms))
P = lambda s: sp.expand(sp.sympify(s.replace("^", "**"), locals=loc))
exp = {s["eq"]: P(s["value"]) for s in STATIC["steps"] if s["op"] == "expect"}
ident = [s for s in STATIC["steps"] if s["op"] == "identity"][0]
T3, T5 = decode(poly_def("staticT3"), syms), decode(poly_def("staticT5"), syms)
tgt = decode(poly_def("staticTarget"), syms)
r3, r5, rt = ratio(T3, exp["T3"]), ratio(T5, exp["T5"]), ratio(tgt, P(ident["target"]))
report.append(f"static: Lean T3 = {r3} * JSON expect T3; T5 = {r5} * expect T5; target = {rt} * JSON target")
cofs = cof_def("staticCofactors")
gen = {0: T3, 1: T5}
lhs = sum(decode(p, syms) * gen[i] for (k, i), p in cofs)
scale_line = re.search(r"tree := \.identity (\d+) staticCofactors", LEAN).group(1)
report.append(f"static: sum a_i P_i = {ratio(lhs, tgt)} * Lean target; stored scale {scale_line}")
# JSON cofactors applied to JSON expect values give the JSON target
js = sum(P(ident["cofactors"][k]) * exp[k] for k in ("T3", "T5"))
report.append(f"static: JSON cofactors on JSON expects = {ratio(js, P(ident['target']))} * JSON target")
for (k, i), p in cofs:
    name = ["T3", "T5"][i]
    lc, jc = decode(p, syms), P(ident["cofactors"][name])
    report.append(f"static: Lean cofactor on {name} = {ratio(lc, jc)} * JSON cofactor "
                  f"(expected {Fraction(1)} * target scale / eq scale)")

# ---- M155 alt3, W0=0 factor split
vs = ALT3["ring"]["vars"]
inv = [iv for iv in ALT3["nonzero"].values()]  # idl, iX0 in hypothesis order
order = [v for v in vs if v not in inv] + inv
syms = sp.symbols(order)
loc = dict(zip(order, syms))
P = lambda s: sp.expand(sp.sympify(s.replace("^", "**"), locals=loc))
root = [s for s in ALT3["steps"] if s["op"] == "split"][0]
fs = [s for s in root["zero"] if s["op"] == "split"][0]
facs = [decode(poly_def(f"altFactor{i}"), syms) for i in range(2)]
for i, (txt, e) in enumerate(fs["factors"]):
    report.append(f"alt3: Lean altFactor{i} = {ratio(facs[i], P(txt))} * JSON factor {txt} (power {e})")
eqs = [decode(poly_def(f"altEq{i}"), syms) for i in range(7)]
names = re.findall(r"-- (\S+)\n\ndef altEq(\d+)", LEAN)
names = {int(i): n for n, i in names}
m = re.search(r"\.factors 0 (\d+) \((-?\d+)\) \[\(altFactor0, (\d+)\), \(altFactor1, (\d+)\)\]", LEAN)
s, c, e0, e1 = map(int, m.groups())
ok = sp.expand(s * eqs[0] - c * facs[0] ** e0 * facs[1] ** e1) == 0
report.append(f"alt3: split equation altEq0 = {names[0]} (JSON split eq {fs['eq']}); "
              f"{s}*altEq0 = ({c})*F0^{e0}*F1^{e1}: {ok}")
hyps = [decode(poly_def(f"altHyp{i}"), syms) for i in range(2)]
report.append(f"alt3: Lean hyps = {hyps} (JSON nonzero {list(ALT3['nonzero'])})")
iv = [loc[x] for x in inv]
for b, br in enumerate(fs["branches"]):
    keep = [s for s in br if s["op"] == "keep"][0]["eqs"]
    unit = br[-1]
    m = re.search(rf"def altChild{b} : Tree :=\n  \.step \(\.keep \[([\d, ]+)\]\) \(\.unit (\d+) altCofactors{b}\)", LEAN)
    idx = [int(x) for x in m.group(1).split(",")]
    scale = int(m.group(2))
    child_eqs = eqs + [facs[b]]
    kept = [child_eqs[i] for i in idx]
    # names of kept Lean equations, compared with the JSON keep list
    lean_names = [names.get(i, f"[{fs['factors'][b][0]}=0]") for i in idx]
    report.append(f"alt3 child {b}: Lean keep names {lean_names == keep}")
    cofs = cof_def(f"altCofactors{b}")
    total = 0
    ratios = set()
    for (k, i), p in cofs:
        a = decode(p, syms)
        if k == ".eq":
            g, jname = kept[i], keep[i]
        else:
            g, jname = hyps[i] * iv[i] - 1, "nonzero:" + list(ALT3["nonzero"])[i]
        total += a * g
        jc = P(unit["cofactors"][jname])
        # Lean cofactor a on integer numerator g_int = s_g * g_json: a * s_g should be scale * jc
        ratios.add((jname, len(p), len(sp.Poly(jc, *syms).terms()) if jc != 0 else 0))
    report.append(f"alt3 child {b}: sum a_i g_i == {scale}: {sp.expand(total - scale) == 0}; "
                  f"cofactor term counts (Lean, JSON): {sorted((n, l, j) for n, l, j in ratios)}")
    # proportionality of each Lean cofactor to its JSON cofactor (the eq scale differs per equation)
    props = []
    for (k, i), p in cofs:
        jname = keep[i] if k == ".eq" else "nonzero:" + list(ALT3["nonzero"])[i]
        props.append((jname, ratio(decode(p, syms), P(unit["cofactors"][jname])) is not None))
    report.append(f"alt3 child {b}: each Lean cofactor proportional to its JSON cofactor: {all(x for _, x in props)}")

print("\n".join(report))
