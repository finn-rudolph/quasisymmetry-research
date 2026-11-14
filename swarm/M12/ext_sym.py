"""Symbolic Ricci numerators of the class-(c) normal form WITHOUT background relations (no 'bgrel'), and their
linearisation in all unknowns.

Normal form (P1 R1, R24): adapted coordinates (psi, s, t), u = d_s, B = d_t, unit Jacobian;
inverse metric = Gram matrix of (grad psi, grad s, grad t):
  g^{pp} = E, g^{ps} = F, g^{ss} = (b + F^2)/E, g^{ta} = -(W g^{pa} + C g^{sa})/b, g^{tt} = (1 + beta.beta/b)/b
with E, F, W general functions of (psi, s, t), b = b(psi, t), C = C(psi, s).  (In class (c): W = w(psi,t) +
Lambda(psi,s), W_t = b_psi + p'(psi); these relations are NOT used here, so the output is valid at any jet.)
Output ext_sym.pkl:
  'num'  : the six numerators (pp, ps, pt, ss, st, tt) as polynomials in jet symbols,
  'den'  : their denominators (factored),
  'lin'  : dict (eq, jet name) -> d num / d jet, for jets of E, F (order <= 2 in p,s,t), W (order <= 2 in p,s only:
           the variation dW = dLambda(psi,s) has no t-derivatives) and C (order <= 2 in p, s),
  'syms' : all jet symbol names occurring.
"""
import pickle, itertools, time
import sympy as sp

psi, s, t = sp.symbols('psi s t')
X = (psi, s, t)
short = {psi: 'p', s: 's', t: 't'}
E = sp.Function('E')(psi, s, t); F = sp.Function('F')(psi, s, t)
b = sp.Function('b')(psi, t); W = sp.Function('W')(psi, s, t); C = sp.Function('C')(psi, s)
t0 = time.time()
H = (b + F**2) / E
gi = sp.zeros(3, 3)
gi[0, 0] = E; gi[0, 1] = gi[1, 0] = F; gi[1, 1] = H
gi[0, 2] = gi[2, 0] = -(W * E + C * F) / b
gi[1, 2] = gi[2, 1] = -(W * F + C * H) / b
gi[2, 2] = (1 + (W**2 * E + 2 * W * C * F + C**2 * H) / b) / b
gi = gi.applyfunc(sp.cancel)
assert sp.cancel(gi.det() - 1) == 0
g = gi.adjugate().applyfunc(sp.cancel)
assert sp.cancel(g[2, 2] - b) == 0 and sp.cancel(g[1, 2] - C) == 0 and sp.cancel(g[0, 2] - W) == 0
Gam = [[[0] * 3 for _ in range(3)] for _ in range(3)]
dg = [[[sp.diff(g[i, j], X[k]) for k in range(3)] for j in range(3)] for i in range(3)]
for k in range(3):
    for i in range(3):
        for j in range(i, 3):
            Gam[k][i][j] = Gam[k][j][i] = sp.cancel(sum(gi[k, l] * (dg[l][i][j] + dg[l][j][i] - dg[i][j][l])
                                                        for l in range(3)) / 2)
print('Christoffel done', round(time.time() - t0), 's', flush=True)
rep = {}
for f, name, vs in [(E, 'E', X), (F, 'F', X), (b, 'b', (psi, t)), (W, 'W', X), (C, 'C', (psi, s))]:
    for order in (2, 1):
        for combo in itertools.combinations_with_replacement(vs, order):
            rep[sp.Derivative(f, *combo)] = sp.Symbol(name + '_' + ''.join(short[v] for v in combo))
    rep[f] = sp.Symbol(name)
idx = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
J2 = [''] + ['_' + ''.join(short[v] for v in c) for o in (1, 2) for c in itertools.combinations_with_replacement(X, o)]
J2ps = ['', '_p', '_s', '_pp', '_ps', '_ss']
LINJ = [('E' + a) for a in J2] + [('F' + a) for a in J2] + [('W' + a) for a in J2ps] + [('C' + a) for a in J2ps]
nums, dens, lin = [], [], {}
for m, (i, j) in enumerate(idx):
    val = 0
    for k in range(3):
        val += sp.diff(Gam[k][i][j], X[k]) - sp.diff(Gam[k][i][k], X[j])
        for l in range(3):
            val += Gam[k][k][l] * Gam[l][i][j] - Gam[k][j][l] * Gam[l][i][k]
    num, den = sp.fraction(sp.cancel(sp.together(val.doit())))
    num = sp.expand(num).xreplace(rep)
    left = num.atoms(sp.Derivative) | num.atoms(sp.Function)
    assert not left, left
    nums.append(num)
    dens.append(sp.factor(den.xreplace(rep)))
    for jn in LINJ:
        d = sp.expand(sp.diff(num, sp.Symbol(jn)))
        if d != 0:
            lin[(m, jn)] = d
    print('eq', m, 'terms', len(sp.Add.make_args(num)), 'den', dens[-1], round(time.time() - t0), 's', flush=True)
syms = sorted({str(x) for nm in nums for x in nm.free_symbols})
with open('swarm/M12/ext_sym.pkl', 'wb') as fh:
    pickle.dump({'num': nums, 'den': dens, 'lin': lin, 'syms': syms}, fh)
print('saved; symbols:', syms)
