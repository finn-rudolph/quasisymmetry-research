"""Branch s = 0 (zero strain along the line): first look.  S1|_{s=0}, T11|_{s=0}, the stage-5 linear system."""
import sys, time, pickle
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from phase import *
t0 = time.time()
e = pickle.load(open('swarm/M25/runs/stage6_phase.pkl', 'rb'))
P = Phase(4, 4, 3)
ix = P.ix
def short(f, n=700):
    if f.is_zero(): return '0'
    c, fs = f.factor()
    s = str(c) + ' * ' + ' * '.join(('(%s)^%d' % (str(g), e) if e > 1 else '(%s)' % str(g)) if len(str(g)) < n else '[%d terms]^%d' % (len(g), e) for g, e in fs)
    return s
def at_s0(f):
    return P.ctx.from_dict({m: c for m, c in f.to_dict().items() if m[ix['s0']] == 0})
S1 = P.ctx.from_dict(e['S1'])
S10 = at_s0(S1)
print('S1|s=0: terms', len(S10)); print('  =', short(S10, 3000))
for t in ('k2', 'h1', 'g1', 'k1'):
    print('  dS10/d%s = %s' % (t, short(S10.derivative(ix[t]))))
Q = {k: P.ctx.from_dict(v[0]) for k, v in e['polys'].items()}
for nm in ('T11_re', 'T11_im', 'D11_re', 'D11_im'):
    f = at_s0(Q[nm])
    dg = dict(zip(P.names, f.degrees()))
    print(nm, '|s=0: terms', len(f), 'factored:', [(str(q) if len(q) < 6 else '%d terms' % len(q), ee) for q, ee in f.factor()[1]])
    for t in ('k4', 'g3', 'k3', 'h3', 'g2'):
        if dg[t]:
            print('    d/d%s = %s' % (t, short(f.derivative(ix[t]), 300)))
