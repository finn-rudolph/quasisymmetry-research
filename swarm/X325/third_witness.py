"""Check the type 4/3 P4 control directly on the unpivoted X158 rows."""
from flint import fmpq
import sympy as sp

from swarm.X158.conic import Conic, LOWER

c = Conic(fmpq(4, 3))
c.add(2)
c.add(3)
for slot, name in LOWER:
    c.pivot(slot, name)

A = sp.sqrt(sp.Rational(101, 89))
W = sp.sqrt(27 / (4 * A))
point = dict(A=A, Ai=1/A, om=W, omi=1/W, I2=A*W/3, aC=1, bC=1)


def value(p):
    terms = [
        sp.Rational(int(coeff.p), int(coeff.q))
        * sp.prod(point.get(x, 0) ** i for x, i in zip(c.names, mon) if i)
        for mon, coeff in p.to_dict().items()
    ]
    return sp.simplify(sum(terms))


for _, name in LOWER:
    point[name] = value(c.sub[name])
    print(name, point[name])
assert sp.simplify(point["I4"] / point["I2"] - sp.Rational(231, 404)) == 0
for key, p in c.raw.items():
    assert value(p) == 0, (key, value(p))
print("All", len(c.raw), "raw slots vanish for", sorted({k[0] for k in c.raw}))
