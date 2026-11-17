import sys, os, pickle
sys.path.insert(0, 'swarm/M31')
from slp import parse_poly
from flint import fmpq_mpoly_ctx, Ordering
names = ['a2v', 'nr3', 's1v', 'h0']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
ix = {n: i for i, n in enumerate(names)}
P = [parse_poly(s, ctx, ix) for s in pickle.load(open('swarm/M31/runs/tmp_D2.pkl', 'rb'))]
a2, n, s1, h = ctx.gens()
E1, E2, E3 = P
E4 = E2 - E3 + 36 * h**2 * s1 * E1
print('E4 =', E4.factor())
def coef(f, v, k):
    iv = ix[v]
    return ctx.from_dict({tuple(m[:iv] + (0,) + m[iv + 1:]): c for m, c in f.to_dict().items() if m[iv] == k})
for nm, E in (('E1', E1), ('E2', E2)):
    for k in (2, 1, 0):
        c = coef(E, 'a2v', k)
        print(nm, 'a2^%d coefficient:' % k, c.factor() if len(c) < 12 else '%d terms' % len(c))
