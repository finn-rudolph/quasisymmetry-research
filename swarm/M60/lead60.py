"""M60: DRL leading monomials of a core (msolve's order: variables as listed, first largest) and the share of the
top-degree component that is free of unknowns.  usage: lead60.py CORE.pkl [order of names, comma-separated]"""
import sys, pickle
from flint import nmod_mpoly_ctx
D = pickle.load(open(sys.argv[1], 'rb'))
names = D['names']; pars = D['params']
order = sys.argv[2].split(',') if len(sys.argv) > 2 else names
perm = [names.index(n) for n in order]
C = nmod_mpoly_ctx.get(order, D['p'], 'degrevlex')
pi = [order.index(q) for q in pars]
for k, d in enumerate(D['polys']):
    f = C.from_dict({tuple(m[i] for i in perm): c for m, c in d.items()})
    lm = f.monoms()[0]
    td = sum(lm)
    top = [m for m in f.monoms() if sum(m) == td]
    pure = sum(1 for m in top if all(m[i] == 0 for i in range(len(order)) if i not in pi))
    xd = [sum(m[i] for i in range(len(order)) if i not in pi) for m in top]
    print('%2d tdeg %2d LM %s  top terms %d, unknown-free %d, unknown-degree in top: %d..%d' % (
        k, td, '*'.join('%s^%d' % (order[i], e) for i, e in enumerate(lm) if e), len(top), pure, min(xd), max(xd)))
