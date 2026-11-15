"""Exact modular rank certificate for a rational fixed-support Bezout map.

Run only through swarm/sw run X29. Production RREF is a HEAVY job and
must be scheduled by root. The --self-test uses only tiny matrices.
No characteristic-zero upper rank is inferred from a deficient mod-p rank.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import time

from flint import fmpq_mpoly, fmpq_mpoly_ctx, nmod_mat, nmod_mpoly, nmod_mpoly_ctx
from modular_bezout import read_chunks
from artifacts import equations, read_json

OUT = Path('swarm/X29/runs')


def ordered(monomials):
    return sorted((tuple(map(int, m)) for m in monomials), key=lambda m: (sum(m), m))


def build_matrix(polys, supports, prime):
    nvars = polys[0].context().nvars() if hasattr(polys[0], 'context') else len(next(iter(supports[0])))
    # Some multipliers may be zero, so infer exponent length from an input
    # monomial if the first support is empty.
    if not supports[0]:
        nvars = len(next(iter(polys[0].to_dict())))
    rowset = {(0,)*nvars}
    columns = []
    entries = []
    denominators = set()
    coefficient_count = 0
    for i, (poly, support) in enumerate(zip(polys, supports)):
        reduced = []
        for monomial, coefficient in poly.to_dict().items():
            num, den = int(coefficient.numerator), int(coefficient.denominator)
            denominators.add(den)
            if den % prime == 0:
                raise ValueError('Prime divides a rational input denominator')
            reduced.append((tuple(map(int, monomial)), num*pow(den, -1, prime) % prime))
            coefficient_count += 1
        for monomial in ordered(support):
            col = len(columns)
            columns.append((i, monomial))
            for term, coefficient in reduced:
                product = tuple(a+b for a, b in zip(monomial, term))
                rowset.add(product)
                if coefficient:
                    entries.append((product, col, coefficient))
    rows = ordered(rowset)
    rowindex = {m: j for j, m in enumerate(rows)}
    A = nmod_mat(len(rows), len(columns), prime)
    for monomial, col, coefficient in entries:
        A[rowindex[monomial], col] = coefficient
    guard = dict(all_input_denominators_coprime_to_prime=True,
                 rational_input_coefficients=coefficient_count,
                 distinct_denominators=len(denominators),
                 maximum_denominator_bits=max(d.bit_length() for d in denominators),
                 nonzero_matrix_entries=len(entries))
    return A, rows, columns, guard


def pivots_from_rref(reduced, rank, ncols):
    pivots = []
    cursor = 0
    for i in range(rank):
        while cursor < ncols and not reduced[i, cursor]:
            cursor += 1
        assert cursor < ncols
        pivots.append(cursor)
        cursor += 1
    return pivots


def rank_certificate(A, prime, checkpoint=lambda state: None, left_kernel_max=128):
    nrows, ncols = A.nrows(), A.ncols()
    reduced, rank = A.rref()
    pivot_cols = pivots_from_rref(reduced, rank, ncols)
    del reduced
    checkpoint(dict(phase='rref_complete', rank_mod_prime=rank,
                    pivot_column_indices=pivot_cols))
    if rank == nrows:
        pivot_rows = list(range(nrows))
        left_basis = []
        left_complete = True
    elif rank:
        # A restricted to its pivot columns has full column rank. RREF of
        # its transpose identifies independent ORIGINAL rows.
        transpose = nmod_mat([[A[i, j] for i in range(nrows)] for j in pivot_cols], prime)
        reduced, checkrank = transpose.rref()
        assert checkrank == rank
        pivot_rows = pivots_from_rref(reduced, rank, nrows)
        pivot_row_set = set(pivot_rows)
        free_rows = [i for i in range(nrows) if i not in pivot_row_set]
        left_basis = []
        for free in free_rows[:left_kernel_max]:
            vector = {free: 1}
            for i, pivot in enumerate(pivot_rows):
                coefficient = -int(reduced[i, free]) % prime
                if coefficient:
                    vector[pivot] = coefficient
            left_basis.append(dict(free_original_row=free,
                                   entries=[[j, vector[j]] for j in sorted(vector)],
                                   constant_rhs_pairing=vector.get(0, 0)))
        left_complete = len(left_basis) == len(free_rows)
        del transpose, reduced
    else:
        pivot_rows = []
        left_basis = [dict(free_original_row=i, entries=[[i, 1]],
                           constant_rhs_pairing=int(i == 0)) for i in range(min(nrows, left_kernel_max))]
        left_complete = len(left_basis) == nrows
    checkpoint(dict(phase='independent_rows_selected', rank_mod_prime=rank,
                    pivot_row_indices=pivot_rows, pivot_column_indices=pivot_cols,
                    left_nullity_mod_prime=nrows-rank,
                    left_kernel_basis_sparse=left_basis,
                    left_kernel_basis_complete=left_complete))
    if rank:
        minor = nmod_mat([[A[i, j] for j in pivot_cols] for i in pivot_rows], prime)
        determinant = int(minor.det())
        assert determinant
        del minor
    else:
        determinant = 1
    return dict(rank_mod_prime=rank, Q_rank_lower_bound=rank,
                pivot_row_indices=pivot_rows, pivot_column_indices=pivot_cols,
                determinant_mod_prime=determinant, minor_size=rank,
                left_nullity_mod_prime=nrows-rank,
                left_kernel_basis_sparse=left_basis,
                left_kernel_basis_complete=left_complete,
                left_kernel_derivation='Kernel of transpose of independent pivot columns; these span the full column space at this prime.',
                full_row_rank_Q_certified=(rank == nrows),
                Q_unit_ideal_certified=(rank == nrows),
                proof_scope=('The rational Bezout map is onto: a rational identity sum h_i*f_i=1 exists on this fixed support.'
                             if rank == nrows else
                             'Only a rational rank lower bound. No Q inconsistency, Q non-unit conclusion, or Q rank upper bound follows.'))


def write_metadata(stem, data):
    text = json.dumps(data, indent=2)
    if len(text) <= 1900000:
        Path(str(stem)+'.json').write_text(text)
        return
    # Deterministic index data can be reconstructed losslessly from chunks.
    tiny = dict(data)
    for key in ('row_monomials', 'columns', 'left_kernel_basis_sparse'):
        if key not in tiny:
            continue
        values = tiny.pop(key)
        paths = []
        chunk = []
        size = 0
        for value in values:
            amount = len(json.dumps(value))
            if chunk and size+amount > 1400000:
                path = f'{stem}.{key}_{len(paths)}.json'
                Path(path).write_text(json.dumps(chunk)); paths.append(path)
                chunk, size = [], 0
            chunk.append(value); size += amount
        if chunk:
            path = f'{stem}.{key}_{len(paths)}.json'
            Path(path).write_text(json.dumps(chunk)); paths.append(path)
        tiny[key+'_files'] = paths
    Path(str(stem)+'.json').write_text(json.dumps(tiny, indent=2))


def self_test():
    C = fmpq_mpoly_ctx.get(['x', 'y'], ordering='degrevlex')
    reports = []
    for prime in (32003, 32009):
        # y*x - (x*y-1)=1, with exactly the saved support convention.
        polys = [fmpq_mpoly('x', C), fmpq_mpoly('x*y-1', C)]
        A, rows, columns, guard = build_matrix(polys, [{(0, 1)}, {(0, 0)}], prime)
        cert = rank_certificate(A, prime)
        assert cert['Q_unit_ideal_certified'] and cert['minor_size'] == 2
        reports.append(dict(prime=prime, case='onto_Bezout_map', **cert))
        polys = [fmpq_mpoly('x^2', C), fmpq_mpoly('x*y', C)]
        A, rows, columns, guard = build_matrix(polys, [{(0, 0)}, {(0, 0)}], prime)
        cert = rank_certificate(A, prime)
        assert not cert['Q_unit_ideal_certified'] and cert['rank_mod_prime'] == 2
        assert len(cert['pivot_row_indices']) == 2
        reports.append(dict(prime=prime, case='deficient_Bezout_map', **cert))
    data = dict(checks=reports, result='PASS')
    (OUT/'fixed_support_rank_test.json').write_text(json.dumps(data, indent=2))
    print(json.dumps(data), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('recovery_manifest', nargs='?')
    ap.add_argument('--prime', type=int, default=32003)
    ap.add_argument('--support-prime', type=int)
    ap.add_argument('--tag', default='fixed_support_rank')
    ap.add_argument('--left-kernel-max', type=int, default=128,
                    help='Save at most this many exact modular left-kernel vectors after the rank calculation')
    ap.add_argument('--self-test', action='store_true')
    args = ap.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_.-]+', args.tag)
    OUT.mkdir(exist_ok=True)
    if args.self_test:
        self_test()
    if not args.recovery_manifest:
        if not args.self_test:
            ap.error('provide a recovery manifest or --self-test')
        return
    started = time.time()
    d = json.loads(Path(args.recovery_manifest).read_text())
    model = read_json(d['model'])
    assert not model.get('prime', 0)
    strings = equations(model)
    assert hashlib.sha256(json.dumps(strings).encode()).hexdigest() == d['input_sha256']
    names = d['names']
    support_prime = args.support_prime or d['used_primes'][0]
    support_file = str(Path(args.recovery_manifest).with_suffix(''))+f'_p{support_prime}.json'
    support_record = json.loads(Path(support_file).read_text())
    assert support_record['verified_modular_identity']
    assert support_record['input_sha256'] == d['input_sha256']
    C = fmpq_mpoly_ctx.get(names, ordering='degrevlex')
    P = nmod_mpoly_ctx.get(names, support_prime, ordering='degrevlex')
    polys = [fmpq_mpoly(e, C) for e in strings]
    supports = [set(nmod_mpoly(read_chunks(paths), P).to_dict()) for paths in support_record['multipliers']]
    assert len(polys) == len(supports)
    stem = OUT/args.tag
    state = dict(source_recovery_manifest=args.recovery_manifest,
                 source_Q_model=d['model'], input_sha256=d['input_sha256'],
                 support_manifest=support_file,
                 support_manifest_sha256=hashlib.sha256(Path(support_file).read_bytes()).hexdigest(),
                 names=names, prime=args.prime, support_prime=support_prime,
                 phase='building_matrix', verified_characteristic_zero=False)

    def checkpoint(update):
        state.update(update)
        state['seconds'] = time.time()-started
        write_metadata(stem, state)
        print(json.dumps({k: v for k, v in update.items()
                          if not k.startswith('pivot_') and k != 'left_kernel_basis_sparse'}), flush=True)

    checkpoint({})
    A, rows, columns, guard = build_matrix(polys, supports, args.prime)
    state.update(row_monomials=[list(m) for m in rows],
                 columns=[dict(input_polynomial=i+1, multiplier_monomial=list(m)) for i, m in columns],
                 rows=len(rows), column_count=len(columns), denominator_guard=guard,
                 row_order='ascending total degree, then lexicographic exponent tuple',
                 column_order='input polynomial index, then ascending multiplier degree and exponent tuple',
                 constant_rhs_row=rows.index((0,)*len(names)))
    checkpoint(dict(phase='matrix_built', rows=len(rows), column_count=len(columns)))
    cert = rank_certificate(A, args.prime, checkpoint, args.left_kernel_max)
    state.update(cert)
    state['verified_characteristic_zero'] = cert['Q_unit_ideal_certified']
    checkpoint(dict(phase='finished'))
    print('FIXED SUPPORT RESULT', json.dumps({k: v for k, v in cert.items()
          if not k.startswith('pivot_') and k != 'left_kernel_basis_sparse'}), flush=True)


if __name__ == '__main__':
    main()
