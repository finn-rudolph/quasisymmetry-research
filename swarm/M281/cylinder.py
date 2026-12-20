"""Cylinder (screw pinch) model of the linear QS problem (M281, linear.md Section 3).
b = sin a(r) e_theta + cos a(r) e_z,  W = (u, v, w)(r) exp(i(m theta + k z)).
Equations: sigma(W) b = 0 (3 components), div W = 0.  The tangential components are algebraic in (v, w) with
determinant 2 k_par^2; substituting gives two first-order ODEs u' = alpha u (div) and u' = beta u (radial
component).  A nonzero solution of the mode on an interval requires alpha = beta there.  Prints alpha - beta."""
import sympy as sp
r, m, k = sp.symbols('r m k', real=True)
a = sp.Function('a')(r)
u = sp.Function('u')(r)
bt, bz = sp.sin(a), sp.cos(a)
I = sp.I
# grad W in (r, theta, z) orthonormal frame, T[i][j] = (e_i . grad) W . e_j
def eqs(u, v, w):
    T = [[sp.diff(u, r), sp.diff(v, r), sp.diff(w, r)],
         [(I*m*u - v)/r, (I*m*v + u)/r, I*m*w/r],
         [I*k*u, I*k*v, I*k*w]]
    b = [0, bt, bz]
    sb = [sum(b[i]*(T[i][j] + T[j][i]) for i in range(3)) for j in range(3)]
    div = T[0][0] + T[1][1] + T[2][2]
    return sb, div
v, w = sp.symbols('v w')
sb, div = eqs(u, v, w)
sol = sp.solve([sb[1], sb[2]], [v, w], dict=True)[0]
kpar = m*bt/r + k*bz
print('v/u =', sp.simplify(sol[v]/u)); print('w/u =', sp.simplify(sol[w]/u))
vf, wf = sp.simplify(sol[v]), sp.simplify(sol[w])
sb, div = eqs(u, vf, wf)
up = sp.Symbol('up')
dv = sp.simplify(div.subs(sp.Derivative(u, r), up))
dr = sp.simplify(sb[0].subs(sp.Derivative(u, r), up))
alpha = sp.solve(dv, up)[0] / u
beta = sp.solve(dr, up)[0] / u
alpha, beta = sp.simplify(alpha), sp.simplify(beta)
print('alpha =', alpha)
print('beta  =', beta)
diff = sp.simplify(sp.together(alpha - beta))
print('alpha - beta =', sp.factor(diff))
num = sp.numer(sp.together(diff))
print('numerator =', sp.factor(sp.expand(num)))
# checks: translation m = 1, k = 0 must give alpha = beta
print('m=1,k=0:', sp.simplify(diff.subs({m: 1, k: 0})))
print('m=0:', sp.simplify(diff.subs({m: 0})))
