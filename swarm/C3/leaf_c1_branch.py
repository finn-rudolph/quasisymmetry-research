"""Branch Omega_T = 0, c' != 0 (open lines only). Is there any (c, c2) with c1 = 1 for which the curve
R9(x0, y) = 0 has a component invariant under D_s?  Res_y(R9, D_s R9) at numeric x0 = a_j is a polynomial in
(c, c2); a common component for parameters (c, c2) needs all of them to vanish there.
Scaling weights (x0, y, c, c1, c2) = (1, 1, 2, 4, 6) and (s, T) -> (-s, -T) allow c1 = 1."""
import pickle
import sympy as sp

x0, y, c, c1, c2 = sp.symbols('x0 y c c1 c2')
d3 = pickle.load(open('swarm/C3/leaf_prolong3.pkl', 'rb'))
R9 = sp.expand(d3['R9'].subs(c1, 1))
DR = sp.expand(sp.fraction(sp.together(d3['DRn'].subs(c1, 1)))[0])
print("deg_y R9, DR:", sp.degree(R9, y), sp.degree(DR, y), " deg_x0:", sp.degree(R9, x0), sp.degree(DR, x0))
res = []
for aj in (sp.Rational(1, 2), sp.Rational(2, 3), sp.Integer(1)):
    r = sp.resultant(sp.Poly(R9.subs(x0, aj), y), sp.Poly(DR.subs(x0, aj), y))
    r = sp.factor(r)
    fl = sp.factor_list(r)
    print("x0 =", aj, ": factors (expr if short, deg, mult):")
    for f, m in fl[1]:
        P = sp.Poly(f, c, c2)
        print("    ", f if len(str(f)) < 80 else "<deg %d>" % P.total_degree(), m)
    res.append(set(f for f, m in fl[1]))
common = set.intersection(*res)
print("common factors:", common)
pickle.dump({'res': [list(r) for r in res]}, open('swarm/C3/leaf_c1_branch.pkl', 'wb'))
