"""Third transfers of the additional n6/n7 directions on L=0, exact Q.

Run only through swarm/sw run X33 with the root's heavy-job slot. Keeps
the full Z5 background, verifies every linearized row through n+2, then
quotients the n+3 forcing by T_(n+2) and M_(n+1) using constant pivots.
No new guard is assumed. A pure-W coefficient is identified only after
an exact polynomial division check. All artifacts remain in swarm/X33.
"""
from __future__ import annotations

import argparse
from math import comb
import json
from pathlib import Path
import signal
import sys
import time

import sympy as sp
from flint import fmpq, fmpq_mat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from pressure_fourth import PressureFourth, determinant
from transfer_direct import Direct, nullspace, evaluate
from second_transfer import write_json


class DivisorExtra(PressureFourth):
    def __init__(self):
        super().__init__()
        self.ai, self.bi = self.names.index('k3_6'), self.names.index('k3_7')
        substitution = list(self.C.gens())
        substitution[self.ai] = 4*self.C.gen(self.bi)+42
        self.divisor_substitution = substitution
        self.proxy.X = [value.compose(*substitution) for value in self.proxy.X]
        self.low = self.proxy.unpack(5)
        self.powers = {}
        self.base = self.base_quantities()

    def add_level(self, direction, level, values):
        columns = self.S.level_cols(level)
        assert len(columns) == len(values)
        for column, value in zip(columns, values):
            if value:
                if not hasattr(value, 'to_dict'):
                    value = self.C.constant(value)
                direction[int(column)] = direction.get(int(column), self.zero)+value
        return direction

    def constant_solve(self, matrix, rhs):
        """A particular solution checked in every row; all pivots constant."""
        nr, nc = matrix.nrows(), matrix.ncols()
        augmented = fmpq_mat([[matrix[i, j] for j in range(nc)]
                              + [int(i == j) for j in range(nr)] for i in range(nr)])
        reduced, _ = augmented.rref()
        solution = [self.zero for _ in range(nc)]
        rank = 0
        for i in range(nr):
            pivot = next((j for j in range(nc) if reduced[i, j]), None)
            value = sum((reduced[i, nc+j]*rhs[j] for j in range(nr) if reduced[i, nc+j]), self.zero)
            if pivot is None:
                assert not value, ('Inconsistent constant image solve', i)
            else:
                solution[pivot] = value
                rank += 1
        for i in range(nr):
            assert sum((matrix[i, j]*solution[j] for j in range(nc) if matrix[i, j]), self.zero) == rhs[i]
        return solution, rank

    def symbol_response(self, direction, level):
        forcing = self.coupling(direction, level)
        matrix, pivots, columns, _ = self.symbol(level)
        nc, nr = len(columns), len(forcing)
        values = [self.zero for _ in columns]
        for row, pivot in enumerate(pivots):
            values[pivot] = -sum((matrix[row, nc+j]*forcing[j] for j in range(nr) if matrix[row, nc+j]), self.zero)
        for row in range(nr):
            value = sum((matrix[row, nc+j]*forcing[j] for j in range(nr) if matrix[row, nc+j]), self.zero)
            value += sum((matrix[row, j]*values[j] for j in range(nc) if matrix[row, j]), self.zero)
            assert not value, ('Full symbol response failed', level, row)
        self.add_level(direction, level, values)
        assert not any(self.coupling(direction, level)), ('Reconstructed residual failed', level)
        return direction

    def tail(self, n):
        first = Direct(n)
        kernel, _, _, junk = first.first(n)
        extra = fmpq_mat([[comb(n, 2)], [n], [1], [0], [0], [0], [0]])
        leading = kernel*junk*extra
        direction = self.add_level({}, n, [leading[i, 0] for i in range(leading.nrows())])
        assert not any(self.coupling(direction, n))
        self.symbol_response(direction, n+1)
        # The second compatibility is in the next first-transfer image
        # exactly because this leading vector lies in ker M_n on L=0.
        forcing = self.coupling(direction, n+2)
        ccal = self.ccal(n+2)
        compatibility = [sum((ccal[i, j]*forcing[j] for j in range(len(forcing)) if ccal[i, j]), self.zero)
                         for i in range(ccal.nrows())]
        later = Direct(n+1)
        next_kernel, _, next_transfer, _ = later.first(n+1)
        coordinates, rank = self.constant_solve(next_transfer, [-value for value in compatibility])
        assert rank == n+1
        response = [sum((next_kernel[i, j]*coordinates[j] for j in range(next_kernel.ncols())
                         if next_kernel[i, j]), self.zero) for i in range(next_kernel.nrows())]
        self.add_level(direction, n+1, response)
        self.symbol_response(direction, n+2)
        for level in range(n, n+3):
            assert not any(self.coupling(direction, level)), ('Earlier original rows changed', n, level)
        return direction, later


