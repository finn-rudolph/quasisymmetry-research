"""Look at the umbilic level-1/level-3 equations (M25's pickles, exact over Q)."""
import pickle, sys, os
sys.path.insert(1, 'swarm/M25')
from flint import fmpq_mpoly_ctx, Ordering
d = pickle.load(open('swarm/M25/runs/umbilic_sym.pkl', 'rb'))
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
ix = {n: i for i, n in enumerate(names)}
P = {k: ctx.from_dict(v) for k, v in d.items() if k != 'names'}
print('names', names)
for k, f in P.items():
    dg = dict(zip(names, f.degrees()))
    print(k, len(f), 'terms; degrees', {n: dg[n] for n in names if dg[n]})
print('S1|h=0 =', P['S1'])
def show(f, n=1200):
    c, fs = f.factor()
    return str(c) + ' * ' + ' * '.join(('(%s)^%d' % (str(g), e) if len(str(g)) < n else '[%d terms]^%d' % (len(g), e)) for g, e in fs)
for nm in ('T11_re', 'T11_im', 'D11_re', 'D11_im'):
    f = P[nm]
    for t in ('k4', 'g3', 'k3', 'g2'):
        cf = f.derivative(ix[t])
        if not cf.is_zero():
            print(nm, 'd/d' + t, '=', show(cf, 500))
