"""Recover a complete rational left kernel of a fixed-support Bezout map.

Production modular elimination is a heavy job scheduled by root. Python
must run through swarm/sw run X29. Exact Q verification, normalized free
columns and a rechecked rational-rank lower-bound minor are mandatory.
"""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import re
import time

from flint import fmpq, fmpq_mpoly, fmpq_mpoly_ctx, nmod_mat, fmpz
from modular_bezout import crt_merge, rational_reconstruct
from artifacts import equations, read_json

OUT = Path('swarm/X29/runs')


def expanded_record(path):
    data = json.loads(Path(path).read_text())
    for key in ('row_monomials', 'columns'):
        if key not in data:
            data[key] = [item for name in data[key+'_files']
                         for item in json.loads(Path(name).read_text())]
    return data


def save_basis(stem, basis, rational=False):
    serial = [[[int(j), str(v) if rational else int(v)] for j, v in sorted(vector.items())]
              for vector in basis]
    text = json.dumps(serial)
    files = []
    for offset in range(0, max(1, len(text)), 1400000):
        path = Path(f'{stem}.part{len(files)}.json.gz')
        blob = gzip.compress(text[offset:offset+1400000].encode(), mtime=0)
        assert len(blob) < 1900000
        path.write_bytes(blob); files.append(str(path))
    return files


def load_basis(files, rational=False):
    data = json.loads(''.join(gzip.decompress(Path(p).read_bytes()).decode() for p in files))
    return [{int(j): fmpq(v) if rational else int(v) for j, v in vector} for vector in data]


def input_columns(base):
    model = read_json(base['source_Q_model'])
    assert not model.get('prime', 0)
    strings = equations(model)
    assert hashlib.sha256(json.dumps(strings).encode()).hexdigest() == base['input_sha256']
    assert len(base['names']) == len(set(base['names']))
    assert set(base['names']) == set(model['variables'])
    C = fmpq_mpoly_ctx.get(base['names'], ordering='degrevlex')
    polys = [fmpq_mpoly(e, C) for e in strings]
    nvars = len(base['names'])
    row_monomials = [tuple(m) for m in base['row_monomials']]
    assert len(row_monomials) == base['rows']
    assert all(len(m) == nvars and all(isinstance(e, int) and e >= 0 for e in m)
               for m in row_monomials)
    assert len(set(row_monomials)) == len(row_monomials)
    assert row_monomials == sorted(row_monomials, key=lambda m: (sum(m), m))
    rhs_row = base['constant_rhs_row']
    assert isinstance(rhs_row, int) and 0 <= rhs_row < len(row_monomials)
    assert row_monomials[rhs_row] == (0,)*nvars
    assert len(base['columns']) == base['column_count']
    descriptors = []
    for descriptor in base['columns']:
        i, m = descriptor['input_polynomial'], tuple(descriptor['multiplier_monomial'])
        assert isinstance(i, int) and 1 <= i <= len(polys)
        assert len(m) == nvars and all(isinstance(e, int) and e >= 0 for e in m)
        descriptors.append((i, m))
    assert len(set(descriptors)) == len(descriptors)
    assert descriptors == sorted(descriptors, key=lambda item: (item[0], sum(item[1]), item[1]))
    rank = base['rank_mod_prime']
    for key, limit in [('pivot_row_indices', len(row_monomials)),
                       ('pivot_column_indices', len(descriptors))]:
        indices = base[key]
        assert len(indices) == rank and len(set(indices)) == rank
        assert all(isinstance(i, int) and 0 <= i < limit for i in indices)
    rowindex = {m: j for j, m in enumerate(row_monomials)}
    terms = [[(tuple(map(int, m)), coefficient) for m, coefficient in f.to_dict().items()] for f in polys]
    columns = []
    used_rows = {rhs_row}
    for descriptor in base['columns']:
        multiplier = descriptor['multiplier_monomial']
        entries = []
        for monomial, coefficient in terms[descriptor['input_polynomial']-1]:
            product = tuple(a+b for a, b in zip(multiplier, monomial))
            entries.append((rowindex[product], coefficient))
            used_rows.add(rowindex[product])
        columns.append(entries)
    assert used_rows == set(range(len(row_monomials)))
    return columns


def reduce_coefficient(coefficient, prime):
    return int(coefficient.numerator)*pow(int(coefficient.denominator), -1, prime) % prime


def free_rows(base):
    pivots = set(base['pivot_row_indices'])
    return [j for j in range(base['rows']) if j not in pivots]


def normalized_check(basis, free, constant_row):
    assert len(basis) == len(free)
    free_set = set(free)
    for vector, pivot in zip(basis, free):
        assert vector.get(pivot, 0) == 1
        assert all(not coefficient for row, coefficient in vector.items() if row in free_set and row != pivot)
        assert not vector.get(constant_row, 0), 'Left relation does not annihilate the constant RHS'


