"""P5 on two particular shapes and the matched second harmonic at pp=pp2=0."""
from pathlib import Path
import sys
import traceback
from flint import fmpq
import sympy as sp

swarm = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(swarm.parent), str(swarm/'X151'/'review')]
from curl import export
sys.path.insert(0, str(swarm/'X152'))
import check as conics

A, o, r = sp.symbols('A om r')


def project(case, guard, rows, answer):
    """Necessary conditions only. Reduce by Q2 and eliminate r over Q[A]."""
    h = ((2*r**2*(A**2-1)*o**2 - A+4*r) if case != 2 else
         (4*(1+r**2)*(A**2-1)*o**2 - A+2*r))
    factor = {1: sp.Rational(1, 3), 2: sp.Rational(4, 3), 3: sp.Rational(1, 2)}
    assert not sp.cancel(guard - factor[case]*o**2*h)
    print('guard after unit', h)
    y = -h.subs(o, 0)/h.coeff(o, 2)
    # On this guard r=0 is impossible in 1,3. In 2 we use reality.
    polynomials = []
    for key, f in rows:
        assert f.free_symbols <= {A, o, r}
        p = sp.Poly(f, o)
        low = min(d for d, in p.monoms())
        assert all((d-low) % 2 == 0 for d, in p.monoms())
        t = sum(v*y**((d-low)//2) for (d,), v in p.terms())
        num, den = sp.cancel(t).as_numer_denom()
        allowed = {A, A-1, A+1, r**2+1} if case == 2 else {A, A-1, A+1, r}
        assert all(b in allowed for b, _ in sp.factor_list(den)[1])
        assert num != 0
        polynomials.append(num)
        print(key, 'low', low, 'numerator', sp.factor(num))
    resultants = [sp.resultant(polynomials[0], p, r) for p in polynomials[1:]]
    gcd = sp.Poly(sp.gcd_list(resultants), A, domain=sp.QQ).monic().as_expr()
    print('monic gcd', sp.factor(gcd))
    assert not sp.expand(gcd-answer)


def particular(case):
    """Use X151 referee's dehomogenized curl exporter."""
    print('particular', case)
    names, rows = export(case, 4)
    loc = {s: sp.Symbol(s) for s in names}
    loc.update(omi=1/o, I2=o*(r+(case-1)*A), pp=0, pp2=0)
    E = {}
    for tag, f in rows.items():
        for ex, c in f.to_dict().items():
            t = dict(zip(names, ex))
            key = (tag, int(t.pop('k')-t.pop('L')), int(t.pop('w')))
            assert key[-1] in (0, 1)
            a = sp.Rational(str(c))*sp.prod(loc[z]**int(v) for z, v in t.items() if v)
            E[key] = E.get(key, 0) + a
    steps = [('Q2', 1, 1, 'b11'), ('C32', 1, 1, 'c21'), ('Q2', 2, 0, 'b02'),
             ('Q3' if case == 1 else 'Q2', -2, 0, 'b20'),
             ('C32', 2, 0, 'j2'), ('Q3', 2, 0, 'c12'), ('C32', 0, 0, 'I4'),
             ('Q3', 0 if case == 1 else -2, 0, 'c30'), ('C43', 0, 0, 'e13'),
             ('C42', 1, 1, 'e31'), ('C43', 1, 1, 'e04'), ('C42', 2, 0, 'e22'),
             ('Q4', 2, 0, 'e40')]
    for *key, var in steps:
        z = sp.Symbol(var)
        p = E[tuple(key)]
        u = sp.factor(p.diff(z))
        coef, term = u.as_coeff_Mul()
        assert coef.is_Rational and coef != 0
        assert term == A**u.as_powers_dict()[A]*o**u.as_powers_dict()[o]
        val = sp.cancel(-p.subs(z, 0)/u)
        E = {k: sp.expand(v.xreplace({z: val})) if v.has(z) else v for k, v in E.items()}
        assert E[tuple(key)] == 0
        print(tuple(key), var, 'pivot', u)
    keys = ([('C42', 0, 0), ('Q4', -4, 0)] if case == 1 else
            [('Q3', 0, 0), ('C42', 0, 0)]) + [('Q4', -2, 0), ('Q4', 0, 0)]
    target = (A**7 if case == 1 else A*(A**2+4)**2)*(A**2-1)**2
    project(case, E['Q2', 0, 0], [(k, E[k]) for k in keys], target)


def matched_data():
    """Use X152 with both phases. Require Q5's independent expansion to agree."""
    print('matched quadratic')
    conics.COMPARE = True
    R, c = conics.conic(fmpq(1), 4, [(2, 2, 'U V')])
    print('Q5 comparison passed')
    sub, solve, combine = conics.sub, conics.solve, conics.combine
    lo = conics.subset(c, 2) | conics.subset(c, 3)
    p = solve(R, lo, [('Q2', 2, 0), ('Q2', 2, 1)], 'b20 b11')
    p = combine(R, p, solve(R, sub(R, lo, p), [('Q3', -2, 0), ('Q2', 0, 0)], 'b02 pp'))
    mid = sub(R, lo, p)
    p = combine(R, p, solve(R, mid, list(mid), 'U V c30 c21 c12 I4'))
    assert not sub(R, lo, p)
    e = sub(R, conics.subset(c, 4), p)
    p4 = conics.solve4(R, e)
    rem = sub(R, e, p4)

    def convert(f):
        loc = dict(n=o, h=1/o, Z=1/A, A=A, I2=r*o)
        return sum(sp.Rational(str(v))*sp.prod(loc[z]**int(d)
                   for z, d in zip(R.names, m) if d) for m, v in f.to_dict().items())

    assert set(rem) == {("Q4", -4, 0), ("Q4", -2, 0), ("C43", 2, 1)}
    assert not p["U"] and not sp.cancel(convert(p["V"])-o*(1-2*A*o**2*r**2)/4)
    assert not sp.cancel(convert(p["pp"])-o**2*((A**2-1)*o**2*r**2+2*r-A/2))
    return convert(p["pp"]), convert(p4["pp2"]), {k: convert(v) for k, v in rem.items()}


def matched():
    pp, pp2, rem = matched_data()
    rows = [("pp2", pp2)] + [(k, rem[k]) for k in [('Q4', -4, 0), ('C43', 2, 1)]]
    data = [(k, sp.cancel(v*A**6*o**8)) for k, v in rows]
    project(3, pp, data, A**52*(A**2-1)**2)


if __name__ == '__main__':
    try:
        for a in (1, 2):
            particular(a)
        matched()
        print('PASS all three excluded at pp=pp2=0')
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
