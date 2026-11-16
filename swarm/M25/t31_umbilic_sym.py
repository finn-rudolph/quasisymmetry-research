"""Umbilic line (all h_j = 0): the level-1 and level-3 equations symbolically over Q.
Prints S1|h=0, CA|h=0, and the structure of T11, D11 at h = 0."""
import pickle, sys
from flint import fmpq_mpoly_ctx, Ordering
from phase import *
e = pickle.load(open('swarm/M25/runs/stage6_phase.pkl', 'rb'))
d = pickle.load(open('swarm/M25/runs/stage5_conditions.pkl', 'rb'))
P = Phase(4, 4, 3)
ix = P.ix
hidx = [ix['h%d' % j] for j in range(5)]
def at_h0(dct):
    return P.ctx.from_dict({m: c for m, c in dct.items() if all(m[i] == 0 for i in hidx)})
def short(f, n=1500):
    if f.is_zero(): return '0'
    c, fs = f.factor()
    return str(c) + ' * ' + ' * '.join(('(%s)^%d' % (str(g), e_) if e_ > 1 else '(%s)' % str(g)) if len(str(g)) < n else '[%d terms]^%d' % (len(g), e_) for g, e_ in fs)
S1 = at_h0(e['S1']); CA = at_h0(d['CA'])
print('S1|h=0 (%d terms) = %s' % (len(S1), short(S1, 3000)))
print('CA|h=0: %d terms; factors: %s' % (len(CA), [(str(q) if len(q) < 5 else '%d terms' % len(q), e_) for q, e_ in CA.factor()[1]]))
CAc = [q for q, e_ in CA.factor()[1] if len(q) > 5][0]
for t in ('k3', 'g2'):
    print('   dCA/d%s = %s' % (t, short(CAc.derivative(ix[t]), 400)))
Q = {k: at_h0(v[0]) for k, v in e['polys'].items()}
for nm in ('T11_re', 'T11_im', 'D11_re', 'D11_im'):
    f = Q[nm]
    fs = f.factor()[1]
    core = [q for q, e_ in fs if len(q) > 5]
    print('%s|h=0: %d terms; factors %s' % (nm, len(f), [(str(q) if len(q) < 5 else '%d terms' % len(q), e_) for q, e_ in fs]))
    for q in core:
        dg = dict(zip(P.names, q.degrees()))
        print('    core degrees', {n: dg[n] for n in P.names if dg[n]})
        for t in ('k4', 'g3', 'k3', 'g2'):
            if dg[t]:
                print('    d/d%s = %s' % (t, short(q.derivative(ix[t]), 300)))
pickle.dump({'names': P.names, 'S1': S1.to_dict(), 'CA': CAc.to_dict(), 'T11_re': Q['T11_re'].to_dict(), 'T11_im': Q['T11_im'].to_dict(),
             'D11_re': Q['D11_re'].to_dict(), 'D11_im': Q['D11_im'].to_dict()}, open('swarm/M25/runs/umbilic_sym.pkl', 'wb'))
