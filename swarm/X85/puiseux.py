"""Highest coefficients of the undivided rows when T=J P+h, h~H P^t, t<1.

Every monomial has affine weight w+d*t. The upper envelope is evaluated
on all its open intervals and at each vertex, before substituting jet limits.
"""

from fractions import Fraction as F
from itertools import combinations

import sympy as s

from cc_jets import CCJets

t, H, J, k, n, current = s.symbols('t H J k n I2')


def symbols(E):
    vals = {v: s.Symbol(v) for v in E.names}
    vals.update(x=1, k0=k, L=1/k, nu=n, nui=1/n, J=J, I2=current)
    return vals


def tosym(E, poly, vals):
    factors = [vals[name] for name in E.names]
    return sum((s.Rational(int(c.p), int(c.q)) *
                s.prod(a**int(e) for a, e in zip(factors, powers) if e)
                for powers, c in poly.to_dict().items()), s.S.Zero)


def form(E, groups, face, exponent=t):
    vals = symbols(E)
    vals.update({v: H*s.rf(exponent, j) for j, v in enumerate(E.jets)})
    vlist = [vals[nm] for nm in E.names]
    terms = []
    for key in face:
        for m, c in groups[key].items():
            terms.append(s.Rational(int(c.p), int(c.q)) *
                         s.prod(val**e for e, val in zip(m, vlist) if e))
    return s.factor(sum(terms))


def face_at(keys, point):
    top = max(w + d*point for w, d in keys)
    return tuple(sorted((w, d) for w, d in keys if w+d*point == top))


def regions(groups):
    # For each jet degree only the largest base weight can contribute.
    keys = [(max(w for w, dd in groups if dd == d), d) for d in sorted({d for _, d in groups})]
    cuts = sorted({F(w-v, e-d) for (w, d), (v, e) in combinations(keys, 2)
                   if F(w-v, e-d) < 1 and len(face_at(keys, F(w-v, e-d))) > 1})
    lo = None
    for hi in [*cuts, F(1)]:
        mid = hi - 1 if lo is None else (lo + hi) / 2
        yield lo, hi, face_at(keys, mid)
        if hi != 1:
            yield hi, hi, face_at(keys, hi)
        lo = hi


def main():
    E = CCJets('iso')
    for name, row in E.rows():
        print(name, flush=True)
        groups = E.weight_parts(row)
        for lo, hi, face in regions(groups):
            ex = s.Rational(hi.numerator, hi.denominator) if lo == hi else t
            print(f'  {lo}, {hi}: {face}: {form(E, groups, face, ex)}', flush=True)


if __name__ == '__main__':
    main()
