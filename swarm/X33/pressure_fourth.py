"""One-column fourth transfer of the n=6 pressure tail, exactly over Q.

Run only through swarm/sw run X33, with the root's single-heavy-job slot.
This uses all 29 Z5 chart parameters in the full linearized cleared
equations; no higher-jet cancellation is assumed. It constructs X24's
explicit tail through level8, solves its level9 response with constants,
and quotients the level10 forcing by T9 and the six-dimensional M8 image.
The resulting 13 numerators describe only the L!=0 pressure coefficient.
They are not the inhomogeneous stage10 compatibility equations.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from math import comb
import json
from pathlib import Path
import signal
import sys
import time

import sympy as sp
from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from model import Model, Series
from transfer_direct import Direct, nullspace, evaluate, q
from second_transfer import write_json
sys.path.insert(0, 'swarm/M19')
from cart import Cart


class PressureFourth:
    symbol = Direct.symbol
    ccal = Direct.ccal

    def __init__(self):
        self.n = 6
        self.S = Cart(10, p=None)
        self.chart = json.loads(Path('swarm/X24/runs/chart29_generic.json').read_text())
        self.names = self.chart['parameters'][:]
        self.C = fmpq_mpoly_ctx.get(self.names, ordering='degrevlex')
        self.zero, self.one = self.C.constant(0), self.C.constant(1)
        self.proxy = Model.__new__(Model)
        self.proxy.C, self.proxy.S, self.proxy.prime = self.C, self.S, 0
        self.proxy.stage = 10
        self.proxy.X = [self.zero for _ in self.S.cols]
        for record in self.chart['coefficients']:
            self.proxy.X[record['column']] = self.C.from_dict({tuple(m): q(c) for m, c in record['terms']})
        self.low = self.proxy.unpack(5)
        self.symbols, self.powers = {}, {}
        self.column = {}
        for j, (kind, level, component, mi) in enumerate(self.S.cols):
            monomial = self.S.R.mons[mi] if kind in ('p', 'B') else mi
            self.column[(kind, level, component, monomial)] = j
        self.base = self.base_quantities()

    def scale(self, field, coefficient):
        return {m: coefficient * value for m, value in field.items() if coefficient * value}

    def ppower(self, k, degree):
        key = (k, degree)
        if key in self.powers:
            return self.powers[key]
        if degree < k:
            return {}
        R = Series(self.C, degree)
        remainder = {m: value for m, value in self.low['p'].items() if sum(m) >= 2}
        result = {}
        # (x+r)^k, r=O(|x|^2). Starting with the large x power avoids
        # expanding irrelevant low powers to the full spatial degree.
        for j in range(min(k, degree-k) + 1):
            term = {(k-j, 0, 0): self.C.constant(comb(k, j))}
            for _ in range(j):
                term = R.mul(term, remainder)
            result = R.add(result, term)
        self.powers[key] = result
        return result

    def profile(self, coefficients, degree, derivative=False):
        R = Series(self.C, degree)
        terms = []
        for k, value in coefficients.items():
            if derivative:
                if k:
                    terms.append(self.scale(self.ppower(k-1, degree), k*value))
            else:
                terms.append(self.scale(self.ppower(k, degree), value))
        return R.add(*terms)

    def base_quantities(self):
        R = Series(self.C, 4)
        B, p = self.low['B'], self.low['p']
        Cp = self.profile(self.low['c'], 4)
        Dp = self.profile(self.low['d'], 4)
        Cprime = self.profile(self.low['c'], 4, derivative=True)
        Dprime = self.profile(self.low['d'], 4, derivative=True)
        F = R.dot(B, B)
        gp = R.grad(p)
        cross = R.cross(gp, B)
        N = [R.add(R.mul(Cp, B[j]), cross[j]) for j in range(3)]
        return {'B': B, 'p': p, 'Cp': Cp, 'Dp': Dp, 'Cprime': Cprime,
                'Dprime': Dprime, 'F': F, 'gp': gp, 'N': N,
                'J': R.curl(B), 'gF': R.grad(F)}

    def coupling(self, direction, level):
        """Full product-rule variation, with sufficient Z5 coefficients."""
        target = level-2
        R = Series(self.C, target+1)
        B, F = self.base['B'], self.base['F']
        dq, db, gamma, delta = {}, [{}, {}, {}], {}, {}
        for column, value in direction.items():
            kind, _, component, mi = self.S.cols[column]
            if kind == 'p':
                dq[self.S.R.mons[mi]] = value
            elif kind == 'B':
                db[component][self.S.R.mons[mi]] = value
            elif kind == 'c':
                gamma[mi] = value
            else:
                delta[mi] = value
        dCp = R.add(R.mul(self.base['Cprime'], dq, target),
                    *(self.scale(self.ppower(k, target), value) for k, value in gamma.items() if k <= target))
        dDp = R.add(R.mul(self.base['Dprime'], dq, target),
                    *(self.scale(self.ppower(k, target), value) for k, value in delta.items() if k <= target))
        dF = self.scale(R.dot(B, db, target+1), 2)
        dg = R.grad(dq)
        cross1 = R.cross(dg, B, target)
        cross2 = R.cross(self.base['gp'], db, target)
        dN = [R.add(R.mul(dCp, B[j], target), R.mul(self.base['Cp'], db[j], target),
                    cross1[j], cross2[j]) for j in range(3)]
        curlb = R.curl(db)
        dA = [R.add(R.mul(dF, self.base['J'][j], target), R.mul(F, curlb[j], target), dN[j],
                    R.mul(R.mul(dDp, F, target), B[j], target),
                    R.mul(R.mul(self.base['Dp'], dF, target), B[j], target),
                    R.mul(R.mul(self.base['Dp'], F, target), db[j], target)) for j in range(3)]
        dR = R.add(R.dot(dN, self.base['gF'], target), R.dot(self.base['N'], R.grad(dF), target))
        dE3 = R.add(R.dot(db, self.base['gp'], target+1), R.dot(B, dg, target+1))
        fields = {'E1': dA, 'E2': R.div(db), 'E3': dE3, 'Q': dR}
        result = []
        for row in self.S.level_rows(level):
            kind, _, component, mi = self.S.rows[row]
            field = fields[kind][component] if kind == 'E1' else fields[kind]
            result.append(field.get(self.S.R.mons[mi], self.zero))
        return result

    def explicit_tail(self):
        n = 6
        R = Series(self.C, 9)
        pressure = self.ppower(n, 9)
        magnetic = [R.neg(R.mul(self.ppower(n, 8), field, 8)) for field in self.low['B']]
        gamma = {n-1+j: (n-j)*value for j, value in self.low['c'].items() if n+j <= 9}
        delta = {n-1+j: -n*self.low['c'].get(j, self.zero)-j*self.low['d'].get(j, self.zero)
                 for j in range(3)}
        direction = {}
        for column, (kind, level, component, mi) in enumerate(self.S.cols):
            if level < 6 or level > 9:
                continue
            if kind == 'p':
                value = pressure.get(self.S.R.mons[mi], self.zero)
            elif kind == 'B':
                value = magnetic[component].get(self.S.R.mons[mi], self.zero)
            elif kind == 'c':
                value = gamma.get(mi, self.zero)
            else:
                value = delta.get(mi, self.zero)
            if value:
                direction[column] = value
        H = {(8, 0, 0): self.C.constant(fmpq(-25, 28)),
             (7, 1, 0): self.C.constant(fmpq(-20, 7)),
             (7, 0, 1): self.C.constant(fmpq(-10, 7))}
        correction_B = [R.d(H, 2), self.scale(R.d(H, 0), fmpq(-2, 5)),
                        self.scale(R.d(H, 0), fmpq(-1, 5))]
        correction_p = R.add(R.neg(H), {(8, 0, 0): self.C.constant(fmpq(-1, 14))})
        for monomial, value in correction_p.items():
            column = self.column[('p', 8, 0, monomial)]
            direction[column] = direction.get(column, self.zero)+value
        for component, field in enumerate(correction_B):
            for monomial, value in field.items():
                column = self.column[('B', 8, component, monomial)]
                direction[column] = direction.get(column, self.zero)+value
        return direction

    def complete_nine(self, direction):
        forcing = self.coupling(direction, 9)
        M, pivots, columns, _ = self.symbol(9)
        nc, nr = len(columns), len(forcing)
        response = [self.zero for _ in columns]
        for row, pivot in enumerate(pivots):
            response[pivot] = -sum((M[row, nc+j]*forcing[j] for j in range(nr) if M[row, nc+j]), self.zero)
        for row in range(nr):
            check = sum((M[row, nc+j]*forcing[j] for j in range(nr) if M[row, nc+j]), self.zero)
            check += sum((M[row, j]*response[j] for j in range(nc) if M[row, j]), self.zero)
            assert not check, ('Level9 forcing not in symbol image', row)
        for column, value in zip(columns, response):
            if value:
                direction[column] = direction.get(column, self.zero)+value
        return direction, forcing, response

    def reference_point(self):
        reference = json.loads(Path('swarm/X24/runs/rational_generic_Z5.json').read_text())
        point = [None]*len(self.names)
        for record in self.chart['coefficients']:
            if len(record['terms']) != 1:
                continue
            monomial, coefficient = record['terms'][0]
            if sum(monomial) == 1 and coefficient == '1':
                j = monomial.index(1)
                point[j] = q(reference['values'][record['column']])
        assert all(value is not None for value in point), 'Chart inverse did not recover reference coordinates'
        for record in self.chart['coefficients']:
            assert evaluate(self.proxy.X[record['column']], point) == q(reference['values'][record['column']])
        return point

    def check_full_model(self, direction, point, level):
        ctx = fmpq_mpoly_ctx.get(['audit_dummy'], ordering='degrevlex')
        proxy = Model.__new__(Model)
        proxy.C, proxy.S, proxy.prime, proxy.stage = ctx, self.S, 0, 10
        proxy.X = [ctx.constant(evaluate(value, point)) for value in self.proxy.X]
        before = proxy.residual(level)
        for column, value in direction.items():
            proxy.X[column] += ctx.constant(evaluate(value, point))
        after = proxy.residual(level)
        predicted = self.coupling(direction, level)
        assert [value.coefficient(0) if value else fmpq(0) for value in (a-b for a, b in zip(after, before))] == [evaluate(value, point) for value in predicted]
        return True


def determinant(matrix, ctx):
    n = len(matrix)
    if n == 0:
        return ctx.constant(1)
    states = {(): ctx.constant(1)}
    for column in range(n):
        new = {}
        for subset, value in states.items():
            for row in range(n):
                if row in subset or not matrix[row][column]:
                    continue
                sign = -1 if sum(old > row for old in subset) % 2 else 1
                key = tuple(sorted(subset+(row,)))
                new[key] = new.get(key, ctx.constant(0))+sign*value*matrix[row][column]
        states = {key: value for key, value in new.items() if value}
    return states.get(tuple(range(n)), ctx.constant(0))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--tag', default='pressure_fourth_Q')
    ap.add_argument('--time-limit', type=int, default=0)
    ap.add_argument('--skip-point-check', action='store_true')
    args = ap.parse_args(argv)
    assert '/' not in args.tag and '..' not in args.tag
    output = HERE/'runs'
    started = time.time()
    report = {'format': 'X33 pressure fourth-transfer exact-Q probe v1', 'status': 'running',
              'scope': 'n6 pressure tail tested atstage10, off L only. Coefficient column, not full inhomogeneous equations.'}
    phase = 'initializing'
    def checkpoint():
        report['phase'] = phase
        report['seconds'] = round(time.time()-started, 3)
        write_json(output/f'{args.tag}.json', report)
    def stop(signum, frame):
        raise TimeoutError('Internal time limit reached')
    if args.time_limit:
        signal.signal(signal.SIGALRM, stop)
        signal.alarm(args.time_limit)
    try:
        D = PressureFourth()
        for level in (3, 4, 5):
            assert not any(D.proxy.residual(level)), 'Z5 chart identity failure'
        phase = 'explicit tail'
        direction = D.explicit_tail()
        for level in (6, 7, 8):
            assert not any(D.coupling(direction, level)), ('Explicit tail failed', level)
        direction, forcing9, response9 = D.complete_nine(direction)
        assert not any(D.coupling(direction, 9)), 'Completed level9 tail failed'
        report['all_linearized_rows_through9_zero'] = True
        report['level9_forcing_terms'] = sum(len(poly) for poly in forcing9)
        report['level9_response_terms'] = sum(len(poly) for poly in response9)
        print('PRESSURE_TAIL_VERIFIED_THROUGH9', report['level9_forcing_terms'], report['level9_response_terms'], flush=True)
        phase = 'stage10 forcing'
        raw = D.coupling(direction, 10)
        Ccal = D.ccal(10)
        phi = [sum((Ccal[i, j]*raw[j] for j in range(len(raw)) if Ccal[i, j]), D.zero)
               for i in range(Ccal.nrows())]
        assert len(phi) == 28
        report['raw_phi_terms'] = sum(len(poly) for poly in phi)
        report['raw_phi_active_variables'] = sorted({D.names[j] for poly in phi for j, degree in enumerate(poly.degrees()) if degree > 0})
        write_json(output/f'{args.tag}.forcing.json', {'variables': D.names, 'phi28': [str(poly) for poly in phi]})
        phase = 'quotient by late tails'
        late = Direct(8)
        M8, _, _ = late.second()
        _, _, T9, _ = late.first(9)
        quotient, _ = nullspace(T9.transpose())
        quotient = quotient.transpose()
        assert quotient.nrows() == 19 and quotient.ncols() == 28
        image = [sum((quotient[i, j]*phi[j] for j in range(28) if quotient[i, j]), D.zero) for i in range(19)]
        matrix = [[D.C.from_dict({tuple(m)+(0,)*20: c for m, c in poly.to_dict().items()}) for poly in row] for row in M8]
        certificate = json.loads((HERE/'runs/transfer_direct_n8.json').read_text())
        rows, columns = certificate['selected_six_rows'], certificate['selected_six_columns']
        assert len(rows) == len(columns) == 6
        square = [[matrix[i][j] for j in columns] for i in rows]
        det = determinant(square, D.C)
        a = D.names.index('k3_6')
        b = D.names.index('k3_7')
        L = D.C.gen(a)-4*D.C.gen(b)-42
        W = 216-8*D.C.gen(a)+16*D.C.gen(b)
        coefficient = det.derivative(a)
        assert coefficient and coefficient.is_constant() and det == coefficient*L
        adj = [[D.zero for _ in range(6)] for _ in range(6)]
        for j in range(6):
            for i in range(6):
                minor = [[square[r][c] for c in range(6) if c != j] for r in range(6) if r != i]
                adj[j][i] = (-1 if (i+j)%2 else 1)*determinant(minor, D.C)
        for i in range(6):
            for j in range(6):
                assert sum((square[i][k]*adj[k][j] for k in range(6)), D.zero) == (det if i == j else D.zero)
        numerator_solution = [sum((adj[j][i]*image[rows[i]] for i in range(6)), D.zero) for j in range(6)]
        remaining = [i for i in range(19) if i not in rows]
        numerators = [det*image[i]-sum((matrix[i][columns[j]]*numerator_solution[j] for j in range(6)), D.zero)
                      for i in remaining]
        assert len(numerators) == 13
        support = sorted({j for poly in numerators for j, degree in enumerate(poly.degrees()) if degree > 0})
        report.update({'quotient_dimensions': [28, 19, 13], 'M8_minor': str(det),
                       'numerator_terms': sum(len(poly) for poly in numerators),
                       'numerator_max_degree': max((int(poly.total_degree()) for poly in numerators if poly), default=0),
                       'numerator_active_variables': [D.names[j] for j in support],
                       'all_higher_chart_dependence_cancelled': all(D.names[j].startswith('k3_') for j in support),
                       'nonzero_numerators': sum(bool(poly) for poly in numerators)})
        write_json(output/f'{args.tag}.numerators.json', {'variables': D.names, 'L': str(L), 'W': str(W),
                    'minor': str(det), 'quotient_rows': remaining, 'numerators': [str(poly) for poly in numerators],
                    'meaning': 'The reduced pressure-coefficient column is numerators/minor, on L!=0.'})
        phase = 'reference and independent point checks'
        point = D.reference_point()
        values = [evaluate(poly, point) for poly in numerators]
        assert any(values), 'Contradicts X24 finite-type reference certificate; inspect implementation'
        report['reference_L'] = str(evaluate(L, point))
        report['reference_W'] = str(evaluate(W, point))
        report['reference_nonzero_numerators'] = sum(bool(value) for value in values)
        report['reference_numerator_values'] = [str(value) for value in values]
        if not args.skip_point_check:
            report['full_Model_Q_finite_difference_check_levels9_10'] = all(D.check_full_model(direction, point, level) for level in (9, 10))
        phase = 'factorization'
        # Include L and W variables even if a remarkable cancellation removes
        # them from the coefficient, so subsequent comparisons are meaningful.
        support = sorted(set(support) | {a, b})
        symbols = tuple(sp.Symbol(D.names[j]) for j in support)
        def sympoly(poly):
            return sp.Poly.from_dict({tuple(m[j] for j in support): sp.Rational(str(c)) for m, c in poly.to_dict().items()},
                                    *symbols, domain=sp.QQ)
        gcd = None
        factors = []
        for i, poly in enumerate(numerators):
            if not poly:
                factors.append({'row': remaining[i], 'zero': True})
                continue
            polynomial = sympoly(poly)
            gcd = polynomial.monic() if gcd is None else sp.gcd(gcd, polynomial).monic()
            content, fac = sp.factor_list(polynomial)
            factors.append({'row': remaining[i], 'content': str(content),
                            'factors': [[str(f.as_expr()), int(power)] for f, power in fac]})
        report['gcd_of_nonzero_numerators'] = str(gcd.as_expr()) if gcd is not None else '0'
        write_json(output/f'{args.tag}.factors.json', {'variables': [D.names[j] for j in support],
                    'L': str(sympoly(L).as_expr()), 'W': str(sympoly(W).as_expr()),
                    'gcd_monic': report['gcd_of_nonzero_numerators'], 'factors': factors,
                    'caution': 'A gcd alone does not describe the joint zero locus; additional codimension>=2 zeros may remain.'})
        report['status'] = 'completed exact-Q coefficient extraction; zero set and consequences require interpretation'
        phase = 'complete'
        checkpoint()
    except TimeoutError as exc:
        report['status'] = 'timeout; no conclusion for unfinished phases'
        report['error'] = str(exc)
        checkpoint()
    except Exception as exc:
        report['status'] = 'failed; inspect preceding exact checks'
        report['error'] = repr(exc)
        checkpoint()
        raise
    finally:
        if args.time_limit:
            signal.alarm(0)


if __name__ == '__main__':
    main()
