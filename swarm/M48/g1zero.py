"""M48: the core at g1 = 0: factor the specialised polynomials (structure of the g1 = 0 component). usage: g1zero.py <tag> [var=value ...]"""
import pickle, sys
from flint import nmod_mpoly_ctx
tag = sys.argv[1]
D = pickle.load(open('swarm/M48/cache/%s.out' % tag, 'rb'))
p, order = D['p'], list(D['order'])
C = nmod_mpoly_ctx.get(order, p, ordering='degrevlex')
F = [C.from_dict(d) for d in D['polys']]
g = list(C.gens())
sub = list(g); sub[order.index('g1')] = C.constant(0)
for a in sys.argv[2:]:
    k, v = a.split('='); sub[order.index(k)] = C.constant(int(v) % p)
G = []
for f in F:
    f0 = f.compose(*sub)
    if f0: G.append(f0)
G.sort(key=len)
for f0 in G[:int(8)]:
    c, fs = f0.factor()
    print(len(f0), 'terms, deg', f0.total_degree(), '=', ' * '.join('(%s)^%d' % (str(q)[:160], e) for q, e in fs))
