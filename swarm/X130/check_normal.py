"""Check the stationary residue and the normal linearization from the generated seeds."""
import sys
from functools import cache
from math import prod
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lean/gen"))
import position_pole as pp


def check_stationary(seeds):
    r, l, m, e = pp.R.gens()[:4]
    F = [p.subs({"a": 0, "b": 0}) for p in pp.field(seeds)]
    K = (l+r*m)/2 + 2*r*r
    assert F[:4] == [(1-r*r)*(m/2+2*r), -l*(2+l+K),
                     2*e-(l+K)*m, -3*l*(m+r*l)/2-(l+2*K)*e]
    args = (r, l, -4*r, -3*r*l, pp.zero, pp.zero)
    ob = (seeds[4]-seeds[5]).compose(*args)
    assert ob == -48*l**5-248*l**4-480*l**3-128*l*l-512*l
    assert ob.subs({"l": fmpq(-4, 3)})
    assert seeds[3].compose(*args).subs({"l": 0}) == -128*(r*r+1)
    wall = m*m-8*(r*r-1)
    assert not divmod((pp.derive(wall, F)-4*m*e).subs({"l": 0}), wall)[1]
    print("stationary residue identities and derivative of conic checked")


def tangent(seeds):
    T = fmpq_mpoly_ctx.get(("r", "m", "l", "e", "z", "a", "b"))
    r, m, l, e, z, a, b = T.gens()
    normal = (l, e, z, a, b)
    nil = T.constant(0)
    c = 8*(r*r-1)

    @cache
    def mon(rpow, mpow, order):
        k, rem = divmod(mpow, 2)
        s = c**k
        if order == 0 and k:
            s += k*c**(k-1)*z
        return r**rpow*m**rem*s

    def reduce(f):
        total = nil
        for ex, coeff in f.terms():
            order = sum(ex[2:])
            if order <= 1:
                t = coeff*mon(ex[0], ex[1], order)
                total += t if order == 0 else t*normal[ex[2:].index(1)]
        return total

    # Cross-context substitution by exponent lists avoids any string parsing.
    def lift(p):
        v = (r,l,m,e,a,b)
        return sum((q * prod(x**n for x,n in zip(v,ex)) for ex,q in p.terms()), nil)

    fr, fl, fm, fe, fa, fb = [reduce(lift(f)) for f in pp.field(seeds)]
    fz = reduce(2*m*fm-16*r*fr)
    velocities = (fr,fm,fl,fe,fz,fa,fb)
    for f in velocities[2:]:
        assert not f.subs({str(n): 0 for n in normal})
    def E(f):
        return reduce(sum((v*f.derivative(i) for i,v in enumerate(velocities)), nil))

    def row(f):
        assert not f.subs({str(n): 0 for n in normal})
        return [f.derivative(i) for i in range(2, 7)]

    p = reduce(lift(seeds[3]))
    rows = []
    for i in range(5):
        rows.append(row(p))
        p = E(p)
    s1 = row(reduce(lift(seeds[4])))

    def value(p, x, y):
        return sum(sp.Rational(int(q.numerator), int(q.denominator))*x**ex[0]*y**ex[1]
                   for ex,q in p.terms())

    for name, rs, x, y, expected in [
        ("generic", rows, -3, -8, 778222015609621708800),
        ("stationary", rows[:4]+[s1], sp.I, -4*sp.I, -103079215104*sp.I),
    ]:
        mat = sp.Matrix([[value(p,x,y) for p in row] for row in rs])
        deter = mat.det()
        assert deter == expected
        print(name, "normal determinant", deter)


if __name__ == "__main__":
    seeds = pp.read_seeds()
    check_stationary(seeds)
    tangent(seeds)
    print("complete")
