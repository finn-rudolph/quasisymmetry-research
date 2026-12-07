"""Check that the level-3 condition C3 (source file, Bishop-frame variables) vanishes identically on the chart
when the chart field A of the attached rows is used: section K = 1, Kb = 1/t, g = a, gb = (a + dl t)/t, Q = t c,
Qb = d/t, Q' = Q u, Qb' = Qb v, Q'' = Q (A + e), Qb'' = Qb (A - e).  Also: C3 is invariant under the complex frame
rotation K -> l K, Kb -> Kb/l, g -> l g, gb -> gb/l, Q_j -> l^2 Q_j, Qb_j -> Qb_j/l^2 (so the section is legitimate),
and the sextupole expression c.txt has charge 1 (Kb^2 C -> l^... reported).
Run: swarm/sw run M150 swarm/M150/brief/check_c3.py
"""
import sys
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "X64" / "attach" / "polys"))
sys.path.insert(0, str(ROOT / "M146" / "attach" / "rows"))
import ring  # noqa: E402
import laurent  # noqa: E402

P = ring.load()
C3 = P["C3"]
V = ring.V
t, c, d, a, u, v, e, dl = sp.symbols("t c d a u v e dl")
consts = {n: sp.Symbol(n) for n in laurent.CONST}
L = laurent.load(str(ROOT / "M146" / "attach" / "rows"))
syms = [sp.Symbol(n) for n in laurent.ALL]


def to_sp(f):
    return sp.Add(*[co * sp.Mul(*[s ** k for s, k in zip(syms, ex)]) for ex, co in f.items()])


A = to_sp(L.field["u"]) - sp.Symbol("e") + sp.Symbol("u") ** 2   # D_u = A + e - u^2
A = sp.expand(A)
assert sp.expand(to_sp(L.field["v"]) - (A - sp.Symbol("e") - sp.Symbol("v") ** 2)) == 0
# map constant names: ring.py uses hF hFF omF omG; laurent uses the same names
sub = {V["K0"]: 1, V["Kb0"]: 1 / t, V["g0"]: a, V["gb0"]: (a + dl * t) / t,
       V["Q0"]: t * c, V["Q1"]: t * c * u, V["Q2"]: t * c * (A + e),
       V["Qb0"]: d / t, V["Qb1"]: d / t * v, V["Qb2"]: d / t * (A - e)}
for n in ("hF", "hFF", "omF", "omG"):
    sub[V[n]] = sp.Symbol(n)
res = sp.simplify(sp.expand(C3.xreplace(sub)))
print("C3 on the chart with the attached A:", res)
ok = res == 0
lam = sp.Symbol("lam")
rot = {V["K0"]: lam * V["K0"], V["Kb0"]: V["Kb0"] / lam, V["g0"]: lam * V["g0"], V["gb0"]: V["gb0"] / lam}
for j in range(3):
    rot[V[f"Q{j}"]] = lam ** 2 * V[f"Q{j}"]
    rot[V[f"Qb{j}"]] = V[f"Qb{j}"] / lam ** 2
inv = sp.expand(C3.xreplace(rot) - C3)
print("C3 rotation-invariant:", inv == 0)
ok &= inv == 0
cc = sp.expand(P["c"].xreplace(rot) / P["c"])
print("c.txt (Kb^2 C) scales by:", sp.factor(sp.simplify(cc)))
print("number of monomials of C3:", len(sp.Add.make_args(C3)))
print("OK" if ok else "FAILED")
sys.exit(0 if ok else 3)
