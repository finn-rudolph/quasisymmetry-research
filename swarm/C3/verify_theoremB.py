"""Symbolic verification of the steps of Theorem B (swarm/C3/theorem_closed_line_symmetric.md).

(i)   Linearised LIE with beta = w/kappa, alpha = w s + alpha0(T), gamma = kappa h  <=>  h_s, h_T formulas.
(ii)  With G = kappa^2/2 + 2 y^2 + 2 x^2 (x = kappa_s/kappa, y = tau - Omega/2, Da Rios flow):
      G_T = D_s[W] + (multiple of G_s),   W = -2 G y - 4 y (x^2 + y^2) + 4 (y x_s - x y_s).
      Hence on G = c(T):  c'(T) = D_s W, and c' = 0 for closed lines.
(iii) On G = c with c' = 0:  v := 2 y + y_s/x and n := x_s + x^2 - y^2 + kappa^2/2 + v y are constant in s,
      and kappa_T = -v kappa_s, y_T = -v y_s (travelling wave).
All identities are exact (sympy, abstract functions or jets).
"""
import pickle
import sympy as sp

s, T = sp.symbols('s T')
d = sp.diff

# ---------- (i)
K = sp.Function('kappa')(s, T)
tau = sp.Function('tau')(s, T)
h = sp.Function('h')(s, T)
w = sp.Function('w')(T)
al0 = sp.Function('alpha0')(T)
al, be, ga = w*s + al0, w/K, K*h
KT = -2*d(K, s)*tau - K*d(tau, s)
tauT = d(d(K, s, 2)/K - tau**2 + K**2/2, s)
e1 = d(al, T) - (-2*K*tau*be - K*d(ga, s) + d(K, s)*ga)
e2 = d(be, T) - (-d(ga, s, 2) - 2*tau*d(be, s) - d(tau, s)*be + d(K, s, 2)/K*ga)
e3 = d(ga, T) - (d(be, s, 2) + K**2*be - d(K, s, 2)/K*be - 2*tau*d(ga, s) - d(tau, s)*ga)
hs_f = -(d(w, T)*s + d(al0, T) + 2*w*tau)/K**2
hT_f = -2*tau*hs_f + w*(1 - 2*d(K, s, 2)/K**3 + 2*d(K, s)**2/K**4)
sub_T = {d(K, T): KT, d(tau, T): tauT}
r1 = sp.simplify(e1 - (-(K**2))*(d(h, s) - hs_f))
print("(i) e1 == -kappa^2 (h_s - hs_formula):", r1 == 0)
# e2 must follow from d_s of e1; e3 gives h_T
e3s = e3.subs(sub_T).doit()
sol_hT = sp.solve(sp.Eq(e3s, 0), d(h, T))[0]
r3 = sp.simplify((sol_hT - hT_f).subs(d(h, s), hs_f).doit())
print("(i) e3 => h_T == hT_formula (on h_s = hs_formula):", r3 == 0)
e2s = e2.subs(sub_T).doit()
e2s = e2s.subs(d(h, s, 2), d(hs_f, s)).subs(d(h, s), hs_f).doit()
print("(i) e2 identically satisfied on h_s = hs_formula:", sp.simplify(e2s) == 0)

# ---------- (ii)
y = sp.Function('y')(s, T)
x = d(K, s)/K
G = K**2/2 + 2*y**2 + 2*x**2
subT2 = {d(K, T): -2*d(K, s)*y - K*d(y, s), d(y, T): d(d(K, s, 2)/K - y**2 + K**2/2, s)}
GT = d(G, T)
# mixed derivative kappa_sT appears: replace by d_s of the evolution
GT = GT.subs(d(K, s, T), d(subT2[d(K, T)], s)).subs(subT2).doit()
W = -2*G*y - 4*y*(x**2 + y**2) + 4*(y*d(x, s) - x*d(y, s))
rem = sp.simplify(GT - d(W, s))
Gs = d(G, s)
ratio = sp.simplify(rem/Gs)
print("(ii) (G_T - D_s W)/G_s =", ratio)

# ---------- (iii) jets
dat = pickle.load(open('swarm/C3/leaf_prolong.pkl', 'rb'))
x0, x1, yy, c, c1 = sp.symbols('x0 x1 y c c1')
X2 = dat['X2'].subs(c1, 0)
E = 2*c - 4*x0**2 - 4*yy**2
Ys = (x0*(x0**2 + yy**2 - c/2) - x0*x1)/yy

def Ds(f):
    return sp.diff(f, yy)*Ys + sp.diff(f, x0)*x1 + sp.diff(f, x1)*X2

v = 2*yy + Ys/x0
n = x1 + x0**2 - yy**2 + E/2 + v*yy
print("(iii) D_s v =", sp.simplify(Ds(v)), "  D_s n =", sp.simplify(Ds(n)))
lnkT = -2*x0*yy - Ys
YT = Ds(x1 + x0**2 - yy**2 + E/2)
print("(iii) (ln kappa)_T + v x =", sp.simplify(lnkT + v*x0), "  y_T + v y_s =", sp.simplify(YT + v*Ys))
print("(iii) n - c/2 =", sp.simplify(n - c/2))
