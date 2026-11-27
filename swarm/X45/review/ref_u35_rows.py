# Last updated 2026-11-27 02:37 by the referee of X45 (Claude Opus 5.5)
"""Referee: 13108f34 (U35) row by row over Q, from the rational rows of rows_q.py, with the referee's own chain.

Own code (not audit.py's): reads scratch/rowsQ.pkl (sha256 b657716b..., rebuilt by the referee), builds
k0' = e7_1 + (-3L + 3hg) e8_3 (68342c39, with 3hg e8_3), solves k1 = e6_2 - (5/2)L e7_2 + c e8_3 + (5/2)L^2 e8_4 for c
from the row (9,(4,1,0)) (68342c39: e8_3's column is constant there), then checks over Q:
  (a) the 40 rows are affine in the levels 6-8 coordinates; the stage-10 rows with z involve no level-9 coordinate;
  (b) A k0' = 30 g e_(9,(4,0,1)) and [g^0] A k1 = kappa e_(9,(4,0,1)) on the 28 stage-5..9 rows (68342c39 (b));
  (c) for each of the 12 stage-10 rows r: delta(r) = kappa dr.k0' - 30 g dr.k1 has no g^0 term, and its g^1 term is
      0 for [xz^5],[xyz^4],[xy^2z^3],[x^3yz^2],[xy^3z^2],[xy^4z]; 400 P3 for [x^3z^3]; 3600 P5 for [x^3y^2z];
  (d) E_5(0,1,0) + 4 P3 = 4 g (e3_1 h + 5 e3_2 h - 18 e3_0 s - e3_3 - g s).
"""
import pickle, sys
from pathlib import Path
from flint import fmpq_mpoly_ctx, Ordering, fmpq

LANE = Path(__file__).resolve().parent.parent
names, rr, om = pickle.load(open(LANE / 'scratch' / 'rowsQ.pkl', 'rb'))
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
rows = {k: ctx.from_dict(r) for k, r in rr.items()}
v = dict(zip(names, ctx.gens()))
h, g, s = v['ph'], v['pg'], v['ps']
a, b, c, d = (v['e3_%d' % i] for i in range(4))
L = 2 * d + h * h
kap = -120 * (3 * a - c + 2 * (h - s) * d + h * h * (h - s))
ig = names.index('pg')
high = [i for i, n in enumerate(names) if n.startswith('e') and 6 <= int(n[1]) <= 8]
lev9 = [i for i, n in enumerate(names) if n.startswith('e9')]


def gcoef(f, k):
    return ctx.from_dict({m[:ig] + (0,) + m[ig + 1:]: cc for m, cc in f.to_dict().items() if m[ig] == k})


def der(f, vec):
    return sum((f.derivative(names.index(n)) * cf for n, cf in vec.items()), ctx.from_dict({}))


# (a)
for k, f in rows.items():
    assert max(sum(m[i] for i in high + lev9) for m in f.monoms()) <= 1, k
    if k[0] == 10 and k[1][2] > 0:
        assert not any(f.degrees()[i] for i in lev9), k
print('(a) all 40 rows affine in levels 6-9 jointly; the stage-10 rows with z have no level-9 coordinate:',
      sorted(k[1] for k in rows if k[0] == 10 and k[1][2] > 0))
LAST = (9, (4, 0, 1))
k0 = {'e7_1': ctx.from_dict({}) + 1, 'e8_3': -3 * L + 3 * h * g}
# solve c from row (9,(4,1,0)) at g = 0
r410 = rows[(9, (4, 1, 0))]
part = {'e6_2': ctx.from_dict({}) + 1, 'e7_2': -fmpq(5, 2) * L, 'e8_4': fmpq(5, 2) * L * L}
num = gcoef(der(r410, part), 0)
den = gcoef(r410.derivative(names.index('e8_3')), 0)
assert den.is_constant(), den
cc = -num / den
part['e8_3'] = cc
print('c (e8_3 entry of k1) =', cc)
lane_c = (72 * a * (h - s) + 12 * c * h + 24 * d * d + 48 * d * h * h - 12 * v['e4_4'] + 18 * h ** 4 - 5 * h * h) / 2
print('equals the lane\'s c83:', cc == lane_c)
k1 = part
# (b)
for k, f in rows.items():
    if k[0] < 10:
        assert der(f, k0) == (30 * g if k == LAST else 0), k
        assert gcoef(der(f, k1), 0) == (kap if k == LAST else 0), k
print('(b) A k0\' = 30 g e_401 and [g^0] A k1 = kappa e_401 on all 28 stage-5..9 rows (exact over Q)')
P3 = (b + 5 * c + s) * h * h - 4 * c * h * s + 24 * a * s * s + (24 * a + 2 * b + 10 * c + 2 * h) * d \
    + 4 * (h + s) * v['e4_4'] - 3 * v['e4_1'] + v['e4_3']
P5 = (h - s) * L * L + 2 * (3 * a - c) * L - h * L - v['e4_0'] + v['e4_1']
assert rows[(5, (0, 1, 0))] + 4 * P3 == 4 * g * (b * h + 5 * c * h - 18 * a * s - d - g * s)
print('(d) E_5(0,1,0) + 4 P3 = 4 g X exactly over Q')
target = {(1, 0, 5): 0, (1, 1, 4): 0, (1, 2, 3): 0, (3, 1, 2): 0, (1, 3, 2): 0, (1, 4, 1): 0,
          (3, 0, 3): 400 * P3, (3, 2, 1): 3600 * P5}
for k, f in sorted(rows.items()):
    if k[0] != 10:
        continue
    dl = kap * der(f, k0) - 30 * g * der(f, k1)
    g0, g1 = gcoef(dl, 0), gcoef(dl, 1)
    if k[1] in target:
        ok = (g0 == 0 and g1 == target[k[1]])
        print('(c) row', k[1], 'g^0 term zero:', g0 == 0, '| g^1 term as in 13108f34:', g1 == target[k[1]])
        assert ok, k
    else:
        print('(c) row', k[1], '(not read by F1..F5): g^0 term terms', len(g0), '| g^1 term terms', len(g1))
print('13108f34 row identities hold over Q on the rational rows')
