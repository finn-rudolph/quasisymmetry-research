"""(AX)(i) on the plane h0 = 0, stage 9, (g0, s0) symbolic: low relations in (a2, nr2, ni2) after removing nr3."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from slp import parse_poly
from flint import fmpq_mpoly_ctx, Ordering
names = None; conds = []
for line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs', 'i_h0_L9_elimA.txt')):
    if line.startswith('NAMES '):
        names = line[6:].strip().split(',')
        ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex); ix = {n: i for i, n in enumerate(names)}
    elif line.startswith('COND '):
        _, st, ps = line.split(' ', 2)
        conds.append((int(st), parse_poly(ps.strip(), ctx, ix)))
gen = dict(zip(names, ctx.gens()))
def coef(f, v, k):
    iv = ix[v]
    return ctx.from_dict({tuple(m[:iv] + (0,) + m[iv + 1:]): c for m, c in f.to_dict().items() if m[iv] == k})
core = ('a2v', 'nr2', 'ni2', 'nr3')
small = [(st, f) for st, f in conds if all(d == 0 or n in core + ('g0', 's0') for n, d in zip(names, f.degrees()))]
print('conditions in (a2, nr2, ni2, nr3) only: (stage, terms)', [(st, len(f)) for st, f in small])
c7 = [f for st, f in small if st == 7][0]; c8 = [f for st, f in small if st == 8][0]
print('C7: nr3-coefficient', coef(c7, 'nr3', 1).factor(), '\nC8: nr3-coefficient', coef(c8, 'nr3', 1).factor())
K1 = c8 - gen['nr2'] * c7
print('K1 = C8 - nr2 C7: %d terms; factorisation: ' % len(K1))
c, fa = K1.factor()
for q, e in fa:
    print('   (%s)^%d' % (q if len(q) <= 40 else '<%d terms, degrees %s>' % (len(q), {n: d for n, d in zip(names, q.degrees()) if d}), e))
r7 = coef(c7, 'nr3', 0)
print('R7 = C7 at nr3 = 0: %d terms, degrees %s' % (len(r7), {n: d for n, d in zip(names, r7.degrees()) if d}))
for v in ('a2v', 'ni2'):
    for k in range(r7.degrees()[ix[v]], -1, -1):
        cc = coef(r7, v, k)
        print('   R7 coefficient of %s^%d: %s' % (v, k, cc.factor() if len(cc) <= 14 else '<%d terms>' % len(cc)))
