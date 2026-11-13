"""J.B = 0 quasisymmetric class in filament form (derivation in NOTES.md, section 'J.B = 0 leaf').
Coordinates (l, s, p): x_l = t (arclength), x_s = u = -J = f kappa bn with f = f(l, p), |B| = b(l, p),
x_p = a t + beta n + gamma bn,  a = A(l,p)/b, A_l = 1/b + b_p,  beta = -1/(b f kappa),  1/f = (b_l A - 1 - b b_p)/b.
Inhomogeneous Da Rios (K = f kappa):
    kappa_s = -2 K_l tau - K tau_l,    tau_s = ((K_ll - K tau^2)/kappa)_l + kappa K_l.
Linearised flow for V = x_p (components alpha, beta, gamma), f_p =: fp:
    alpha_l = kappa beta
    alpha_s = -2 K tau beta - K gamma_l + K_l gamma
    beta_s  = -f gamma_ll - 2 f tau beta_l - f tau_l beta + (K_ll/kappa) gamma
    gamma_s = fp kappa + f beta_ll + K kappa beta - f_l kappa alpha - (K_ll/kappa) beta - 2 f tau gamma_l - f tau_l gamma
This script: (1) checks that with alpha = a(l), beta = -1/(b K), gamma = K h the (n)-equation follows from the
others, (2) computes the leaf constraint h_ls = h_sl and looks for a total-derivative structure.
"""
import sympy as sp

l, s = sp.symbols('l s')
d = sp.diff
kap = sp.Function('kappa')(l, s)
tau = sp.Function('tau')(l, s)
h = sp.Function('h')(l, s)
f = sp.Function('f')(l)
b = sp.Function('b')(l)
a = sp.Function('a')(l)
fp = sp.Function('fp')(l)
K = f*kap
kap_s = -2*d(K, l)*tau - K*d(tau, l)
tau_s = d((d(K, l, 2) - K*tau**2)/kap, l) + kap*d(K, l)
al, be, ga = a, -1/(b*K), K*h
e_t = d(al, s) - (-2*K*tau*be - K*d(ga, l) + d(K, l)*ga)
e_n = d(be, s) - (-f*d(ga, l, 2) - 2*f*tau*d(be, l) - f*d(tau, l)*be + d(K, l, 2)/kap*ga)
e_b = d(ga, s) - (fp*kap + f*d(be, l, 2) + K*kap*be - d(f, l)*kap*al - d(K, l, 2)/kap*be
                  - 2*f*tau*d(ga, l) - f*d(tau, l)*ga)
subs_s = {d(kap, s): kap_s, d(tau, s): tau_s}
hl = sp.solve(e_t, d(h, l))[0]
print("h_l =", sp.simplify(hl))
hs = sp.solve(e_b.subs(subs_s).doit(), d(h, s))[0]
hs = sp.simplify(hs.subs(d(h, l), hl).doit())
print("h_s =", hs)
# (n) equation: needs alpha_l = kappa beta, i.e. a' = -1/(b f); impose and check
en = e_n.subs(subs_s).doit()
en = en.subs(d(h, l, 2), d(hl, l)).subs(d(h, l), hl).doit()
print("(n)-equation residual:", sp.simplify(en))
# leaf constraint
Cc = d(hl, s).subs(subs_s).doit() - d(hs, l)
Cc = sp.simplify(Cc)
print("leaf constraint (h_ls - h_sl), nterms:", len(sp.Add.make_args(sp.expand(Cc))))
import pickle
pickle.dump({'hl': hl, 'hs': hs, 'C': Cc}, open('swarm/C3/jb0_leaf.pkl', 'wb'))
# structure: is C * (something) a total l-derivative when b, f constant (resonant limit)?
Cres = sp.simplify(Cc.subs({f: 1, b: 1, a: 0, fp: 0}).doit())
print("resonant limit:", sp.factor(Cres))
