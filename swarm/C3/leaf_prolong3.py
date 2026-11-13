"""c1 != 0 branch: is the curve R9(x0, y) = 0 invariant under D_s?  Compute D_s R9 on x1 = X1 and its
resultant with R9. Also the time consistency D_T(x1 - X1) = 0, which brings in c3."""
import pickle
import sympy as sp

x0, x1, y, c, c1, c2, c3 = sp.symbols('x0 x1 y c c1 c2 c3')
dat = pickle.load(open('swarm/C3/leaf_prolong.pkl', 'rb'))
dat2 = pickle.load(open('swarm/C3/leaf_prolong2.pkl', 'rb'))
X2, X1, Rn = dat['X2'], dat2['X1'], dat2['Rn']
Ys = ((x0*(x0**2 + y**2 - c/2) - x0*x1)/y).subs(x1, X1)
R9 = [f for f, m in sp.factor_list(Rn)[1] if sp.Poly(f, x0, y).total_degree() > 1][0]
print("R9 =", R9)
DR = sp.together(sp.diff(R9, x0)*X1 + sp.diff(R9, y)*Ys)
DRn = sp.fraction(sp.cancel(DR))[0]
DRn = sp.factor(DRn)
fl = sp.factor_list(DRn)
print("D_s R9 numerator factors (deg, nterms):", [(sp.Poly(f, x0, y).total_degree(), len(sp.Poly(f, x0, y).terms()), m) for f, m in fl[1]])
big = [f for f, m in fl[1] if sp.Poly(f, x0, y).total_degree() > 2]
# numeric specialisations of the constants: is R9 | D_s R9 ?  generic and self-similar-like relation c2 = 2 c1^2/c
for vals in ({c: 3, c1: 2, c2: 5}, {c: 3, c1: 2, c2: sp.Rational(8, 3)}, {c: 3, c1: -2, c2: 7}, {c: -1, c1: 1, c2: 1}):
    r9 = sp.Poly(R9.subs(vals), x0, y)
    out = []
    for f in big:
        g = sp.gcd(r9, sp.Poly(f.subs(vals), x0, y))
        out.append(g.total_degree())
    print(vals, " R9 irreducible:", len(sp.factor_list(r9.as_expr())[1]) == 1, " gcd degrees with D_s R9 factors:", out)
pickle.dump({'R9': R9, 'DRn': DRn}, open('swarm/C3/leaf_prolong3.pkl', 'wb'))
