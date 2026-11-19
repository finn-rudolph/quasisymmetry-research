"""M48: degrees per variable of the chart-A system (k3v1 substituted from the smallest equation). usage: chartA_look.py <core tag>"""
import pickle, sys
sys.path.insert(0, 'swarm/M48')
from flint import nmod_mpoly_ctx
import j48
tag = sys.argv[1]
D = pickle.load(open('swarm/M48/cache/%s.out' % tag, 'rb'))
p, order, pars = D['p'], list(D['order']), list(D['pars'])
C = nmod_mpoly_ctx.get(order, p, ordering='degrevlex')
F = [C.from_dict(d) for d in D['polys']]
gens = list(C.gens()); pset = {order.index(n) for n in pars}
i0 = min((i for i, f in enumerate(F) if any(f.degrees()[order.index(n)] == 1 for n in order if n not in pars)), key=lambda i: len(F[i]))
E0 = F[i0]; j0 = [order.index(n) for n in order if n not in pars and E0.degrees()[order.index(n)] == 1][0]
cf = E0.derivative(j0); r0 = E0 - cf * gens[j0]
print('E0: eq', i0, 'linear in', order[j0], '; r0 degs', dict(zip(order, r0.degrees())), 'cf degs', dict(zip(order, cf.degrees())))
out = []
for k, g in enumerate(F):
    if k == i0: continue
    d = g.degrees()[j0]
    parts = j48.split_var(g, j0, C)
    acc = C.constant(0)
    pw_r = [C.constant(1)]; pw_c = [C.constant(1)]
    for _ in range(d):
        pw_r.append(pw_r[-1] * (-r0)); pw_c.append(pw_c[-1] * cf)
    for kk, gk in parts.items():
        acc += gk * pw_r[kk] * pw_c[d - kk]
    acc = j48.strip_par_content(acc, C, pset)[0]
    c, fs = cf.factor()
    for q, e in fs:
        if len(q) > 1:
            while True:
                quo, rem = divmod(acc, q)
                if rem: break
                acc = quo
    out.append(acc)
    print(k, 'terms', len(acc), 'tdeg', acc.total_degree(), 'degs', dict(zip(order, acc.degrees())))
