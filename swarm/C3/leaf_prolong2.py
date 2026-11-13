"""Continue leaf_prolong.py.
(a) c1 = 0: check that the surviving 4-parameter family (x0, x1, y, c) is exactly the travelling waves.
(b) c1 != 0: K3 gives x1 = X1(x0, y); derive the further relations R(x0, y) = 0 and D_s R = 0.
"""
import pickle
import sympy as sp

x0, x1, y, c, c1, c2, c3 = sp.symbols('x0 x1 y c c1 c2 c3')
dat = pickle.load(open('swarm/C3/leaf_prolong.pkl', 'rb'))
X2, num3 = dat['X2'], dat['num3']
Ys = (x0*(x0**2 + y**2 - c/2) - x0*x1)/y

# (a) travelling waves: kappa(s), y = v/2 + m/(2 kappa^2), kappa'^2 = F(kappa)
k, v, m = sp.symbols('kappa v m')
F = (c/2 - v**2/4)*k**2 - k**4/4 - v*m/2 - m**2/(4*k**2)
kp = sp.sqrt(F)                       # kappa'
kpp = sp.diff(F, k)/2                 # kappa''
kppp = sp.diff(kpp, k)*kp
tw_x0 = kp/k
tw_x1 = kpp/k - F/k**2
tw_x2 = kppp/k - 3*kp*kpp/k**2 + 2*kp*F/k**3
tw_y = v/2 + m/(2*k**2)
chk_E = sp.simplify(2*c - 4*tw_x0**2 - 4*tw_y**2 - k**2)
chk_x2 = sp.simplify((tw_x2 - X2.subs({c1: 0}).subs({x0: tw_x0, x1: tw_x1, y: tw_y}, simultaneous=True)))
print("(a) travelling wave: constraint residual", chk_E, "; x2 residual", chk_x2)
J = sp.Matrix([tw_x0, tw_x1, tw_y]).jacobian([k, v, m])
print("(a) rank of d(x0,x1,y)/d(kappa,v,m) at a sample point:",
      J.subs({k: sp.Rational(7, 5), v: sp.Rational(1, 3), m: sp.Rational(2, 7), c: 5}).evalf(30).rank())

# (b) c1 != 0
X1 = sp.solve(num3, x1)
assert len(X1) == 1
X1 = sp.factor(X1[0])
print("(b) x1 =", X1)
R = sp.together(X2.subs(x1, X1) - (sp.diff(X1, x0)*X1 + sp.diff(X1, y)*Ys.subs(x1, X1)))
Rn = sp.factor(sp.fraction(sp.cancel(R))[0])
print("(b) R factors:")
facs = sp.factor_list(Rn)
print("   const", facs[0])
for f, mult in facs[1]:
    P = sp.Poly(f, x0, y)
    print("   mult", mult, "deg", P.total_degree(), "nterms", len(P.terms()), ":", f if len(str(f)) < 300 else str(f)[:300] + " ...")
pickle.dump({'X1': X1, 'Rn': Rn}, open('swarm/C3/leaf_prolong2.pkl', 'wb'))
