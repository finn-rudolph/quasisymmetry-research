"""M136: test substitutions of the constants that may lower degrees (top-rung polynomials from build_l5.py --dump).
lFF -> L - omF^2 (ImQQ3 contains lFF only in lFF + omF^2)."""
import pickle, sys
from flint import nmod_mpoly_ctx
dd = pickle.load(open(sys.argv[1], 'rb'))
names = dd['names']; p = dd['p']
ctx = nmod_mpoly_ctx.get(names, modulus=p)
G = ctx.gens(); ix = {n: i for i, n in enumerate(names)}
subs = {
    'lFF->L-omF^2': {'lFF': G[ix['lFF']] - G[ix['omF']] ** 2},
}
for nm, sd in subs.items():
    args = [sd.get(n, G[i]) for i, n in enumerate(names)]
    print('==', nm)
    for kind in ('N', 'W'):
        for k, f in sorted(dd[kind].items()):
            F = ctx.from_dict(f)
            H = F.compose(*args, ctx=ctx)
            dF = [F.degrees()[i] for i in range(len(names))]
            dH = [H.degrees()[i] for i in range(len(names))]
            print('%s%d: terms %d -> %d; total deg %d -> %d; per var %s -> %s' % (kind, k, len(F), len(H), F.total_degree(), H.total_degree(), dF, dH))
