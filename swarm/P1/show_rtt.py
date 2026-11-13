import pickle
import sympy as sp
psi, s, t = sp.symbols('psi s t')
with open('swarm/P1/ricci_kk.pkl', 'rb') as fh:
    dat = pickle.load(fh)
Ric = dat['Ric']
E = sp.Function('E')(psi, s, t); F = sp.Function('F')(psi, s, t)
b = sp.Function('b')(psi, t); w = sp.Function('w')(psi, t)
C = sp.Function('C')(psi); lam = sp.Function('lam')(psi); pp = sp.Function('pp')(psi)
# short symbols
rep = {}
def sym(f, name):
    for d in [(psi,), (s,), (t,), (psi, psi), (psi, s), (psi, t), (s, s), (s, t), (t, t)]:
        rep[sp.Derivative(f, *d)] = sp.Symbol(name + '_' + ''.join({'psi': 'p', 's': 's', 't': 't'}[str(v)] for v in d))
    rep[f] = sp.Symbol(name)
num, den = sp.fraction(Ric[2, 2])
num = num.subs(sp.Derivative(w, t, t), sp.diff(sp.Derivative(b, psi) + pp, t)).subs(sp.Derivative(w, psi, t), sp.diff(sp.Derivative(b, psi) + pp, psi)).subs(sp.Derivative(w, t), sp.Derivative(b, psi) + pp).doit()
for f, n in [(E, 'E'), (F, 'F'), (b, 'b'), (w, 'w'), (C, 'C'), (lam, 'L'), (pp, 'P')]:
    sym(f, n)
num = sp.expand(num).subs(rep)
num = sp.expand(num)
Es, Et, Ep, Fs, Ft, Fp = sp.symbols('E_s E_t E_p F_s F_t F_p')
print('den', den.subs(rep))
P = sp.Poly(num, Es, Et, Ep, Fs, Ft, Fp)
for mon, co in P.terms():
    print(mon, sp.factor(co))
