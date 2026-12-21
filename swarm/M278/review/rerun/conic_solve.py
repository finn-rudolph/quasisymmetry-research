"""M278. Solve the P5 rows on the lambda = 2 conic with free shear and the index-one (and index-three) cubic pair.

Pivots (each a nonzero rational times a Laurent monomial in A, om; verified by multiplication in Family.pivot):
lower as X158; then j2 from Q2[-2,0] (new: at j2 = 0 this row was the constraint W^2 H = 1); then the cubic and
quartic-strength pivots. Prints the remaining constraints in (A, W, v), I2 = W (v + A), factored.
"""
import sys
sys.path.insert(0, "swarm/M278/review/rerun")
import sympy as s
from flint import fmpq
import conic_shear as CS

A, v, W = s.symbols('A v W')


def expr(f, p, lam=2):
    env = {name: s.Symbol(name) for name in f.names}
    env.update(Ai=1/A, omi=1/W, om=W, I2=W*(v + (s.Rational(str(lam)) - 1)*A))
    def term(mon, c):
        y = s.Rational(int(c.p), int(c.q))
        return y*s.prod(env[name]**i for name, i in zip(f.names, mon) if i)
    return s.expand(sum(term(mon, c) for mon, c in p.to_dict().items()))


def main(active):
    f = CS.build(fmpq(2), active)
    f.pivot(('Q2', -2, 0), 'j2')
    print('j2 =', s.factor(expr(f, f.sub['j2'])))
    if 3 in active:
        f.pivot(('C43', 6, 0), 'a3C')
        f.pivot(('C42', 6, 0), 'b3C')
        assert not f.sub['a3C'] and not f.sub['b3C']
    for key, name in [(('C43', 0, 0), 'aC'), (('C42', 1, 1), 'e13'), (('C43', 2, 0), 'e31'),
                      (('C43', 1, 1), 'e04'), (('C42', 2, 0), 'bC'), (('Q4', 2, 0), 'e22'),
                      (('C42', 0, 0), 'e40'), (('Q4', 0, 0), 'pp2')]:
        f.pivot(key, name)
    print('aC =', f.sub['aC'])
    out = {}
    for key, val in f.eqs.items():
        tags = [t for t in f.names if val.degrees()[f.idx[t]] > 0]
        y = s.factor(expr(f, val))
        out[key] = y
        print('EQ', key, len(val), tags, '::', str(y)[:1500], flush=True)
    return f, out


if __name__ == '__main__':
    main([int(t) for t in sys.argv[1:]] or [1])
