"""Prolongation of the leaf constraint for unit-speed Euler flows / isodynamic leaves with Omega_T = 0.

In the Galilean frame (y = tau - Omega/2) each leaf is a solution (kappa, y)(s, T) of the Da Rios equations
    (ln kappa)_T = -2 x y - y_s,   y_T = (x_s + x^2 - y^2 + kappa^2/2)_s,   x = kappa_s/kappa,
with the constraint  kappa^2/2 + 2 y^2 + 2 x^2 = c(T)  for all s.
Jets: x0, x1, x2, ... (s-derivatives of x), y, constants c, c1 = c', c2 = c''.
"""
import sympy as sp

N = 7
xs = sp.symbols('x0:%d' % N)
y, c, c1, c2, c3 = sp.symbols('y c c1 c2 c3')
x0, x1 = xs[0], xs[1]
E = 2*c - 4*x0**2 - 4*y**2                       # kappa^2
Ys = (x0*(x0**2 + y**2 - c/2) - x0*x1)/y          # y_s from d_s of the constraint (K1)

def Ds(f):
    out = sp.diff(f, y)*Ys
    for k in range(N - 1):
        out += sp.diff(f, xs[k])*xs[k + 1]
    return out

lnk_T = -2*x0*y - Ys
Y_T = Ds(x1 + x0**2 - y**2 + E/2)
X_T = [Ds(lnk_T)]
for k in range(1, 4):
    X_T.append(Ds(X_T[-1]))

def DT(f, cs=((c, c1), (c1, c2), (c2, c3))):
    out = sp.diff(f, y)*Y_T
    for k in range(4):
        out += sp.diff(f, xs[k])*X_T[k]
    for a, b in cs:
        out += sp.diff(f, a)*b
    return out

# K2: d_T of (E - kappa^2) = 0  with (kappa^2)_T = 2 E lnk_T
K2 = sp.together(DT(E) - 2*E*lnk_T)
num2, den2 = sp.fraction(K2)
num2 = sp.expand(num2)
print("K2 numerator degree in x2:", sp.degree(num2, xs[2]), " in x3:", sp.degree(num2, xs[3]))
X2 = sp.solve(num2, xs[2])
assert len(X2) == 1
X2 = sp.factor(X2[0])
print("x2 =", X2)

# reduce higher jets with x2 = X2
def Dsr(f):   # D_s on functions of (x0, x1, y) with x2 -> X2
    return sp.diff(f, y)*Ys + sp.diff(f, x0)*x1 + sp.diff(f, x1)*X2

X3 = sp.together(Dsr(X2))
X4 = sp.together(Dsr(X3))
red = {xs[2]: X2, xs[3]: X3, xs[4]: X4}
# K3: d_T (x2 - X2) = 0
K3 = DT(xs[2] - X2)
K3 = sp.together(K3.subs(red))
num3, den3 = sp.fraction(sp.cancel(K3))
num3 = sp.factor(num3)
print("K3 numerator factors:")
for f, m in sp.factor_list(num3)[1]:
    print("  mult", m, " nterms", len(sp.Poly(f, x0, x1, y).terms()), " :", f if len(str(f)) < 400 else str(f)[:400] + " ...")
print("K3 at c1=0,c2=0:", sp.simplify(num3.subs({c1: 0, c2: 0})))
sp.srepr
import pickle
pickle.dump({'X2': X2, 'num3': num3}, open('swarm/C3/leaf_prolong.pkl', 'wb'))
