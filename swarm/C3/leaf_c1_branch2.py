"""Exceptional parameter lines of leaf_c1_branch.py: gcd(R9, D_s R9) in Q(param)[x0, y] on c2 = 0, c = 0,
c c2 = 2; and common zeros of the three degree-24 factors."""
import pickle
import sympy as sp
x0, y, c, c1, c2 = sp.symbols('x0 y c c1 c2')
d3 = pickle.load(open('swarm/C3/leaf_prolong3.pkl', 'rb'))
R9 = sp.expand(d3['R9'].subs(c1, 1))
DR = sp.expand(sp.fraction(sp.together(d3['DRn'].subs(c1, 1)))[0])
for name, sub in (("c2=0", {c2: 0}), ("c=0", {c: 0}), ("c*c2=2", {c2: 2/c})):
    a = sp.fraction(sp.together(R9.subs(sub)))[0]
    b = sp.fraction(sp.together(DR.subs(sub)))[0]
    g = sp.gcd(sp.Poly(a, x0, y), sp.Poly(b, x0, y))
    print(name, ": R9 ->", sp.factor(a))
    print("    gcd(R9, DsR9) =", sp.factor(g.as_expr()))
res = pickle.load(open('swarm/C3/leaf_c1_branch.pkl', 'rb'))['res']
big = [[f for f in r if sp.Poly(f, c, c2).total_degree() > 3][0] for r in res]
# common zeros of the three big factors: eliminate c2 pairwise, gcd in c
r01 = sp.resultant(big[0], big[1], c2)
r02 = sp.resultant(big[0], big[2], c2)
g = sp.gcd(sp.Poly(r01, c), sp.Poly(r02, c))
print("gcd of pairwise c2-resultants of the big factors (in c):", sp.factor(g.as_expr()))