def verify_left(basis, columns, nrows, prime=None):
    row_incidence = [[] for _ in range(nrows)]
    for i, vector in enumerate(basis):
        for row, value in vector.items():
            assert isinstance(row, int) and 0 <= row < nrows
            if value:
                row_incidence[row].append((i, value))
    cache = {}
    for col, entries in enumerate(columns):
        accum = {}
        for row, coefficient in entries:
            if not row_incidence[row]:
                continue
            if prime:
                if coefficient not in cache:
                    cache[coefficient] = reduce_coefficient(coefficient, prime)
                coefficient = cache[coefficient]
            for i, value in row_incidence[row]:
                accum[i] = accum.get(i, 0)+value*coefficient
        if prime:
            assert all(value % prime == 0 for value in accum.values()), ('modular nonzero product column', col)
        else:
            assert not any(accum.values()), ('rational nonzero product column', col)


def canonical_modular(base, columns, prime):
    rank = base['rank_mod_prime']
    R, K = base['pivot_row_indices'], base['pivot_column_indices']
    free = free_rows(base)
    rpos = {row: j for j, row in enumerate(R)}
    fpos = {row: j for j, row in enumerate(free)}
    # Equations are indexed by the fixed independent original columns.
    # Unknowns are coefficients on the fixed independent original rows.
    # The RHS block solves every normalized free-row vector simultaneously.
    augmented = nmod_mat(rank, rank+len(free), prime)
    cache = {}
    for equation, col in enumerate(K):
        for row, coefficient in columns[col]:
            if coefficient not in cache:
                cache[coefficient] = reduce_coefficient(coefficient, prime)
            value = cache[coefficient]
            if row in rpos:
                augmented[equation, rpos[row]] = value
            else:
                augmented[equation, rank+fpos[row]] = -value % prime
    print('DUAL AUGMENTED MATRIX', rank, rank+len(free), 'prime', prime, flush=True)
    reduced, actual = augmented.rref()
    del augmented
    assert actual == rank
    # Since RREF has rank rows, unit diagonal in these rank columns forces
    # them to be precisely the pivot columns, hence the selected minor is
    # invertible at this prime. No prime-dependent pivot convention is used.
    assert all(reduced[i, i] == 1 for i in range(rank))
    cursor = 0
    for i in range(rank):
        while cursor < reduced.ncols() and not reduced[i, cursor]:
            cursor += 1
        assert cursor == i, 'Fixed minor degenerates at this prime'
        cursor += 1
    basis = []
    for j, free_row in enumerate(free):
        vector = {free_row: 1}
        for i, row in enumerate(R):
            coefficient = int(reduced[i, rank+j])
            if coefficient:
                vector[row] = coefficient
        basis.append(vector)
    del reduced
    normalized_check(basis, free, base['constant_rhs_row'])
    print('DUAL MODULAR BASIS', len(basis), 'nonzeros', sum(map(len, basis)), flush=True)
    verify_left(basis, columns, base['rows'], prime)
    print('DUAL MODULAR ALL-COLUMN CHECK PASSED', flush=True)
    return basis


def verify_minor(base, columns):
    prime, R, K = base['prime'], base['pivot_row_indices'], base['pivot_column_indices']
    positions = {row: j for j, row in enumerate(R)}
    minor = nmod_mat(len(R), len(K), prime)
    cache = {}
    for j, col in enumerate(K):
        for row, coefficient in columns[col]:
            if row not in positions:
                continue
            if coefficient not in cache:
                cache[coefficient] = reduce_coefficient(coefficient, prime)
            minor[positions[row], j] = cache[coefficient]
    determinant = int(minor.det())
    assert determinant and determinant == base['determinant_mod_prime']
    return determinant


def verify_rational(base, columns, basis):
    free = free_rows(base)
    normalized_check(basis, free, base['constant_rhs_row'])
    print('VERIFYING EXACT Q LEFT RELATIONS', len(basis), flush=True)
    verify_left(basis, columns, base['rows'])
    print('EXACT Q LEFT RELATIONS PASSED; RECHECKING MINOR', flush=True)
    determinant = verify_minor(base, columns)
    assert len(basis)+base['rank_mod_prime'] == base['rows']
    return dict(exact_Q_left_products_zero=True, constant_rhs_annihilated=True,
                normalized_free_columns_identity=True, complete_Q_left_kernel=True,
                rational_rank=base['rank_mod_prime'], rational_left_nullity=len(basis),
                lower_bound_minor_prime=base['prime'],
                lower_bound_minor_determinant=determinant,
                Q_unit_ideal_certified=True,
                criterion='Complete rational left kernel annihilates constant RHS; matching nonzero modular minor certifies rational rank.')


