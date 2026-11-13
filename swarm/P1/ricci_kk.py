"""Ricci tensor of the quasisymmetric normal-form metric in adapted coordinates (psi, s, t).

u = d_s, B = d_t, unit Jacobian.  Inverse metric (Gram matrix of grad psi, grad s, grad t):
  g^{psi psi} = E, g^{psi s} = F, g^{ss} = H = (b + F^2)/E         (E,F free functions of psi,s,t)
  B^flat = beta = W dpsi + C ds + b dt,  W = w(psi,t) + lam(psi) s,  w_t = b_psi + pp(psi)
  g^{t a} = -(W g^{psi a} + C g^{s a})/b,   g^{tt} = (1 + beta_a beta_b g^{ab}/b)/b
Saves the six Ricci components (lower indices, numerators) to ricci_kk.pkl.
"""
import pickle
import sympy as sp

psi, s, t = sp.symbols('psi s t')
X = (psi, s, t)
E = sp.Function('E')(psi, s, t)
F = sp.Function('F')(psi, s, t)
b = sp.Function('b')(psi, t)
w = sp.Function('w')(psi, t)
C = sp.Function('C')(psi)
lam = sp.Function('lam')(psi)
pp = sp.Function('pp')(psi)

W = w + lam * s
H = (b + F**2) / E
ginv = sp.zeros(3, 3)
ginv[0, 0] = E
ginv[0, 1] = ginv[1, 0] = F
ginv[1, 1] = H
ginv[0, 2] = ginv[2, 0] = -(W * E + C * F) / b
ginv[1, 2] = ginv[2, 1] = -(W * F + C * H) / b
ginv[2, 2] = (1 + (W**2 * E + 2 * W * C * F + C**2 * H) / b) / b
ginv = ginv.applyfunc(sp.cancel)
assert sp.cancel(ginv.det() - 1) == 0
g = ginv.adjugate().applyfunc(sp.cancel)   # det = 1
# check normal form
assert sp.cancel(g[2, 2] - b) == 0 and sp.cancel(g[1, 2] - C) == 0 and sp.cancel(g[0, 2] - W) == 0

wt_rule = {sp.Derivative(w, t): sp.Derivative(b, psi) + pp}


def D(expr, v):
    return sp.diff(expr, v)


Gam = [[[0] * 3 for _ in range(3)] for _ in range(3)]
dg = [[[D(g[i, j], X[k]) for k in range(3)] for j in range(3)] for i in range(3)]
for k in range(3):
    for i in range(3):
        for j in range(i, 3):
            val = sum(ginv[k, l] * (dg[l][i][j] + dg[l][j][i] - dg[i][j][l]) for l in range(3)) / 2
            val = sp.cancel(val)
            Gam[k][i][j] = Gam[k][j][i] = val

Ric = sp.zeros(3, 3)
for i in range(3):
    for j in range(i, 3):
        val = 0
        for k in range(3):
            val += D(Gam[k][i][j], X[k]) - D(Gam[k][i][k], X[j])
            for l in range(3):
                val += Gam[k][k][l] * Gam[l][i][j] - Gam[k][j][l] * Gam[l][i][k]
        val = sp.cancel(sp.together(val.doit()))
        Ric[i, j] = Ric[j, i] = val
        num, den = sp.fraction(val)
        print('Ric', i, j, 'terms in numerator:', len(sp.Add.make_args(sp.expand(num))), 'den:', sp.factor(den))

with open('swarm/P1/ricci_kk.pkl', 'wb') as fh:
    pickle.dump({'Ric': Ric, 'g': g, 'ginv': ginv}, fh)
print('saved')
