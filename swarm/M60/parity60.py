"""M60: use the sign symmetry (K55) on a plane core whose involution is  u -> -u  plus  x -> -x  for the listed odd
unknowns (in the chart s0 = 1 of chart60.py with physical weights: u = k0, odd = s1v, nr3, ni2).
Check: every polynomial has a definite parity.  Reduction: x_odd = u * y_odd, divide by the u-content, then every
u-exponent is even and u^2 -> U.  The map (u, y) -> (U = u^2, y) is onto {U != 0} over the algebraic closure and
x_odd = u y is a bijection for u != 0, so the reduced system with guard U has a solution iff the original has one
with u != 0.  usage: parity60.py CORE.pkl OUT.pkl u "s1v,nr3,ni2" """
import sys, pickle
D = pickle.load(open(sys.argv[1], 'rb')); out = sys.argv[2]; uu = sys.argv[3]; odd = sys.argv[4].split(',')
names = D['names']; iu = names.index(uu); io = [names.index(v) for v in odd]
polys = []
for k, P in enumerate(D['polys']):
    par = {(m[iu] + sum(m[i] for i in io)) % 2 for m in P}
    assert len(par) == 1, 'polynomial %d has no definite parity' % k
    Q = {}
    for m, c in P.items():
        e = list(m)
        e[iu] += sum(m[i] for i in io)          # x_odd = u * y_odd
        Q[tuple(e)] = c
    mn = min(m[iu] for m in Q)
    Q2 = {}
    for m, c in Q.items():
        e = list(m); e[iu] -= mn
        assert e[iu] % 2 == 0, 'odd u-exponent after the substitution (poly %d)' % k
        e[iu] //= 2
        Q2[tuple(e)] = c
    polys.append(Q2)
meta = dict(D['meta']); meta['parity'] = 'u=%s odd=%s; u^2 -> u' % (uu, odd)
o = dict(D); o.update(polys=polys, meta=meta)
pickle.dump(o, open(out, 'wb'))
print('parity reduction: %d polys; tdeg max %d sum %d (was max %d sum %d)' % (
    len(polys), max(max(sum(m) for m in P) for P in polys), sum(max(sum(m) for m in P) for P in polys),
    max(max(sum(m) for m in P) for P in D['polys']), sum(max(sum(m) for m in P) for P in D['polys'])))