def self_test():
    # Columns are 2x+3y and 2x+3y+1, rows are constant,y,x.
    columns = [[(1, fmpq(3)), (2, fmpq(2))],
               [(0, fmpq(1)), (1, fmpq(3)), (2, fmpq(2))]]
    base = dict(rows=3, rank_mod_prime=2, pivot_row_indices=[0, 1],
                pivot_column_indices=[0, 1], constant_rhs_row=0,
                prime=32003, determinant_mod_prime=32000)
    primes = [32003, 32009]
    crt, modulus = [{}], 1
    for prime in primes:
        basis = canonical_modular(base, columns, prime)
        crt, modulus, _ = crt_merge(crt, modulus, basis, prime)
    rational = [{j: rational_reconstruct(value, modulus) for j, value in vector.items()} for vector in crt]
    assert all(value is not None for vector in rational for value in vector.values())
    proof = verify_rational(base, columns, rational)
    assert rational == [{1: fmpq(-2, 3), 2: fmpq(1)}]
    proof['result'] = 'PASS'
    (OUT/'dual_certificate_test.json').write_text(json.dumps(proof, indent=2))
    print(json.dumps(proof), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('base_rank', nargs='?')
    ap.add_argument('--prime', type=int, default=1000000007)
    ap.add_argument('--tag', default='dual_certificate')
    ap.add_argument('--recover-only', action='store_true')
    ap.add_argument('--verify-only', action='store_true')
    ap.add_argument('--self-test', action='store_true')
    args = ap.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_.-]+', args.tag)
    OUT.mkdir(exist_ok=True)
    if args.self_test:
        self_test()
    if not args.base_rank:
        if not args.self_test:
            ap.error('provide a base rank certificate or --self-test')
        return
    started = time.time()
    base = expanded_record(args.base_rank)
    assert base['phase'] == 'finished' and base['determinant_mod_prime']
    assert base['minor_size'] == base['rank_mod_prime']
    columns = input_columns(base)
    free = free_rows(base)
    normalization_hash = hashlib.sha256(json.dumps([base['pivot_row_indices'], base['pivot_column_indices'], free]).encode()).hexdigest()
    stem = OUT/args.tag
    summary_path = Path(str(stem)+'.json')
    if summary_path.exists():
        summary = json.loads(summary_path.read_text())
        assert summary['input_sha256'] == base['input_sha256']
        assert summary['normalization_sha256'] == normalization_hash
    else:
        summary = dict(base_rank_certificate=args.base_rank, input_sha256=base['input_sha256'],
                       normalization_sha256=normalization_hash,
                       fixed_pivot_rows=base['pivot_row_indices'], fixed_pivot_columns=base['pivot_column_indices'],
                       normalized_free_rows=free, source_Q_model=base['source_Q_model'],
                       verified_characteristic_zero=False, modular_primes=[], attempts=[])
    if args.verify_only:
        assert summary['verified_characteristic_zero']
        basis = load_basis(summary['rational_basis_files'], True)
        proof = verify_rational(base, columns, basis)
        print('SAVED DUAL CERTIFICATE REVERIFIED', json.dumps(proof), flush=True)
        return
    if not args.recover_only:
        prime = args.prime
        assert prime < 2**31 and fmpz(prime).is_prime()
        path = Path(f'{stem}_p{prime}.json')
        if prime not in summary['modular_primes']:
            basis = canonical_modular(base, columns, prime)
            files = save_basis(f'{stem}_p{prime}_basis', basis)
            record = dict(prime=prime, normalization_sha256=normalization_hash,
                          input_sha256=base['input_sha256'], complete_normalized_modular_basis=True,
                          all_columns_verified=True, constant_rhs_annihilated=True,
                          vectors=len(basis), nonzeros=sum(map(len, basis)), basis_files=files)
            path.write_text(json.dumps(record, indent=2))
            summary['modular_primes'].append(prime)
            summary_path.write_text(json.dumps(summary, indent=2))
    crt = [{} for _ in free]
    modulus = 1
    for prime in summary['modular_primes']:
        record = json.loads(Path(f'{stem}_p{prime}.json').read_text())
        assert record['input_sha256'] == base['input_sha256']
        assert record['normalization_sha256'] == normalization_hash
        basis = load_basis(record['basis_files'])
        normalized_check(basis, free, base['constant_rhs_row'])
        crt, modulus, _ = crt_merge(crt, modulus, basis, prime)
    rational = []
    failed = None
    count = 0
    for i, vector in enumerate(crt):
        candidate = {}
        for row, value in vector.items():
            coefficient = rational_reconstruct(value, modulus)
            if coefficient is None:
                failed = dict(vector=i, row=row)
                break
            if coefficient:
                candidate[row] = coefficient
            count += 1
        if failed:
            break
        rational.append(candidate)
    attempt = dict(primes=len(summary['modular_primes']), modulus_bits=modulus.bit_length(),
                   reconstructed_before_failure=count, failure=failed)
    summary['attempts'].append(attempt)
    if not failed and summary['modular_primes']:
        try:
            proof = verify_rational(base, columns, rational)
        except AssertionError as error:
            attempt['exact_Q_verification_failure'] = str(error)
        else:
            summary.update(proof)
            summary['verified_characteristic_zero'] = True
            summary['rational_basis_files'] = save_basis(str(stem)+'_Q_basis', rational, True)
    summary['seconds_last_run'] = time.time()-started
    summary_path.write_text(json.dumps(summary, indent=2))
    print('DUAL ATTEMPT', json.dumps(attempt), flush=True)
    print('Q UNIT CERTIFIED', summary['verified_characteristic_zero'], 'seconds', summary['seconds_last_run'], flush=True)


if __name__ == '__main__':
    main()
