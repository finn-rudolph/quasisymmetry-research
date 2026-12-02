"""Real roots of the lane's degree-10 factor m(u) (printed in swarm/X67/mean_witness.txt)."""
import re, sympy as sp
txt = open("swarm/X67/mean_witness.txt").read()
expr = re.search(r"Irreducible degree-10 factor: (.*)", txt).group(1)
u = sp.Symbol("u")
m = sp.Poly(sp.sympify(expr, locals={"u": u}), u)
print("degree", m.degree(), "irreducible over Q:", len(sp.factor_list(m.as_expr())[1]) == 1)
for r in m.real_roots():
    print("real root", sp.N(r, 30))
print("m(3.923729544199373099371386634099029232418) =", sp.N(m.eval(sp.Float("3.923729544199373099371386634099029232418", 45)), 10))
print("m scale (|lc|):", sp.N(m.LC(), 5))
