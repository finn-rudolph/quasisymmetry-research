"""Direct exact-Q second transfers, without constructing nonlinear high jets.

Run only via swarm/sw run X33. All writes are under X33/runs.
The linearized cleared equations are evaluated on X24's Z3 chart; their
first/second couplings use only Z2/Z3 respectively. A full M19-symbol
response is included before quotienting the next first-transfer image.
An optional exact point check uses Model.residual with the complete Z5 chart.
These are fixed-level calculations, not a theorem for symbolic n.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from math import comb
import json
from pathlib import Path
import sys
import time

import sympy as sp
from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from model import Model, Series
sys.path.insert(0, 'swarm/M19')
from cart import Cart


def q(value):
    r = Fraction(str(value))
    return fmpq(r.numerator, r.denominator)


def nullspace(A):
    R, rank = A.rref()
    piv = [next(j for j in range(A.ncols()) if R[i, j]) for i in range(rank)]
    free = [j for j in range(A.ncols()) if j not in piv]
    K = fmpq_mat(A.ncols(), len(free))
    for k, j in enumerate(free):
        K[j, k] = 1
        for i, p in enumerate(piv):
            K[p, k] = -R[i, j]
    product = A*K
    assert all(product[i, j] == 0 for i in range(product.nrows()) for j in range(product.ncols()))
    return K, piv


def evaluate(poly, values):
    total = fmpq(0)
    for exponents, coefficient in poly.to_dict().items():
        term = coefficient
        for i, exponent in enumerate(exponents):
            if exponent:
                term *= values[i] ** exponent
        total += term
    return total


class Direct:
    def __init__(self, n):
        self.n = n
        self.S = Cart(n+2, p=None)
        chart = json.loads(Path('swarm/X24/runs/chart29_generic.json').read_text())
        self.chart = chart
        self.names = chart['parameters'][:9]
        self.C = fmpq_mpoly_ctx.get(self.names, ordering='degrevlex')
        self.zero, self.one = self.C.constant(0), self.C.constant(1)
        self.proxy = Model.__new__(Model)
        self.proxy.C, self.proxy.S, self.proxy.prime = self.C, self.S, 0
        self.proxy.stage = n+2
        self.proxy.X = [self.zero for _ in self.S.cols]
        for rec in chart['coefficients']:
            terms = {tuple(m[:9]): q(c) for m, c in rec['terms'] if not any(m[9:])}
            self.proxy.X[rec['column']] = self.C.from_dict(terms)
        # Only the third jet is needed in the linearized two-step couplings.
        self.low = self.proxy.unpack(3)
        self.symbols = {}
        self.powers = {}

    def symbol(self, level):
        if level in self.symbols:
            return self.symbols[level]
        M, piv, cols = self.proxy.symbol(level)
        nc, nr = len(cols), M.nrows()
        free = [j for j in range(nc) if j not in piv]
        K = fmpq_mat(nc, len(free))
        for k, j in enumerate(free):
            K[j, k] = 1
            for i, p in enumerate(piv):
                K[p, k] = -M[i, j]
        result = (M, piv, cols, K)
        self.symbols[level] = result
        return result

    def ccal(self, level):
        a = self.S.ccal_matrix([0, 0, 1], [0, -1, 2], level)
        return fmpq_mat([[int(v) for v in row] for row in a])

    def ppower(self, k, degree):
        """p^k to the needed order; only p1=x, p2 and p3 contribute."""
        key = (k, degree)
        if key in self.powers:
            return self.powers[key]
        R = Series(self.C, degree)
        p2 = {m: v for m, v in self.low['p'].items() if sum(m) == 2}
        p3 = {m: v for m, v in self.low['p'].items() if sum(m) == 3}
        result = {}
        # Choose j factors p2 and i factors p3 in (x+p2+p3)^k.
        for i in range(min(k, (degree-k)//2)+1):
            for j in range(min(k-i, degree-k-2*i)+1):
                term = {(k-i-j, 0, 0): self.C.constant(comb(k, i)*comb(k-i, j))}
                for _ in range(j): term = R.mul(term, p2)
                for _ in range(i): term = R.mul(term, p3)
                result = R.add(result, term)
        self.powers[key] = result
        return result

    def direction(self, level, values):
        cols = self.S.level_cols(level)
        assert len(cols) == len(values)
        return {int(i): self.C.constant(v) for i, v in zip(cols, values) if v}

    def coupling(self, direction, level):
        """Exact first variation of A=F E1, E2,E3,R=F Q at one level."""
        target = level-2
        R = Series(self.C, target+1)
        base = self.low
        B, p = base['B'], base['p']
        gp = R.grad(p)
        scale = lambda f, c: {m: c*v for m, v in f.items() if c*v}
        trim = lambda f, d: {m: v for m, v in f.items() if sum(m) <= d}
        C0, C1, C2 = [base['c'].get(k, self.zero) for k in range(3)]
        D0, D1 = [base['d'].get(k, self.zero) for k in range(2)]
        Cp = R.add({(0, 0, 0): C0}, scale(self.ppower(1, 2), C1), scale(self.ppower(2, 2), C2))
        Dp = R.add({(0, 0, 0): D0}, scale(self.ppower(1, 1), D1))
        Cprime = R.add({(0, 0, 0): C1}, scale(self.ppower(1, 1), 2*C2))
        F = R.dot(B, B, 2)
        J = R.curl(B)
        Ncross = R.cross(gp, B, 2)
        N = [R.add(R.mul(Cp, B[i], 2), Ncross[i]) for i in range(3)]
        dq, db, dc, dd = {}, [{}, {}, {}], {}, {}
        for col, value in direction.items():
            kind, lev, comp, mi = self.S.cols[col]
            if kind == 'p': dq[self.S.R.mons[mi]] = value
            elif kind == 'B': db[comp][self.S.R.mons[mi]] = value
            elif kind == 'c': dc[mi] = value
            else: dd[mi] = value
        dCp = R.add(R.mul(Cprime, dq, target),
                    *(scale(self.ppower(k, target), v) for k, v in dc.items() if k <= target))
        dDp = R.add(scale(trim(dq, target), D1),
                    *(scale(self.ppower(k, target), v) for k, v in dd.items() if k <= target))
        dF = scale(R.dot(B, db, target+1), 2)
        dg = R.grad(dq)
        cross1, cross2 = R.cross(dg, B, target), R.cross(gp, db, target)
        dN = [R.add(R.mul(dCp, B[i], target), R.mul(Cp, db[i], target),
                    cross1[i], cross2[i]) for i in range(3)]
        curlb = R.curl(db)
        dA = [R.add(R.mul(dF, J[i], target), R.mul(F, curlb[i], target), dN[i],
                    R.mul(R.mul(dDp, F, target), B[i], target),
                    R.mul(R.mul(Dp, dF, target), B[i], target),
                    R.mul(R.mul(Dp, F, target), db[i], target)) for i in range(3)]
        dQ = R.add(R.dot(dN, R.grad(F), target), R.dot(N, R.grad(dF), target))
        dE3 = R.add(R.dot(db, gp, target+1), R.dot(B, dg, target+1))
        values = {'E1': dA, 'E2': R.div(db), 'E3': dE3, 'Q': dQ}
        out = []
        for ri in self.S.level_rows(level):
            kind, _, comp, mi = self.S.rows[ri]
            v = values[kind][comp] if kind == 'E1' else values[kind]
            out.append(v.get(self.S.R.mons[mi], self.zero))
        return out

    def first(self, level):
        """Full symbol kernel and its first coupling/compatibility matrices."""
        _, _, cols, K = self.symbol(level)
        coupled = []
        for j in range(K.ncols()):
            d = self.direction(level, [K[i, j] for i in range(K.nrows())])
            row = self.coupling(d, level+1)
            assert all(v.is_constant() for v in row), 'First transfer depends on third jet'
            coupled.append([v.coefficient(0) if v else fmpq(0) for v in row])
        H = fmpq_mat(coupled).transpose()
        T = self.ccal(level+1)*H
        junk, piv = nullspace(T)
        assert len(piv) == level and junk.ncols() == 7, (level, len(piv), junk.ncols())
        return K, H, T, junk

    def second(self):
        n = self.n
        K, first_coupling, T, junk = self.first(n)
        _, _, Tnext, _ = self.first(n+1)
        quotient, _ = nullspace(Tnext.transpose())
        L = quotient.transpose()
        assert L.nrows() == comb(n, 2)-(n+1)
        Mn1, pivn1, colsn1, _ = self.symbol(n+1)
        nc1, nr1 = len(colsn1), Mn1.nrows()
        combined = K*junk
        H = first_coupling*junk
        matrix = [[self.zero for _ in range(7)] for _ in range(L.nrows())]
        Ccal = self.ccal(n+2)
        direct_transform = L*Ccal
        directions = []
        for j in range(7):
            v = self.direction(n, [combined[i, j] for i in range(combined.nrows())])
            response = [fmpq(0) for _ in range(nc1)]
            for i, pivot in enumerate(pivn1):
                response[pivot] = -sum((Mn1[i, nc1+k]*H[k, j] for k in range(nr1)), fmpq(0))
            # This is the entire symbol equation, not only its chosen rows.
            assert all(sum((Mn1[i, nc1+k]*H[k, j] for k in range(nr1)), fmpq(0))
                       +sum((Mn1[i, k]*response[k] for k in range(nc1)), fmpq(0)) == 0
                       for i in range(nr1)), ('first response does not solve', n, j)
            v.update(self.direction(n+1, response))
            directions.append(v)
            image = self.coupling(v, n+2)
            for i in range(L.nrows()):
                matrix[i][j] = sum((direct_transform[i, k]*image[k] for k in range(len(image))
                                    if direct_transform[i, k]), self.zero)
                assert matrix[i][j].total_degree() <= 1
        return matrix, directions, {'first_rank': n, 'next_first_rank': n+1,
                                    'junk_dimension': 7, 'quotient_rows': L.nrows()}

    def check_model(self, direction, point):
        """An independent full nonlinear finite-difference check at exact Q data."""
        small = fmpq_mpoly_ctx.get(['audit_dummy'], ordering='degrevlex')
        proxy = Model.__new__(Model)
        proxy.C, proxy.S, proxy.prime, proxy.stage = small, self.S, 0, self.n+2
        proxy.X = [small.constant(evaluate(v, point)) for v in self.proxy.X]
        before = proxy.residual(self.n+2)
        for col, v in direction.items():
            proxy.X[col] += small.constant(evaluate(v, point))
        after = proxy.residual(self.n+2)
        predicted = self.coupling(direction, self.n+2)
        assert [v.coefficient(0) if v else fmpq(0) for v in (a-b for a, b in zip(after, before))] == [evaluate(v, point) for v in predicted]
        return True


def const_kernel(matrix, C):
    stacked = []
    for row in matrix:
        dd = [v.to_dict() for v in row]
        monomials = set().union(*(set(d) for d in dd))
        stacked.extend([[d.get(m, 0) for d in dd] for m in monomials])
    K, _ = nullspace(fmpq_mat(stacked))
    for j in range(K.ncols()):
        assert all(sum((K[k, j]*row[k] for k in range(len(row))), C.constant(0)) == 0 for row in matrix)
    return K


def minor_at(matrix, values, size):
    A = fmpq_mat([[evaluate(v, values) for v in row] for row in matrix])
    _, columns = nullspace(A)
    assert len(columns) >= size
    columns = columns[:size]
    B = fmpq_mat([[A[i, j] for j in columns] for i in range(A.nrows())])
    _, rows = nullspace(B.transpose())
    return rows[:size], columns, len(columns)


def symbolic_minor(matrix, rows, columns, symbols):
    def conv(f):
        return sp.Poly.from_dict({m: sp.Rational(str(c)) for m, c in f.to_dict().items()}, *symbols).as_expr()
    selected = sp.Matrix([[conv(matrix[i][j]) for j in columns] for i in rows])
    return sp.factor(selected.det(method='domain-ge'))


def run_level(n, check, prefix, check_all=False):
    started = time.time()
    D = Direct(n)
    matrix, directions, stats = D.second()
    C = D.C
    kernel = const_kernel(matrix, C)
    assert kernel.ncols() >= 1, 'Expected persistent pressure tail is absent'
    active = sorted(set(j for row in matrix for v in row for j, degree in enumerate(v.degrees()) if degree > 0))
    names = [D.names[j] for j in active]
    small = fmpq_mpoly_ctx.get(names, ordering='degrevlex')
    reduced = [[small.from_dict({tuple(m[j] for j in active): c for m, c in v.to_dict().items()}) for v in row] for row in matrix]
    matrix_record = {'format': 'X33 direct second-transfer rational matrix v1',
                     'n': n, 'variables': names, 'matrix': [[str(v) for v in row] for row in reduced],
                     'constant_kernel': [[str(kernel[i, j]) for j in range(kernel.ncols())] for i in range(kernel.nrows())],
                     'definition': 'Left quotient of first-transfer image at n+2, applied to full level-n junk response.',
                     'stats': stats, 'scope': 'Fixed generic rational second jet; exact fixed n only.'}
    basepath = HERE/'runs'/f'{prefix}_n{n}'
    Path(str(basepath)+'.matrix.json').write_text(json.dumps(matrix_record, indent=2)+'\n')
    print('MATRIX', n, json.dumps(stats), 'variables', names, 'seconds', round(time.time()-started, 3), flush=True)
    symbols = tuple(sp.Symbol(name) for name in names)
    point = [fmpq(0) for _ in names]
    rows, columns, _ = minor_at(reduced, point, 6)
    determinant = symbolic_minor(reduced, rows, columns, symbols)
    result = {**stats, 'n': n, 'variables': names, 'matrix_file': basepath.name+'.matrix.json',
              'constant_kernel_dimension': kernel.ncols(), 'rank_upper_bound': 7-kernel.ncols(),
              'selected_six_rows': rows, 'selected_six_columns': columns,
              'selected_six_determinant': str(determinant), 'rank_at_origin': 6}
    # Test the known n=6 divisor at higher n without assuming it persists.
    if 'k3_6' in names and 'k3_7' in names:
        aa, bb = symbols[names.index('k3_6')], symbols[names.index('k3_7')]
        divisor = aa-4*bb-42
        quotient, remainder = sp.div(sp.Poly(determinant, *symbols), sp.Poly(divisor, *symbols))
        result['known_n6_divisor'] = str(divisor)
        result['six_minor_divisible_by_known_divisor'] = remainder.is_zero
        result['six_minor_divisor_quotient'] = str(quotient.as_expr())
        if remainder.is_zero:
            substitute = list(small.gens())
            substitute[names.index('k3_6')] = 4*small.gen(names.index('k3_7'))+42
            restricted_polynomials = [[v.compose(*substitute) for v in row] for row in reduced]
            restricted_kernel = const_kernel(restricted_polynomials, small)
            _, independent_columns = nullspace(restricted_kernel)
            assert len(independent_columns) == restricted_kernel.ncols()
            assert restricted_kernel.ncols() == 2
            restricted_vectors = [[str(restricted_kernel[i, j]) for i in range(restricted_kernel.nrows())]
                                  for j in range(restricted_kernel.ncols())]
            result['constant_kernel_on_known_divisor'] = restricted_vectors
            result['constant_kernel_dimension_on_known_divisor'] = restricted_kernel.ncols()
            result['pointwise_rank_upper_bound_on_known_divisor'] = 7-restricted_kernel.ncols()
            matrix_record['constant_kernel_on_known_divisor_columns'] = restricted_vectors
            if n in (6, 7, 8):
                expected = [[0, 0, 0, 0, 0, 1, 0], [comb(n, 2), n, 1, 0, 0, 0, 0]]
                for vector in expected:
                    assert all(sum((vector[j]*row[j] for j in range(7)), small.constant(0)) == 0
                               for row in restricted_polynomials)
                result['explicit_kernel_on_known_divisor'] = expected
                matrix_record['explicit_kernel_on_known_divisor'] = expected
            Path(str(basepath)+'.matrix.json').write_text(json.dumps(matrix_record, indent=2)+'\n')
            M = sp.Matrix([[sp.Poly.from_dict({m: sp.Rational(str(c)) for m, c in v.to_dict().items()}, *symbols).as_expr()
                            for v in row] for row in reduced])
            restricted = M.subs(aa, 4*bb+42)
            _, piv = restricted.rref(simplify=False)
            result['rank_over_function_field_on_known_divisor'] = len(piv)
            onpoint = [fmpq(42) if name == 'k3_6' else fmpq(0) for name in names]
            r5, c5, _ = minor_at(reduced, onpoint, 5)
            d5 = sp.factor(symbolic_minor(reduced, r5, c5, symbols).subs(aa, 4*bb+42))
            result.update({'selected_five_rows': r5, 'selected_five_columns': c5,
                           'selected_five_determinant_on_divisor': str(d5)})
    if check_all:
        points = [[fmpq(0) for _ in range(9)]]
        points.extend([[fmpq(int(j == k)) for j in range(9)] for k in range(9)])
        for i, trial in enumerate(points):
            for direction in directions:
                assert D.check_model(direction, trial)
            print('INTERPOLATION', n, 'point', i, 'directions', len(directions), flush=True)
        result['full_Model_affine_interpolation_certificate'] = {
            'verified': True, 'field': 'Q', 'affine_parameters': D.names,
            'points': 'origin and each of the nine unit coordinate vectors',
            'point_count': 10, 'junk_response_directions': 7,
            'exact_vector_comparisons': 70,
            'degree_argument': 'High variation starts at weight n-1; rows have weight <=n+1. Coupling depends only on Z3 and is affine in its nine parameters. Responses are constant.'}
    elif check:
        trial = [fmpq(j-3) for j in range(9)]
        result['full_Model_exact_Q_finite_difference_check'] = D.check_model(directions[0], trial)
    result['seconds'] = round(time.time()-started, 3)
    result['limits'] = 'No symbolic-n assertion. Selected minors and exact polynomial identities determine only their stated rank patches.'
    Path(str(basepath)+'.json').write_text(json.dumps(result, indent=2)+'\n')
    assert len(Path(str(basepath)+'.json').read_bytes()) < 1800000
    assert len(Path(str(basepath)+'.matrix.json').read_bytes()) < 1800000
    print('RESULT', json.dumps(result), flush=True)
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--levels', default='6,7,8')
    ap.add_argument('--tag', default='transfer_direct')
    ap.add_argument('--check-model', action='store_true')
    ap.add_argument('--check-model-all', action='store_true',
                    help='Certify every response by exact affine interpolation at origin plus nine unit third-jet points.')
    args = ap.parse_args()
    assert '/' not in args.tag and '..' not in args.tag
    levels = [int(v) for v in args.levels.split(',')]
    assert all(n >= 6 for n in levels)
    for n in levels:
        run_level(n, args.check_model, args.tag, args.check_model_all)


if __name__ == '__main__':
    main()
