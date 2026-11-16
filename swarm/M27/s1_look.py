"""Zero-strain branch: structure of M25's level-3 polynomials at s0 = 0 (exact over Q)."""
import pickle, sys
sys.path.insert(1, 'swarm/M25')
from flint import fmpq_mpoly_ctx, Ordering
from phase import *
d = pickle.load(open('swarm/M25/runs/stage6_phase.pkl', 'rb'))
P = Phase(4, 4, 3)
assert P.names == d['names']
ix = P.ix
print(P.names)
def short(f, n=300):
    if f.is_zero(): return '0'
    c, fs = f.factor()
    return str(c) + ' * ' + ' * '.join(('(%s)^%d' % (str(g), e)) if len(str(g)) < n else '[%d terms]^%d' % (len(g), e) for g, e in fs)
Q = {k: P.ctx.from_dict(v[0]) for k, v in d['polys'].items()}
print({k: (len(Q[k]), d['polys'][k][1], d['polys'][k][2]) for k in Q})
si = ix['s0']
def at_s0(f):
    return P.ctx.from_dict({m: c for m, c in f.to_dict().items() if m[si] == 0})
for nm in ('T11_re', 'T11_im', 'D11_re', 'D11_im'):
    f = Q[nm]; f0 = at_s0(f)
    dg = dict(zip(P.names, f0.degrees()))
    print(nm, 'terms', len(f), ' at s=0:', len(f0), 'degrees', {n: dg[n] for n in P.names if dg[n]})
    for t in ('k4', 'h4', 'g3', 'k3', 'h3', 'g2'):
        cf = f0.derivative(ix[t])
        if not cf.is_zero():
            print('    at s=0: d/d%s = %s' % (t, short(cf)))
        cf = f.derivative(ix[t])
        if t in ('k4', 'g3'):
            print('    general: d/d%s = %s' % (t, short(cf)))
