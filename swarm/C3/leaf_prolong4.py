"""Self-similar relation c2 = 2 c1^2/c: factor R9 and find the invariant curve."""
import pickle
import sympy as sp
x0, x1, y, c, c1, c2 = sp.symbols('x0 x1 y c c1 c2')
d3 = pickle.load(open('swarm/C3/leaf_prolong3.pkl', 'rb'))
d2 = pickle.load(open('swarm/C3/leaf_prolong2.pkl', 'rb'))
R9, DRn, X1 = d3['R9'], d3['DRn'], d2['X1']
r = sp.factor(sp.fraction(sp.together(R9.subs(c2, 2*c1**2/c)))[0])
print("R9 | c2=2c1^2/c :", r)
dr = sp.fraction(sp.together(DRn.subs(c2, 2*c1**2/c)))[0]
for f, m in sp.factor_list(r)[1]:
    if sp.Poly(f, x0, y).total_degree() >= 2:
        g = sp.gcd(sp.Poly(f, x0, y, c, c1), sp.Poly(dr, x0, y, c, c1))
        print("factor deg", sp.Poly(f, x0, y).total_degree(), "gcd with DsR9:", sp.factor(g.as_expr()))
        print("   X1 on it (num/den):", sp.factor(sp.together(X1.subs(c2, 2*c1**2/c))))
# is R9 identically factorisable for other relations?  discriminant-free test: generic irreducibility shown numerically.
