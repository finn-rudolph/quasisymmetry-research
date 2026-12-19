"""Reproduce the small identities in the right-side proof for 20.

Run from the root with swarm/sw run X286 swarm/X286/projection.py.
This pilot explains the constants. The Lean proof verifies the identities
directly using the signed pressure and residual polynomials.
"""
from pathlib import Path
import math
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "X158"))
from boundary import expr, sp
from end2 import Lift
from unstable import Expansion


def rows():
    """Solve the six even slots in the coordinate order of X272.

    K in X153 is the separate W coordinate. Set it to zero to evaluate
    the polynomial M and leave its tenth slot free in the Euler law.
    The actual field in the other six coordinates is independent of W.
    """
    q = Lift("u")
    q.lift()
    q.R0 = q.map(q.R0, K=q.zero)
    q.FF["K"] = q.zero
    t = Expansion(q, 6, 3)
    t.solve(False)
    X, Y, V, W, d, h = sp.symbols("X Y V W d h")

    def value(p):
        return sp.expand(expr(t, p.subs(dict(X=1))))

    def speed(n):
        assert not t.xs["v"][n]
        return 5*value(t.xs["b"][n]) - 7*value(t.xs["a"][n])

    m2 = -1-6*value(t.xs["a"][1])+4*value(t.xs["b"][1])
    s2, s4 = 2*speed(1), 24*speed(2)
    M3, _ = map(value, t.by[2])
    _, N4 = map(value, t.by[3])
    M5, N5 = map(value, t.by[4])
    M6, N6 = map(value, t.by[5])
    # AlgStarInputs has scales 16 and 480. X272's N6 is corrected
    # by -4 times the next Euler equation for M.
    next_m = 16*(2*M6-m2*M5)
    extra = 7200*(next_m+16*M5)
    r3, r4, r5, r6 = 4*M3, 45*N4, 360*N5, 360*(480*N6-4*next_m)
    print("rates", s2, s4, "extra", sp.expand(extra))
    equations = tuple(map(sp.expand, (r3, r5-2*s2*r4, r6-60*s2*r5-40*s4*r4, extra)))
    assert all(f.free_symbols <= {Y, V, d} for f in equations)
    return equations


def project(equations):
    """Shift the norm slope by two before the two determinants."""
    Y, V, d, y = sp.symbols("Y V d y")
    cubic, *rest = [sp.expand(f.subs(Y, y+2)) for f in equations]
    a, b = sp.diff(cubic, d), -cubic.subs(d, 0)
    print("cubic", a, b)
    assert a == 4*(16*y+3) and b.subs(y, -sp.Rational(3, 16))

    def primitive(p):
        c, f = sp.Poly(p, y, V, domain="ZZ").primitive()
        print("content", c, "primitive part", f.as_expr())
        return f.as_expr()

    def eliminate(p):
        print("row", p)
        n = sp.degree(p, d)
        f = primitive(sp.cancel(p.subs(d, b/a)*a**n))
        assert sp.degree(f, V) == 1
        return sp.diff(f, V), f.subs(V, 0)

    (u, w), six, extra = map(eliminate, rest)

    def det(v, z):
        return primitive(sp.cancel((u*z-v*w)/(16*y+3)))

    def bezout(p, q):
        r, s, g = sp.gcdex(p, q, y)
        assert g == 1
        k = math.lcm(*(int(c.q) for f in (r,s) for c in sp.Poly(f, y).all_coeffs()))
        print("Bezout", k)
        print(sp.expand(k*r))
        print(sp.expand(k*s))

    f = det(*six)
    g = det(*extra)
    bezout(f, w)
    bezout(f, g)


if __name__ == "__main__":
    project(rows())
