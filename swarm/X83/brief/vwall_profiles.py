"""Which profile constants enter each wall face, at varying X and at X = 1 (stationary)."""
from pathlib import Path
import sympy as sp
X = sp.Symbol("X")
for line in Path("swarm/X83/brief/vwall_faces.txt").read_text().splitlines():
    k, e = line.split("|")
    f = sp.sympify(e)
    prof = lambda g: sorted(str(s) for s in g.free_symbols if str(s) not in ("X", "B", "L", "P", "u", "v", "du", "dv"))
    f1 = sp.expand(f.subs(X, 1))
    # profile part: coefficients of profile monomials as polynomials in X
    P = sp.Poly(f, *[sp.Symbol(s) for s in prof(f)]) if prof(f) else None
    info = []
    if P is not None:
        for mon, c in P.terms():
            if any(mon):
                info.append((str(P.gens[[i for i, m in enumerate(mon) if m][0]]), str(sp.factor(c))))
    print(k, "| at X free:", prof(f), "| at X = 1:", prof(f1))
    for nm, c in info:
        print("    coefficient of", nm, ":", c)
