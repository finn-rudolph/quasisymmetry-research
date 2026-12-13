"""Rebuild the forced lower rows and verify the dominant-tilt comparisons."""
import sys
import traceback

import sympy as s

sys.path.insert(0, 'swarm/X152')
from transfer import raw, reduced, group, delta


def check_rows():
    r, raw_rows = raw(3)
    rows = reduced(r, raw_rows)
    x, p, y, u, v, a, b, d, n, l, ni = r.get("X P0 T0 T1 T2 a b d n L h")

    # Expected part with neither oscillator. Terms containing any p jet
    # are lower than their nominal weight because p=o(x).
    heads = {
        'Q': (-4*x*y*u+8*y*v+8*u**2)/3 - 4*n*l**2*y**3,
        'C': (-5*x**2*y**3-17*x*y**2*u)/2+4*y**2*v+4*y*u**2-11*n*l**2*y**4,
        'M': r.z,
    }
    first = {
        'Q': 2*(a*p+b*n)/3,
        'C': a*(p*y-3*u/4),
        'M': a*ni*(x**2*p*y+x**2*u/2+2*x*p*u-x*v)+a**2*l**2/2,
    }
    no_p = {'P'+str(i): r.z for i in range(10)}
    for key, row in rows.items():
        second = delta(r, row, 'c d')
        if key != 'M':
            assert second == (r.z if key == 'Q' else -d/2)
        # M is used only when C has already excluded the second pair.
        bare = row - delta(r, row)
        remainder = row - second - bare - first[key]
        assert not delta(r, remainder, 'c d a3 b3 c3 d3')
        if key == 'Q':
            assert not remainder
        else:
            assert set(group(r, remainder, dict(a=1, b=1))) == {1}
        for m in (1, 2):
            weights = {'X': 1}
            weights.update({'P'+str(i): i+1 for i in range(10)})
            weights.update({'T'+str(i): i+m for i in range(10)})
            def degree(f):
                return max(group(r, f, weights), default=-1)
            cap = dict(Q=2*m+2, C=3*m+2, M=4*m+2)[key]
            assert degree(bare) <= cap
            rest = r.sub(bare-heads[key], **no_p)
            if key != 'M':
                assert degree(rest) < cap
            assert degree(remainder) <= dict(Q=-1, C=m, M=2*m+1)[key]
            print(key, 'r', m, 'bare max', degree(bare),
                  'after subtracting heads and setting p jets zero', degree(rest),
                  'first linear remainder max', degree(remainder))


def check_residues():
    b, h, db = s.symbols('b h db')
    dy2 = db+(1+2*h)*b+b**2
    q = -b+2*dy2+2*b**2-3*h
    c = -5-17*b+8*dy2+8*b**2-22*h
    f = 5+13*b+10*h
    assert not s.expand(c-4*q+f)
    db0 = (3*h-(1+4*h)*b-4*b**2)/2
    assert not s.expand(q.subs(db, db0))
    dh = h*(b-4*h)
    def deriv(z):
        return s.expand(z.diff(b)*db0+z.diff(h)*dh)
    for branch, poly in [
        ('second or absent', deriv(f)+(2+4*h+3*b)*f),
        ('first', b*deriv(f)-db0*f+(1+2*h+2*b)*b*f)
    ]:
        res = s.resultant(poly, deriv(poly), b)
        assert res != 0
        assert s.Poly(poly, b).LC().is_number
        print(branch, 'H =', s.factor(poly), 'resultant =', s.factor(res))
    fixed = [(0, 0), (-s.Rational(1, 4), 0), (-s.Rational(1, 20), -s.Rational(1, 80))]
    assert set(s.solve_poly_system([db0, dh], b, h)) == set(fixed)
    for point in fixed:
        values = [g.subs({b:point[0], h:point[1]}) for g in (f, 2+4*h+3*b, 1+2*h+2*b)]
        assert all(values)
        print('constant b,h', point, 'f and two rates', values)


if __name__ == '__main__':
    try:
        check_rows()
        check_residues()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
