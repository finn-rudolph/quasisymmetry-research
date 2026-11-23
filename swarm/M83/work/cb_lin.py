# Last updated 2026-11-23 18:55 by M83 (Claude Fable 5.2)
"""M83: linear and quadratic initial parts of the rows along C_b (from the pickle of cb_order.py).
Prints the linear parts (coefficients of u, v, tau as polynomials in t, a3, n3) of the rows of order 1 and their rank.
usage: cb_lin.py PKL [t a3 n3]"""
import sys, pickle, random
from flint import nmod_mpoly_ctx, Ordering, nmod_mat
d = pickle.load(open(sys.argv[1], 'rb')); P = d['P']
names = ['t', 'tau', 'u', 'a3', 'v', 'n3']
ctx = nmod_mpoly_ctx.get(names, P, Ordering.degrevlex)
rows = [(lab, D, {k: ctx.from_dict(f) for k, f in parts.items()}) for lab, D, parts in d['rows']]
lin = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
z = ctx.from_dict({})
for lab, D, parts in rows:
    L = [parts.get(k, z) for k in lin]
    if all(f.is_zero() for f in L): continue
    c = [f.factor() for f in L]
    def show(f):
        if f.is_zero(): return '0'
        cc, fac = f.factor()
        s = ' * '.join('(%s)^%d' % (str(g) if len(str(g)) < 120 else '<%d terms, degs %s>' % (len(g), list(g.degrees())), m) for g, m in fac)
        return '%d * %s' % (cc, s) if s else str(cc)
    print(lab, 'D=%d' % D, '| u:', show(L[0]), '| v:', show(L[1]), '| tau:', show(L[2]))
def lmat(tv, av, nv):
    M = [[int(parts.get(k, z)(tv, 0, 0, av, 0, nv)) for k in lin] for lab, D, parts in rows]
    return nmod_mat(len(M), 3, [x for r in M for x in r], P)
random.seed(7)
print('rank of the linear parts at random (t, a3, n3):', [lmat(random.randrange(P), random.randrange(P), random.randrange(P)).rank() for _ in range(8)])
if len(sys.argv) > 2:
    tv, av, nv = [int(x) % P for x in sys.argv[2:5]]
    print('rank at (t, a3, n3) = (%d, %d, %d):' % (tv, av, nv), lmat(tv, av, nv).rank())
