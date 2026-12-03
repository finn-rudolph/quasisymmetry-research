"""M136: does lFF, lGG enter only through Lam = lFF + omF^2 + gam^2 lGG (the combination in J' at Fix)?
Substitute lFF = Lam - omF^2 - gam^2 lGG (Lam stored in the lFF slot) and print degrees in lGG and totals."""
import pickle, sys
from flint import nmod_mpoly_ctx
dd = pickle.load(open(sys.argv[1], 'rb'))
names = dd['names']; p = dd['p']
ctx = nmod_mpoly_ctx.get(names, modulus=p)
G = ctx.gens(); ix = {n: i for i, n in enumerate(names)}
for al in (1, p - 1):
    sub = list(G); sub[ix['lFF']] = G[ix['lFF']] - G[ix['omF']] ** 2 - al * G[ix['gam']] ** 2 * G[ix['lGG']]
    print('== alpha', al if al == 1 else -1)
    for kind in ('N', 'W'):
        for k, f in sorted(dd[kind].items())[:4]:
            F = ctx.from_dict(f); H = F.compose(*sub, ctx=ctx)
            print('%s%d: terms %d -> %d, tdeg %d -> %d, deg lGG %d -> %d, deg lFF/Lam %d -> %d' % (
                kind, k, len(F), len(H), F.total_degree(), H.total_degree(), F.degrees()[ix['lGG']], H.degrees()[ix['lGG']],
                F.degrees()[ix['lFF']], H.degrees()[ix['lFF']]))
