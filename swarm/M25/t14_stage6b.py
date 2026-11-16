"""Stage 6 in real variables: coefficients of the stage-6 jets (a3, g3, k4) in T11 and D11 (factorised)."""
import sys, time, pickle
from flint import fmpq_mpoly_ctx, Ordering
d = pickle.load(open('swarm/M25/runs/stage6_real.pkl', 'rb'))
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
P = {k: ctx.from_dict(v) for k, v in d['polys'].items()}
ix = {n: i for i, n in enumerate(names)}
def short(f, n=900):
    if f.is_zero(): return '0'
    c, fs = f.factor()
    s = str(c) + ' * ' + ' * '.join('(%s)^%d' % (str(g), e) if e > 1 else '(%s)' % str(g) for g, e in fs)
    return s if len(s) <= n else s[:n] + ' ... [%d terms, %d factors]' % (len(f), len(fs))
for nm in ('T11_re', 'T11_im', 'D11_re', 'D11_im'):
    f = P[nm]
    print('==', nm, len(f))
    for t in ('k4', 'a3', 'g3'):
        print('   d/d%s = %s' % (t, short(f.derivative(ix[t]))))
