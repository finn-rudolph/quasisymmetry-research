"""Referee check of C3 Theorem B, step 4 (independent of C3's pickle).
Variables along a line: x = kappa_s/kappa, x1 = x_s, y = tau - Omega/2, kappa^2 = E = 2c - 4x^2 - 4y^2 (constraint (3)).
(3)_s gives y_s = Ys.  c' = 0 gives W_s = 0, linear in x_ss: solve, then check D_s v = 0 for v = 2y + y_s/x,
and the travelling-wave form of the Da Rios flow."""
import sympy as sp
x, x1, x2, y, c = sp.symbols('x x1 x2 y c')
E = 2*c - 4*x**2 - 4*y**2
Ys = x*(x**2 + y**2 - c/2 - x1)/y
# check Ys from d_s of (3): E x + 4 y y_s + 4 x x1 = 0
assert sp.simplify(E*x + 4*y*Ys + 4*x*x1) == 0
Ds = lambda f: sp.diff(f, x)*x1 + sp.diff(f, x1)*x2 + sp.diff(f, y)*Ys
W = -2*c*y - 4*y*(x**2 + y**2) + 4*(y*x1 - x*Ys)
sol = sp.solve(sp.Eq(Ds(W), 0), x2)
assert len(sol) == 1
X2 = sp.simplify(sol[0])
v = 2*y + Ys/x
Dv = sp.simplify(Ds(v).subs(x2, X2))
print("D_s v on W_s=0:", Dv)
# Da Rios in Galilean frame: (ln kappa)_T = -2 x y - y_s ; y_T = d_s( kappa_ss/kappa - y^2 + kappa^2/2 ), kappa_ss/kappa = x1 + x^2
lnkT = -2*x*y - Ys
yT = Ds(x1 + x**2 - y**2 + E/2).subs(x2, X2)
print("(ln kappa)_T + v x:", sp.simplify(lnkT + v*x), "  y_T + v y_s:", sp.simplify(yT + v*Ys))
print("denominator of X2:", sp.factor(sp.denom(sp.together(X2))))

# ---- step 2: compatibility h_sT = h_Ts  <=>  d_s[G - 2 Omega tau] = Omega_T/2
s, T = sp.symbols('s T')
K = sp.Function('K')(s, T); tau = sp.Function('tau')(s, T); Om = sp.Function('Om')(T)
KT = -2*sp.diff(K, s)*tau - K*sp.diff(tau, s)
tauT = sp.diff(sp.diff(K, s, 2)/K - tau**2 + K**2/2, s)
q = (Om - 2*tau)/K**2
hT = 1 - 2*sp.diff(K, s, 2)/K**3 + 2*sp.diff(K, s)**2/K**4 - 2*tau*q
lhs = sp.diff(q, T).subs({sp.diff(K, T): KT, sp.diff(tau, T): tauT}).doit() - sp.diff(hT, s)
G = K**2/2 + 2*tau**2 + 2*(sp.diff(K, s)/K)**2
rhs = sp.diff(G - 2*Om*tau, s) - sp.diff(Om, T)/2
print("step 2: K^2/2*(h_sT - h_Ts) - (d_s[G-2 Om tau] - Om_T/2) =", sp.simplify(lhs*K**2/2 - rhs), "| or with other sign:", sp.simplify(lhs*K**2/2 + rhs))
