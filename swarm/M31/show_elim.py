import sys, pickle
from flint import fmpq_mpoly_ctx, fmpq, Ordering
d = pickle.load(open(sys.argv[1], 'rb'))
mx = int(sys.argv[2]) if len(sys.argv) > 2 else 60
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
def mk(dd):
    return ctx.from_dict({m: fmpq(*[int(t) for t in (c.split('/') + ['1'])[:2]]) for m, c in dd.items()})
for st, dd in d['polys']:
    f = mk(dd)
    fa = f.factor()
    for q, e in fa[1]:
        if len(q) <= mx:
            print('stage %d factor^%d [%d terms]: %s' % (st, e, len(q), q))
        else:
            print('stage %d factor^%d [%d terms] degrees %s' % (st, e, len(q), {n: dg for n, dg in zip(names, q.degrees()) if dg}))
    print()