def run(n, tag, point_check=True):
    started = time.time()
    D = DivisorExtra()
    for level in (3, 4, 5):
        assert not any(D.proxy.residual(level)), 'Restricted low chart identity failure'
    direction, later = D.tail(n)
    print('EXTRA_TAIL_VERIFIED', n, 'through', n+2, flush=True)
    raw = D.coupling(direction, n+3)
    ccal = D.ccal(n+3)
    phi = [sum((ccal[i, j]*raw[j] for j in range(len(raw)) if ccal[i, j]), D.zero)
           for i in range(ccal.nrows())]
    second, _, _ = later.second()
    _, _, newest, _ = later.first(n+2)
    quotient, _ = nullspace(newest.transpose())
    quotient = quotient.transpose()
    image = [sum((quotient[i, j]*phi[j] for j in range(len(phi)) if quotient[i, j]), D.zero)
             for i in range(quotient.nrows())]
    assert D.names[:9] == later.names
    matrix = [[D.C.from_dict({tuple(m)+(0,)*20: c for m, c in entry.to_dict().items()})
               .compose(*D.divisor_substitution) for entry in row] for row in second]
    certificate = json.loads((HERE/'runs'/f'transfer_direct_n{n+1}.json').read_text())
    rows, columns = certificate['selected_five_rows'], certificate['selected_five_columns']
    assert len(rows) == len(columns) == 5
    square = [[matrix[i][j] for j in columns] for i in rows]
    det = determinant(square, D.C)
    assert det and det.is_constant(), 'The prescribed L0 five-minor is not a constant unit'
    adj = [[D.zero for _ in range(5)] for _ in range(5)]
    for j in range(5):
        for i in range(5):
            minor = [[square[r][c] for c in range(5) if c != j] for r in range(5) if r != i]
            adj[j][i] = (-1 if (i+j)%2 else 1)*determinant(minor, D.C)
    for i in range(5):
        for j in range(5):
            assert sum((square[i][k]*adj[k][j] for k in range(5)), D.zero) == (det if i == j else D.zero)
    remaining = [i for i in range(len(matrix)) if i not in rows]
    projection_rows = []
    for i in remaining:
        coefficients = [D.zero for _ in matrix]
        coefficients[i] = det
        for k, original in enumerate(rows):
            coefficients[original] = -sum((matrix[i][columns[j]]*adj[j][k] for j in range(5)), D.zero)
        for column in range(7):
            assert not sum((coefficients[k]*matrix[k][column] for k in range(len(matrix))), D.zero), \
                'Five-minor quotient did not annihilate the full image'
        projection_rows.append(coefficients)
    numerators = [sum((coefficient*value for coefficient, value in zip(row, image)), D.zero)
                  for row in projection_rows]
    values = [poly/det.coefficient(0) for poly in numerators]
    expected = 8 if n == 6 else 14
    assert len(values) == expected
    by_row = dict(zip(remaining, values))
    unit_weights = ({7: -136, 8: 12, 9: -27} if n == 6
                    else {7: 408, 8: -16, 9: 31})
    unit_value = -7680 if n == 6 else 53760
    assert sum((weight*by_row[row] for row, weight in unit_weights.items()), D.zero) == unit_value
    simultaneous = None
    if n == 7:
        pressure = json.loads((HERE/'runs'/'pressure_on_divisor_Q.json').read_text())
        assert pressure['quotient_rows'] == remaining
        assert pressure['five_minor'] == str(det)
        pressure_by_row = dict(zip(remaining, map(fmpq, pressure['pressure_column'])))
        # The first functional isolates pressure; the second isolates the
        # extra n7 mode. Their diagonal entries are nonzero constants.
        pressure_weights = {7: -9, 14: 5}
        extra_weights = {7: 192, 8: -16, 9: 31, 14: 120}
        assert not sum((weight*by_row[row] for row, weight in pressure_weights.items()), D.zero)
        assert sum((weight*pressure_by_row[row] for row, weight in pressure_weights.items()), fmpq(0)) == -9600
        assert sum((weight*by_row[row] for row, weight in extra_weights.items()), D.zero) == 53760
        assert not sum((weight*pressure_by_row[row] for row, weight in extra_weights.items()), fmpq(0))
        simultaneous = {'pressure_row_weights': pressure_weights, 'extra_row_weights': extra_weights,
                        'two_column_matrix': [[-9600, 0], [0, 53760]],
                        'column_order': ['completed n6 pressure', 'completed n7 extra'],
                        'source_pressure_certificate': 'pressure_on_divisor_Q.json',
                        'new_guard_required': False}
    support = sorted({j for poly in values for j, degree in enumerate(poly.degrees()) if degree > 0})
    prefix = HERE/'runs'/f'{tag}_n{n}'
    record = {'format': 'X33 exact-Q extra third transfer on L0 v1', 'n': n, 'target_stage': n+3,
              'variables': D.names, 'branch': 'k3_6=4*k3_7+42',
              'earlier_original_rows_all_zero': list(range(n, n+3)),
              'first_quotient_rank': n+2, 'second_quotient_rank': 5,
              'quotient_dimensions': [len(phi), len(image), len(values)],
              'five_minor_constant': str(det), 'full_second_image_annihilated': True,
              'nonzero_coefficients': sum(bool(poly) for poly in values),
              'active_variables': [D.names[j] for j in support],
              'no_fifth_jet_dependence': all(not D.names[j].startswith('k5_') for j in support),
              'max_degree': max((int(poly.total_degree()) for poly in values if poly), default=0),
              'terms': sum(len(poly) for poly in values),
              'constant_unit_row_combination': {'row_weights': unit_weights, 'value': unit_value},
              'simultaneous_pressure_extra_certificate': simultaneous,
              'new_guard_required': False,
              'scope': 'One extra leading direction tested one generation after its second survival, onL0. No inhomogeneous solution or universal-n statement.'}
    write_json(Path(str(prefix)+'.column.json'), {'variables': D.names, 'quotient_rows': remaining,
               'minor': str(det), 'coefficients': [str(poly) for poly in values],
               'Phi': [str(poly) for poly in phi], 'definition': record['scope']})
    write_json(Path(str(prefix)+'.tail.json'), {'variables': D.names, 'background': 'X24 Z5 witha=4b+42',
               'direction': [{'column': int(column), 'polynomial': str(value)} for column, value in sorted(direction.items())],
               'zero_rows_through': n+2, 'column_order': 'M19 Cart10'})
    if point_check:
        point = [fmpq(0) for _ in D.names]
        record['full_Model_exact_Q_difference_check'] = D.check_full_model(direction, point, n+3)
    support = sorted(set(support) | {D.bi})
    symbols = tuple(sp.Symbol(D.names[j]) for j in support)
    def sympoly(poly):
        return sp.Poly.from_dict({tuple(m[j] for j in support): sp.Rational(str(c)) for m, c in poly.to_dict().items()},
                                *symbols, domain=sp.QQ)
    W = sympoly(-16*D.C.gen(D.bi)-120)
    factors, units = [], []
    gcd = None
    for index, value in enumerate(values):
        if not value:
            factors.append({'row': remaining[index], 'zero': True})
            continue
        polynomial = sympoly(value)
        gcd = polynomial.monic() if gcd is None else sp.gcd(gcd, polynomial).monic()
        content, fac = sp.factor_list(polynomial)
        rest, power = polynomial, 0
        while True:
            quotient_poly, remainder = sp.div(rest, W)
            if not remainder.is_zero:
                break
            power += 1
            rest = quotient_poly
        entry = {'row': remaining[index], 'content': str(content),
                 'factors': [[str(f.as_expr()), int(exponent)] for f, exponent in fac]}
        if rest.total_degree() == 0 and not rest.is_zero:
            unit = {'row': remaining[index], 'constant': str(rest.as_expr()), 'W_power': power}
            entry['unit_on_W_nonzero'] = unit
            units.append(unit)
        factors.append(entry)
    record['gcd_monic'] = str(gcd.as_expr()) if gcd is not None else '0'
    record['individual_coefficients_invertible_on_W_nonzero'] = units
    record['all_coefficients_identically_zero'] = not any(values)
    record['seconds'] = round(time.time()-started, 3)
    record['interpretation'] = ('The recorded constant row combination gives a polynomial affine elimination everywhere onL0. '
                                'For n7 the simultaneous certificate additionally separates this mode from the n6 pressure mode. '
                                'No extra guard and no stage-ten existence conclusion.')
    write_json(Path(str(prefix)+'.factors.json'), {'variables': [D.names[j] for j in support],
               'W': str(W.as_expr()), 'gcd_monic': record['gcd_monic'], 'factors': factors,
               'caution': 'A gcd alone is not a description of the common-zero locus.'})
    write_json(Path(str(prefix)+'.json'), record)
    print('EXTRA_THIRD_DONE', n, json.dumps({k: record[k] for k in
          ('nonzero_coefficients', 'active_variables', 'max_degree', 'gcd_monic', 'seconds')}), flush=True)
    return record


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--levels', default='6,7')
    ap.add_argument('--tag', default='extra_third_L0')
    ap.add_argument('--time-limit', type=int, default=0)
    ap.add_argument('--skip-point-check', action='store_true')
    args = ap.parse_args(argv)
    levels = [int(v) for v in args.levels.split(',')]
    assert set(levels) <= {6, 7} and levels and '/' not in args.tag and '..' not in args.tag
    def stop(signum, frame):
        raise TimeoutError('Requested internal time limit reached')
    if args.time_limit:
        signal.signal(signal.SIGALRM, stop)
        signal.alarm(args.time_limit)
    try:
        results = [run(n, args.tag, not args.skip_point_check) for n in levels]
        write_json(HERE/'runs'/f'{args.tag}.json', {'complete': True, 'results': results})
    finally:
        if args.time_limit:
            signal.alarm(0)


if __name__ == '__main__':
    main()
