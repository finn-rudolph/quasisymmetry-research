"""Light inspection of saved modular lifts; no solver and no matrix RREF."""
import argparse
from fractions import Fraction
from math import comb, gcd, isqrt
import json
from pathlib import Path
import time

from flint import fmpq_mpoly, fmpq_mpoly_ctx, nmod_mpoly, nmod_mpoly_ctx
from modular_bezout import read_chunks, rational_reconstruct
from artifacts import equations, read_json


def crt_scalar(values, primes):
    residue, modulus = 0, 1
    for value, prime in zip(values, primes):
        residue += modulus*((value-residue)*pow(modulus, -1, prime) % prime)
        modulus *= prime
    return residue, modulus


def euclid_candidate(residue, modulus, cancel_common=False):
    if not cancel_common:
        value = rational_reconstruct(residue, modulus)
        return None if value is None else Fraction(int(value.numerator), int(value.denominator))
    # Diagnostic error-tolerant candidate only. Cancelling a common factor
    # deliberately drops congruences at some primes; held-out checks and
    # a final exact identity are mandatory before any use as evidence.
    bound = isqrt((modulus-1)//2)
    r0, r1, t0, t1 = modulus, residue % modulus, 0, 1
    while abs(r1) > bound:
        q = r0//r1
        r0, r1 = r1, r0-q*r1
        t0, t1 = t1, t0-q*t1
    if not t1:
        return None
    return Fraction(r1, t1)


def agrees(value, residue, prime):
    return value.denominator % prime != 0 and (value.numerator-value.denominator*residue) % prime == 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('manifest')
    ap.add_argument('--tag', default='crt_diagnostic')
    args = ap.parse_args()
    start = time.time()
    manifest = json.loads(Path(args.manifest).read_text())
    names, primes = manifest['names'], manifest['used_primes']
    stem = str(Path(args.manifest).with_suffix(''))
    model = read_json(manifest['model'])
    C = fmpq_mpoly_ctx.get(names, ordering='degrevlex')
    qpolys = [fmpq_mpoly(e, C) for e in equations(model)]
    selected = []
    reference_supports = None
    residues = []
    support_changes = []
    term_profiles = []
    for prime in primes:
        record = json.loads(Path(f'{stem}_p{prime}.json').read_text())
        assert record['input_sha256'] == manifest['input_sha256']
        P = nmod_mpoly_ctx.get(names, prime, ordering='degrevlex')
        dictionaries = [nmod_mpoly(read_chunks(paths), P).to_dict() for paths in record['multipliers']]
        supports = [set(d) for d in dictionaries]
        if reference_supports is None:
            reference_supports = supports
            for i, support in enumerate(supports):
                ordered = sorted(support, key=lambda m: (sum(m), m))
                take = ordered if i == 0 else ordered[:4]+ordered[-4:]+ordered[len(ordered)//2:len(ordered)//2+2]
                selected.extend((i, m) for m in dict.fromkeys(take))
        support_changes.append(sum(len(a ^ b) for a, b in zip(reference_supports, supports)))
        term_profiles.append([len(d) for d in dictionaries])
        residues.append([int(dictionaries[i].get(m, 0)) for i, m in selected])
    print('PARSED', len(primes), 'primes', len(selected), 'selected coefficients', flush=True)

    runs = []
    accepted = []
    held_count = min(5, max(1, len(primes)//10))
    held_primes = primes[-held_count:]
    for skip in (0, 4, 10):
        end = len(primes)-held_count
        if skip >= end:
            continue
        for length in sorted({min(end-skip, n) for n in (8, 20, 40, 64, end-skip)}):
            train_indices = list(range(skip, skip+length))
            train_primes = [primes[j] for j in train_indices]
            reconstructed = held_pass = tolerant_pass = 0
            for column, (i, monomial) in enumerate(selected):
                train_values = [residues[j][column] for j in train_indices]
                r, M = crt_scalar(train_values, train_primes)
                candidate = euclid_candidate(r, M)
                held_values = [residues[j][column] for j in range(len(primes)-held_count, len(primes))]
                if candidate is not None:
                    reconstructed += 1
                    if all(agrees(candidate, v, p) for v, p in zip(held_values, held_primes)):
                        held_pass += 1
                        accepted.append(dict(multiplier=i+1, monomial=list(map(int, monomial)),
                            skip=skip, train_length=length,
                            numerator_bits=abs(candidate.numerator).bit_length(),
                            denominator_bits=candidate.denominator.bit_length(),
                            method='strict', value=str(candidate)))
                tolerant = euclid_candidate(r, M, True)
                if tolerant is not None and all(agrees(tolerant, v, p) for v, p in zip(held_values, held_primes)):
                    tolerant_pass += 1
                    if candidate != tolerant:
                        accepted.append(dict(multiplier=i+1, monomial=list(map(int, monomial)),
                            skip=skip, train_length=length,
                            numerator_bits=abs(tolerant.numerator).bit_length(),
                            denominator_bits=tolerant.denominator.bit_length(),
                            method='cancel_common', value=str(tolerant),
                            agrees_with_all_recorded_primes=all(agrees(tolerant, residues[j][column], primes[j])
                                                              for j in range(len(primes)))))
            rec = dict(skip_initial_primes=skip, training_primes=length,
                       training_modulus_bits=M.bit_length(), selected_coefficients=len(selected),
                       strict_reconstructable=reconstructed, strict_held_out_pass=held_pass,
                       common_factor_cancelled_held_out_pass=tolerant_pass,
                       held_out_primes=held_primes)
            runs.append(rec)
            print(json.dumps(rec), flush=True)

    # Inspect coefficient ratios as a way to cancel a shared huge factor.
    # Every multiplier uses its first sampled nonzero coefficient as anchor.
    ratios = []
    for multiplier in range(len(qpolys)):
        columns = [j for j, (i, m) in enumerate(selected) if i == multiplier]
        if not columns:
            continue
        anchor = columns[0]
        tested = passed = 0
        for column in columns[1:]:
            train = list(range(4, len(primes)-held_count))
            if any(residues[j][anchor] == 0 for j in train+list(range(len(primes)-held_count, len(primes)))):
                continue
            values = [residues[j][column]*pow(residues[j][anchor], -1, primes[j]) % primes[j] for j in train]
            r, M = crt_scalar(values, [primes[j] for j in train])
            candidate = euclid_candidate(r, M)
            tested += 1
            if candidate is not None and all(agrees(candidate,
                residues[j][column]*pow(residues[j][anchor], -1, primes[j]) % primes[j], primes[j])
                for j in range(len(primes)-held_count, len(primes))):
                passed += 1
        ratios.append(dict(multiplier=multiplier+1, tested=tested, held_out_pass=passed))

    input_supports = [set(f.to_dict()) for f in qpolys]
    product_rows = {(0,)*len(names)}
    nnz = 0
    for hs, fs in zip(reference_supports, input_supports):
        nnz += len(hs)*len(fs)
        for a in hs:
            for b in fs:
                product_rows.add(tuple(x+y for x, y in zip(a, b)))
    degrees = [int(max(map(sum, support), default=0)) for support in reference_supports]
    input_degrees = [int(f.total_degree()) for f in qpolys]
    D = max(d+e for d, e in zip(degrees, input_degrees))
    matrix = dict(restricted_support_columns=sum(map(len, reference_supports)),
                  restricted_product_rows=len(product_rows), restricted_exact_nonzero_entries=nnz,
                  rank_upper_bound=min(sum(map(len, reference_supports)), len(product_rows)),
                  forced_nullity_lower_bound=max(0, sum(map(len, reference_supports))-len(product_rows)),
                  multiplier_max_degrees=degrees, input_degrees=input_degrees,
                  certificate_product_degree=D,
                  full_total_degree_Macaulay_rows=comb(D+len(names), len(names)),
                  full_total_degree_Macaulay_columns=sum(comb(D-e+len(names), len(names)) for e in input_degrees),
                  no_matrix_assembled_or_row_reduced=True)
    result = dict(source=args.manifest, primes=len(primes), total_modulus_bits=manifest['crt_modulus_bits'],
                  identical_supports_at_all_primes=not any(support_changes),
                  support_changes_vs_first=support_changes, term_profile=term_profiles[0],
                  sampled_coefficients=[dict(multiplier=i+1, monomial=list(map(int, m))) for i, m in selected],
                  reconstruction_experiments=runs, held_out_candidates=accepted,
                  within_multiplier_ratio_experiments=ratios, fixed_support_linear_system=matrix,
                  seconds=time.time()-start,
                  scope='Diagnostic only. Held-out agreement is not an exact rational certificate.')
    path = Path('swarm/X29/runs')/(args.tag+'.json')
    path.write_text(json.dumps(result, indent=2))
    print('FIXED SUPPORT', json.dumps(matrix), flush=True)
    print('DIAGNOSTIC FINISHED', result['seconds'], flush=True)


if __name__ == '__main__':
    main()
