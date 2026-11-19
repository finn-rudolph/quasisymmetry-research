"""M48: look at a stored core: degree vectors, the equations linear in an unknown and the factorisation of the coefficient.
usage: swarm/sw run M48 swarm/M48/look.py <tag> [maxterms for factoring]"""
import pickle, sys
from flint import nmod_mpoly_ctx
tag = sys.argv[1]; cap = int(sys.argv[2]) if len(sys.argv) > 2 else 400
D = pickle.load(open('swarm/M48/cache/%s.out' % tag, 'rb'))
order, pars, p = D['order'], D['pars'], D['p']
C = nmod_mpoly_ctx.get(order, p, ordering='degrevlex')
F = [C.from_dict(d) for d in D['polys']]
print('variables', order, 'parameters', pars, 'p', p)
for i, f in enumerate(F):
    print(i, 'terms', len(f), 'tdeg', f.total_degree(), 'degs', dict(zip(order, f.degrees())))
unk = [n for n in order if n not in pars]
for i, f in enumerate(F):
    for n in unk:
        j = order.index(n)
        if f.degrees()[j] == 1:
            cf = f.derivative(j)
            if len(cf) <= cap:
                c, fs = cf.factor()
                print('eq %d linear in %s: coefficient = %s * %s' % (i, n, c, ' * '.join('(%s)^%d' % (str(q)[:200], e) for q, e in fs)))
            else:
                print('eq %d linear in %s: coefficient has %d terms, degs %s' % (i, n, len(cf), dict(zip(order, cf.degrees()))))
