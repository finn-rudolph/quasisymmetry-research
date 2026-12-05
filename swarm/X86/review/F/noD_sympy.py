"""Fork F: second solver (sympy groebner, lex, QQ) for the U = 0 angular ideal without D_H2."""
import sys
from pathlib import Path
import sympy as s
HERE = Path(__file__).resolve().parent
eq = []
for line in (HERE.parents[1] / sys.argv[1]).read_text().splitlines():
    if " position coefficients " in line and not line.startswith("D_H2"):
        eq.extend(s.sympify(line.split(" position coefficients ", 1)[1]))
x = s.Symbol(sys.argv[2]); zi = s.Symbol("zi"); o = s.Symbol("o")
eq.append(zi * x * (x + 1) * (o - 4) - 1)
G = s.groebner(eq, s.Symbol("chi"), s.Symbol("eta"), o, zi, x, order="lex", domain="QQ")
uni = [p for p in G.exprs if p.free_symbols == {x}]
print("basis size", len(G.exprs))
for p in uni:
    print("univariate", s.factor(p))
print("complete")
