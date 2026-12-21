"""Type 4/3 P4 control with the C43 equation and a nonzero high cubic."""
import sympy as sp

from swarm.X313.review import disk
from third_witness import c, point, value, W

c.add(4)
point.update(aC=0, bC=4 * W**3 / 243)
c.pivot(('C43', 1, 1), 'e04')
point['e04'] = value(c.sub['e04'])
print('e04', point['e04'])
rows = ('Q2', 'C32', 'Q3', 'C43')
for key, p in c.raw.items():
    if key[0] in rows:
        assert value(p) == 0, (key, value(p))
print('All P4 and C43 slots vanish')
residual = value(c.raw['C42', 0, 0])
assert residual.is_negative
print('Constant even coefficient of C42:', residual)

# Compare with the scaled Frenet recursion, reducing K and b before
# testing coefficients. The check is over the real algebraic constants.
f = disk.Frenet(disk.Q(4, 3))
for m in range(2, 5):
    f.solve(m)
point.update(U=point['aC'], V=point['bC'])


def evaluate(slot):
    return sp.simplify(sum(
        sp.Rational(int(coeff.p), int(coeff.q))
        * sp.prod(point.get(x, 0) ** i for x, i in zip(disk.names, mon) if i)
        for mon, coeff in slot.to_dict().items()
    ))


for row in rows:
    p = disk.normal(f.rows[row])
    for b, K, Ki in {mon[:3] for mon in p.to_dict()}:
        assert evaluate(disk.coeff(p, b=b, K=K, Ki=Ki)) == 0, (row, b, K, Ki)
    print(row, 'verified in scaled Frenet coordinates')
assert evaluate(disk.laur(disk.normal(f.rows['C42']), 0)) == residual
print('Nonzero C42 coefficient verified in both calculations')
