"""X128 brief: is the M158 referee's raw W12, W21 (X88's export) a monomial multiple of the frozen chart rows
R1_W12, R2_W21 (swarm/M146/attach/rows/rows_jet.txt, the source of lean/QS/Data/TStar4.lean)?

Both are polynomials in the jet alphabet t, c, d, a, u, v, r_j, s_j (with ti, ci, di) and the 14 constants.
For each pair: clear negative powers, take the ratio of the two polynomials (sympy cancel) and print it.
"""
import os
import sys
from fractions import Fraction

import sympy as sp

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M158', 'review'))
import eng  # noqa: E402


def to_sym(terms):
    out = 0
    for co, mon in terms:
        m = sp.Rational(co.numerator, co.denominator)
        for v, e in mon.items():
            if v in ('ti', 'ci', 'di'):
                m *= sp.Symbol(v[0]) ** (-e)
            else:
                m *= sp.Symbol(v) ** e
        out += m
    return sp.expand(out)


def main():
    jet = eng.parse_file(os.path.join(eng.ROWS, 'rows_jet.txt'))
    for raw_name, fz_name in (('L5_W12', 'R1_W12'), ('L5_W21', 'R2_W21')):
        raw = to_sym(eng.x88_terms(raw_name)[1])
        fz = to_sym(eng.parse_poly(jet[fz_name]))
        q = sp.cancel(sp.together(raw / fz))
        print(raw_name, 'terms', len(sp.Add.make_args(raw)), '|', fz_name, 'terms', len(sp.Add.make_args(fz)),
              '| raw/frozen =', q if len(str(q)) < 200 else str(q)[:200] + '...', flush=True)


if __name__ == '__main__':
    main()
