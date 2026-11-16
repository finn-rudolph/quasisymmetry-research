"""Exact Q probe of the completed n6 pressure column on L=0.

Run only via swarm/sw run X33, with the root allocating the single job slot.
This quotients the saved pressure forcing by T9 and the rank-five M8 image.
It tests whether one more affine equation elimination is possible. The
surviving extra K7 mode is NOT quotiented, so this alone is not an intrinsic
fourth-transfer obstruction, a high-block rank theorem, or finite type.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import signal
import sys
import time

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from pressure_fourth import determinant
from second_transfer import write_json
from transfer_direct import Direct, nullspace, q


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--tag', default='pressure_on_divisor_Q')
    ap.add_argument('--time-limit', type=int, default=50)
    args = ap.parse_args()
    assert '/' not in args.tag and '..' not in args.tag
    if args.time_limit:
        def timeout(signum, frame):
            raise TimeoutError('bounded pressure-on-divisor probe')
        signal.signal(signal.SIGALRM, timeout)
        signal.alarm(args.time_limit)
    started = time.time()
    D = Direct(8)
    symbols = tuple(sp.Symbol(name) for name in D.names)
    a, b = symbols[D.names.index('k3_6')], symbols[D.names.index('k3_7')]
    def polynomial(text):
        expr = sp.sympify(text).subs(a, 4*b+42)
        return D.C.from_dict({m: q(c) for m, c in sp.Poly(expr, *symbols, domain=sp.QQ).terms()})
    def sympoly(poly):
        return sp.Poly.from_dict({m: sp.Rational(str(c)) for m, c in poly.to_dict().items()},
                                *symbols, domain=sp.QQ)
    saved = json.loads((HERE/'runs/transfer_direct_n8.matrix.json').read_text())
    matrix = [[polynomial(value) for value in row] for row in saved['matrix']]
    forcing = json.loads((HERE/'runs/pressure_fourth_Q.forcing.json').read_text())
    phi = [polynomial(value) for value in forcing['phi28']]
    _, _, T9, _ = D.first(9)
    kernel, _ = nullspace(T9.transpose())
    quotient = kernel.transpose()
    assert quotient.nrows() == 19 and quotient.ncols() == 28
    pressure = [sum((quotient[i, j]*phi[j] for j in range(28) if quotient[i, j]), D.zero)
                for i in range(19)]
    cert = json.loads((HERE/'runs/transfer_direct_n8.json').read_text())
    rows, cols = cert['selected_five_rows'], cert['selected_five_columns']
    assert len(rows) == len(cols) == 5
    square = [[matrix[i][j] for j in cols] for i in rows]
    det = determinant(square, D.C)
    assert det.is_constant() and det
    assert str(det) == cert['selected_five_determinant_on_divisor']
    adj = [[D.zero for _ in range(5)] for _ in range(5)]
    for j in range(5):
        for i in range(5):
            minor = [[square[r][c] for c in range(5) if c != j] for r in range(5) if r != i]
            adj[j][i] = (-1 if (i+j)%2 else 1)*determinant(minor, D.C)
    for i in range(5):
        for j in range(5):
            assert sum((square[i][k]*adj[k][j] for k in range(5)), D.zero) == (det if i == j else D.zero)
    solution = [sum((adj[j][i]*pressure[rows[i]] for i in range(5)), D.zero) for j in range(5)]
    remaining = [i for i in range(19) if i not in rows]
    numerators = [det*pressure[i]-sum((matrix[i][cols[j]]*solution[j] for j in range(5)), D.zero)
                  for i in remaining]
    # Completeness of this M8 quotient is checked again on every M8 column.
    for col in range(7):
        sol = [sum((adj[j][i]*matrix[rows[i]][col] for i in range(5)), D.zero) for j in range(5)]
        for i in remaining:
            assert det*matrix[i][col] == sum((matrix[i][cols[j]]*sol[j] for j in range(5)), D.zero)
    constant_rows = [remaining[i] for i, value in enumerate(numerators) if value and value.is_constant()]
    gcd = None
    factors = []
    for row, value in zip(remaining, numerators):
        if not value:
            factors.append({'row': row, 'zero': True})
            continue
        poly = sympoly(value)
        gcd = poly.monic() if gcd is None else sp.gcd(gcd, poly).monic()
        factors.append({'row': row, 'factorization': str(sp.factor(poly.as_expr()))})
    report = {
        'format': 'X33 completed pressure column modulo late-tail images on L=0 v1',
        'field': 'Q', 'branch': 'k3_6=4*k3_7+42', 'physical_guard': '-16*k3_7-120 != 0',
        'variables': D.names, 'five_minor': str(det), 'selected_rows': rows, 'selected_columns': cols,
        'quotient_rows': remaining, 'pressure_numerators': [str(v) for v in numerators],
        'pressure_column': [str(v/det.coefficient(0)) for v in numerators],
        'nonzero_constant_rows': constant_rows,
        'all_M8_columns_annihilated_exactly': True,
        'augmented_rank_six_everywhere_certified': bool(constant_rows),
        'gcd_of_nonzero_numerators': str(gcd.as_expr()) if gcd is not None else '0',
        'factors': factors,
        'scope': 'Only quotient by T9 and M8; extra K7 image not removed. A constant row permits affine pressure elimination but alone proves no full high-block rank or finite-type statement.',
        'seconds': round(time.time()-started, 3),
    }
    write_json(HERE/'runs'/f'{args.tag}.json', report)
    print('CONSTANT_PIVOT_ROWS', constant_rows, 'SECONDS', report['seconds'], flush=True)
    if args.time_limit:
        signal.alarm(0)


if __name__ == '__main__':
    main()
