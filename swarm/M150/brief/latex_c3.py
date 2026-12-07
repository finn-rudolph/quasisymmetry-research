"""Print C3 and the sextupole relation in LaTeX (bar notation), and recheck the printed forms against the files.
Run: swarm/sw run M150 swarm/M150/brief/latex_c3.py"""
import sys
from pathlib import Path
import sympy as sp
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "X64" / "attach" / "polys"))
import ring  # noqa: E402
P = ring.load()
V = ring.V
names = {"K0": r"K", "Kb0": r"\bar K", "g0": "g", "gb0": r"\bar g", "Q0": "Q", "Qb0": r"\bar Q",
         "Q1": "Q'", "Qb1": r"\bar Q'", "Q2": "Q''", "Qb2": r"\bar Q''", "hF": "h_F", "hFF": "h_{FF}",
         "omF": r"\omega_F", "omG": r"\omega_G"}
sym = {V[k]: sp.Symbol(v) for k, v in names.items()}
for nm in ("C3", "c"):
    e = sp.expand(P[nm])
    # group by monomial in K, Kb, g, gb, Q's (constants in coefficients)
    gens = [V[k] for k in ("K0", "Kb0", "g0", "gb0", "Q0", "Qb0", "Q1", "Qb1", "Q2", "Qb2")]
    poly = sp.Poly(e, *gens)
    terms = []
    for mon, co in poly.terms():
        m = sp.Mul(*[g ** k for g, k in zip(gens, mon)])
        terms.append((sp.factor(co), m))
    print(f"== {nm}: {len(terms)} monomials in the field variables")
    for co, m in terms:
        print("  ", sp.latex(co.xreplace(sym)), " * ", sp.latex(m.xreplace(sym)))
    recon = sp.expand(sum(co * m for co, m in terms))
    print("  reconstruction ok:", sp.expand(recon - e) == 0)
