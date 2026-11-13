"""Branch Omega_T != 0 of the isodynamic leaf constraint (open lines).
Constraint: kappa^2/2 + 2 y^2 + 2 x^2 - O1 s/2 = c~(T), y = tau - Omega/2, x = kappa_s/kappa, O1 = Omega_T.
Frame d_T' = d_T + Omega d_s:  (ln kappa)_T' = -2xy - y_s,  y_T' = (x_s + x^2 - y^2 + kappa^2/2)_s - O1/2.
Phase variables at fixed T: E = kappa^2, x0, x1, ..., y, with E_s = 2 x0 E and (from d_s of the constraint)
y_s = Ys := (O1 - 8 x0 x1 - 2 x0 E)/(8 y).   Parameters O1, O2 = O1', O3 = O2'.
"""
import pickle
import sys
import sympy as sp

N = 7
xs = sp.symbols('x0:%d' % N)
E, y, O1, O2, O3, O4 = sp.symbols('E y O1 O2 O3 O4')
x0, x1 = xs[0], xs[1]
Ys = (O1 - 8*x0*x1 - 2*x0*E)/(8*y)

def Ds(f):
    out = sp.diff(f, E)*2*x0*E + sp.diff(f, y)*Ys
    for k in range(N - 1):
        out += sp.diff(f, xs[k])*xs[k + 1]
    return out

lnk_T = -2*x0*y - Ys
E_T = 2*E*lnk_T
Y_T = Ds(x1 + x0**2 - y**2 + E/2) - O1/2
X_T = [Ds(lnk_T)]
for k in range(1, 4):
    X_T.append(Ds(X_T[-1]))

def DT(f):
    out = sp.diff(f, E)*E_T + sp.diff(f, y)*Y_T
    for k in range(4):
        out += sp.diff(f, xs[k])*X_T[k]
    for a, b in ((O1, O2), (O2, O3), (O3, O4)):
        out += sp.diff(f, a)*b
    return out

K2 = sp.together(DT(Ys) - Ds(Y_T))
num2 = sp.expand(sp.fraction(K2)[0])
print("K2: degree in x3:", sp.degree(num2, xs[3]), " in x2:", sp.degree(num2, xs[2]))
top = 3 if sp.degree(num2, xs[3]) > 0 else 2
Xtop = sp.factor(sp.solve(num2, xs[top])[0])
print("x%d =" % top, Xtop if len(str(Xtop)) < 900 else str(Xtop)[:900] + " ...")
print("check O1 = 0 reduces to branch I (x2 free of O's):", sp.simplify(Xtop.subs(O1, 0)).free_symbols)
pickle.dump({'top': top, 'Xtop': Xtop}, open('swarm/C3/iso_open_prolong.pkl', 'wb'))
