"""M60: the chart s0 = 1 of a symbolic (AX)(i) core (parameters t,u,v = h0,g0,s0).
Substitution h0 = h0'/k0, g0 = g0'/k0, s0 = 1/k0, x_j = x'_j / k0^(w_j) and multiplication by k0^D (D = max weighted
degree of the polynomial, weights 1 on the parameters and w on the unknowns).  This is a bijection between
{s0 != 0} and {k0 != 0} (inverse k0 = 1/s0, h0' = h0/s0, g0' = g0/s0, x' = x / s0^w), for ANY integer weights w,
so "no solution with h0 g0 s0 != 0" is equivalent to "no solution of the new core with h0' g0' k0 != 0".
With the physical weights (the scaling x -> lambda x: s_j weight j+1, nr_n, ni_n weight n) the k0-exponent of a term
is its weight deficit (the original problem has k0 normalised to 1).
Output parameters: t = h0', u = g0', v = k0 (meta exprs 't','u','v' so that ms60 guards t*u*v).
usage: chart60.py CORE.pkl OUT.pkl ["s1v=2,s2v=3,nr2=2,nr3=3,ni2=2,ni3=3"]"""
import sys, pickle
D = pickle.load(open(sys.argv[1], 'rb')); out = sys.argv[2]
wtxt = sys.argv[3] if len(sys.argv) > 3 else 's1v=2,s2v=3,nr2=2,nr3=3,ni2=2,ni3=3'
names = D['names']
assert D['params'] == ['t', 'u', 'v']
w = dict((a, int(b)) for a, b in (x.split('=') for x in wtxt.split(',')))
it, iu, iv = names.index('t'), names.index('u'), names.index('v')
wv = [0 if n in ('t', 'u', 'v') else w[n] for n in names]
polys = []
for P in D['polys']:
    wd = {m: sum(a * b for a, b in zip(m, wv)) + m[it] + m[iu] + m[iv] for m in P}
    Dm = max(wd.values())
    Q = {}
    for m, c in P.items():
        e = list(m)
        e[iv] = Dm - wd[m]            # k0 exponent; the s0 exponent disappears (s0 = 1)
        Q[tuple(e)] = (Q.get(tuple(e), 0) + c)
    Q = {m: c for m, c in Q.items() if c % D['p']}
    # strip parameter-monomial content
    for i in (it, iu, iv):
        mn = min(m[i] for m in Q)
        if mn:
            Q = {tuple(x - (mn if k == i else 0) for k, x in enumerate(m)): c for m, c in Q.items()}
    polys.append(Q)
meta = dict(D['meta']); meta['exprs'] = ('t', 'u', 'v'); meta['chart'] = 's0=1 chart (t=h0/s0, u=g0/s0, v=k0=1/s0), w=%s' % wtxt
o = dict(D); o.update(polys=polys, guards=[], guard_str=[], meta=meta)
pickle.dump(o, open(out, 'wb'))
print('chart s0=1: %d polys; tdeg max %d sum %d (was max %d sum %d)' % (
    len(polys), max(max(sum(m) for m in P) for P in polys), sum(max(sum(m) for m in P) for P in polys),
    max(max(sum(m) for m in P) for P in D['polys']), sum(max(sum(m) for m in P) for P in D['polys'])))
