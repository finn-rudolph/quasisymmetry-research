"""Strain system on a slice.  tau1 (no chi-derivative), Codazzi K1, K2 = mixed Einstein components G^chi_psi, G^chi_t
   (linear in the strain), Gauss = G^{chi chi}.  CC1 := d_chi tau1.  Result: modulo Codazzi and div(Codazzi), CC1 is
   an ALGEBRAIC linear relation in the strain (a, b) = (p_chi, mu_chi)."""
import sympy as sp, pickle, time
from dp import *
t0 = time.time()
d = pickle.load(open('swarm/M20/runs/nf_split.pkl', 'rb'))
e = pickle.load(open('swarm/M20/runs/nf_eqs.pkl', 'rb'))
g, Gup = e['g'], e['Gup']
tau1 = sp.expand(sp.fraction(sp.together(d['Rpp_r']))[0])
mixed = [sp.together(sum(Gup[1, k]*g[k, i] for k in range(3))) for i in (0, 2)]
K = []
for m_ in mixed:
    n_, de_ = sp.fraction(sp.factor(m_)); K.append(sp.expand(n_)); print('Codazzi numerator terms', len(sp.expand(n_).args), 'den', de_)
Ga = d['Gcc']
a, b = P(0,1,0), M(0,1,0)
S2 = [P(2,1,0), P(1,1,1), P(0,1,2), M(2,1,0), M(1,1,1), M(0,1,2)]
S1 = [P(1,1,0), P(0,1,1), M(1,1,0), M(0,1,1)]
allS = S2 + S1 + [a, b]
for i, k_ in enumerate(K):
    print('K%d total degree in strain jets:' % (i+1), sp.Poly(k_, *allS).total_degree(), 'first-order jets:', [s for s in S1 if k_.has(s)])
CC1 = sp.expand(D(tau1, 1))
eqs2 = [sp.expand(D(K[0], 0)), sp.expand(D(K[0], 2)), sp.expand(D(K[1], 0)), sp.expand(D(K[1], 2))]
A = sp.Matrix([[sp.factor(q.coeff(s)) for s in S2] for q in eqs2])
cvec = sp.Matrix([[sp.factor(CC1.coeff(s)) for s in S2]])
lam = sp.symbols('l0:4')
sol = sp.solve(list(sp.Matrix([lam])*A - cvec), lam, dict=True)
lamv = [sp.factor(sol[0].get(l, 0)) for l in lam]
print('multipliers of (D_psi K1, D_t K1, D_psi K2, D_t K2):', lamv)
R1 = sp.together(CC1 - sum(l*q for l, q in zip(lamv, eqs2)))
num1, den1 = sp.fraction(R1); num1 = sp.expand(num1)
print('after removing 2nd order: terms', len(num1.args), 'den', sp.factor(den1), '; 2nd-order left:', [s for s in S2 if num1.has(s)],
      '; degree in strain jets', sp.Poly(num1, *allS).total_degree())
B1 = sp.Matrix([[sp.factor(q.coeff(s)) for s in S1] for q in K])
c1 = sp.Matrix([[sp.factor(num1.coeff(s)) for s in S1]])
nu = sp.symbols('n0:2')
sol1 = sp.solve(list(sp.Matrix([nu])*B1 - c1), nu, dict=True)
print('first-order part in the row space of Codazzi:', bool(sol1))
nuv = [sp.factor(sol1[0][n]) for n in nu]
print('multipliers of (K1, K2):', nuv)
R0 = sp.together(num1 - sum(n*q for n, q in zip(nuv, K)))
num0, den0 = sp.fraction(R0); num0 = sp.expand(num0)
print('algebraic relation L1: terms', len(num0.args), 'den', sp.factor(den0), '; strain jets of order>=1 left:', [s for s in S1 + S2 if num0.has(s)])
pol = sp.Poly(num0, a, b)
print('monomials in (a,b):', pol.monoms())
ca, cb, c0 = pol.coeff_monomial(a), pol.coeff_monomial(b), pol.coeff_monomial(1)
print('coefficient of a: terms', len(sp.expand(ca).args), '; of b:', len(sp.expand(cb).args), '; free term:', len(sp.expand(c0).args))
print('coeff a factored:', sp.factor(ca)); print('coeff b factored:', sp.factor(cb))
pickle.dump({'tau1': tau1, 'CC1': CC1, 'K': K, 'Gauss': Ga, 'L1': num0, 'L1_den': den0, 'lam': lamv, 'nu': nuv,
             'den1': den1}, open('swarm/M20/runs/strain_sys.pkl', 'wb'))
print('time', time.time() - t0)
