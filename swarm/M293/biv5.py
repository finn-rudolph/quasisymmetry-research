"""M293. Fifth stage: do the cores T*, U5*, U6* (biv4) have a common zero in (P, g)?
Cores: the largest irreducible factor of each.  r1 = Res_P(T*, U5*), r2 = Res_P(T*, U6*), h = gcd(r1, r2) in Q[g].
A common zero (P, g) of the cores has h(g) = 0."""
import json, sys, time
from flint import fmpq_mpoly_ctx, fmpq, fmpq_mpoly, Ordering, fmpq_poly, fmpz_poly
names = ['R', 'W', 'y', 'A', 'P', 'g']
ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
base = sys.argv[1]
d = json.load(open(base))
t0 = time.time()
core = {}
small = {}
for k in ('T', 'U5', 'U6'):
    f = fmpq_mpoly(d[k], ctx)
    c, facs = f.factor()
    facs = sorted(facs, key=lambda qm: -len(qm[0]))
    core[k] = facs[0][0]
    for q, m in facs[1:]:
        small[str(q)] = len(q)
    print(k, 'core', len(core[k]), {n: int(x) for n, x in zip(names, core[k].degrees()) if x}, 'other factors', [(len(q), int(m)) for q, m in facs[1:]], flush=True)
json.dump({k: str(v) for k, v in core.items()} | {'small': list(small)}, open(base.replace('biv4', 'biv5'), 'w'))
def uni(f):
    """polynomial in g only -> fmpq_poly"""
    co = {}
    for m, c in f.to_dict().items():
        assert all(int(x) == 0 for x in m[:5])
        co[int(m[5])] = c
    return fmpq_poly([co.get(i, 0) for i in range(max(co) + 1)])
res = {}
for a, b in (('T', 'U5'), ('T', 'U6')):
    r = core[a].resultant(core[b], 'P')
    res[a + b] = uni(r)
    print('Res_P(%s*, %s*): degree in g' % (a, b), res[a + b].degree(), '%.0f s' % (time.time() - t0), flush=True)
h = res['TU5'].gcd(res['TU6'])
print('gcd degree', h.degree(), '%.0f s' % (time.time() - t0), flush=True)
if h.degree() > 0:
    num = fmpz_poly([int(c*h.denom()) for c in h.coeffs()]) if hasattr(h, 'denom') else None
    fac = h.factor()
    print('gcd factors:', [(str(q) if q.degree() <= 6 else 'degree %d' % q.degree(), int(m)) for q, m in fac[1]], flush=True)
    json.dump({'h': str(h)}, open(base.replace('biv4', 'biv5h'), 'w'))
