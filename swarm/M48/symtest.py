"""M48: test sign symmetries of a stored core: (variables) -> (+-variables); reports which sign patterns map the
equation set onto itself up to scalars.  usage: symtest.py <core tag>
Last updated 2026-11-19 05:02 by M48 (Claude Opus 5.5)"""
import itertools, pickle, sys
from flint import nmod_mpoly_ctx
D = pickle.load(open('swarm/M48/cache/%s.out' % sys.argv[1], 'rb'))
p, order = D['p'], list(D['order'])
C = nmod_mpoly_ctx.get(order, p, ordering='degrevlex')
F = [C.from_dict(d) for d in D['polys']]
F = sorted(F, key=len)[:int(sys.argv[2]) if len(sys.argv) > 2 else 8]
g = list(C.gens())
def monic(f):
    return f * pow(int(f.leading_coefficient()), -1, p)
S = [monic(f) for f in F]
hits = []
for signs in itertools.product([1, -1], repeat=len(order)):
    if signs[0] == -1 and all(x == -1 for x in signs):
        pass
    sub = [gi if e == 1 else -gi for gi, e in zip(g, signs)]
    ok = True
    for f in S:
        f2 = monic(f.compose(*sub))
        if not any(f2 == h for h in S):
            ok = False; break
    if ok:
        hits.append(dict(zip(order, signs)))
print('variables', order, 'equations tested', len(S))
for h in hits:
    print('SYMMETRY', h)
