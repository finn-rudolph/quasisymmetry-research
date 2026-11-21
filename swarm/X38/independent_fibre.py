# Last updated 2026-11-21 15:36 by X38 (Codex, residual-review collaborator)
"""Independent base-field checks on every linear residual factor at both primes.

Run only through swarm/sw run X38. The independent path reads raw D arrays,
removes monomial contents, divides g=6,-12 by Python-list synthetic division,
specializes by Python-integer Horner, and computes monic gcds by Python-list
Euclidean division. No FLINT arithmetic enters that path. It is compared against
the production FLINT stripping/specialization/gcd path, coefficient by coefficient.

Inputs are verified against the copied hash list, merge logs, and global-identity
manifests. Only stdout is written; the caller should save it in X38/runs/.
"""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import resource
import time

import numpy as np
from flint import nmod_poly

import closure

BASE = Path('swarm/X38/work/cluster_copy')
ORDERS = ('degasc', 'degasc_rev', 'degasc_r7')


def read_record(path):
    return json.loads(Path(path).read_text().split('\n', 1)[1])


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def coefficient_sha(coefficients):
    return hashlib.sha256(json.dumps(coefficients, separators=(',', ':')).encode()).hexdigest()


def trim(f):
    while f and f[-1] == 0:
        f.pop()
    return f


def synthetic_divide(f, root, p):
    """Ascending coefficients: f=(g-root)*quotient+remainder, pure integers."""
    if len(f) <= 1:
        return [], f[0] if f else 0
    q = [0] * (len(f)-1)
    carry = f[-1]
    q[-1] = carry
    for j in range(len(f)-2, 0, -1):
        carry = (f[j] + root*carry) % p
        q[j-1] = carry
    return trim(q), (f[0] + root*carry) % p


def independent_strip(D, p):
    """Raw D[g exponent,s exponent] -> lists of g coefficients, one per s power."""
    gr = np.flatnonzero(np.any(D != 0, axis=1))
    sr = np.flatnonzero(np.any(D != 0, axis=0))
    assert len(gr) and len(sr)
    vg, vs = int(gr[0]), int(sr[0])
    columns = [trim([int(v) for v in D[vg:int(gr[-1])+1, j]])
               for j in range(vs, int(sr[-1])+1)]
    removed = []
    for root in (6, -12):
        exponent = 0
        while True:
            divided = []
            for f in columns:
                q, r = synthetic_divide(f, root, p)
                if r:
                    break
                divided.append(q)
            else:
                assert any(divided), 'nonzero curve was divided to zero'
                columns = divided
                exponent += 1
                continue
            break
        removed.append([root, exponent])
    assert columns[-1]
    return columns, dict(g_monomial=vg, s_monomial=vs, vertical=removed)


def horner(f, x, p):
    value = 0
    for c in reversed(f):
        value = (value*x + c) % p
    return value


def specialize(columns, root, p):
    return trim([horner(f, root, p) for f in columns])


def poly_add(a, b, scale, p):
    c = [0] * max(len(a), len(b))
    for i, value in enumerate(a):
        c[i] = value
    for i, value in enumerate(b):
        c[i] = (c[i] + scale*value) % p
    return trim(c)


def remainder(a, b, p):
    assert b
    r = list(a)
    inverse = pow(b[-1], -1, p)
    while len(r) >= len(b):
        offset = len(r)-len(b)
        scalar = r[-1]*inverse % p
        for j, value in enumerate(b):
            r[offset+j] = (r[offset+j] - scalar*value) % p
        trim(r)
    return r


def monic(f, p):
    if not f:
        return []
    inverse = pow(f[-1], -1, p)
    return [c*inverse % p for c in f]


def poly_gcd(a, b, p):
    a, b = list(a), list(b)
    while b:
        a, b = b, remainder(a, b, p)
    return monic(a, p)


def flint_coefficients(f):
    return [int(v) for v in f.coeffs()]


def verify_prime(p, include_special=False):
    started = time.perf_counter()
    cpu_started = time.process_time()
    factor_path = Path('swarm/X38/runs/residual_%d.factors.txt' % p)
    factors = read_record(factor_path)
    assert factors['P'] == p
    expected = dict(line.split()[::-1] for line in (BASE/'sha256.txt').read_text().splitlines()
                    if line.strip())
    log_id = 29972482 if p == 2147483647 else 29972488
    merge_log = Path('rounds/R9/cluster_out/X38_plane_closure/log_%d.txt' % log_id).read_text()
    independent, reference, manifests = [], [], []
    for order in ORDERS:
        path = BASE/str(p)/order/'D.npz'
        digest = sha(path)
        key = '%d/%s/D.npz' % (p, order)
        assert digest == expected[key] == factors['hashes'][key]
        assert 'sha256 '+digest in merge_log
        manifest = read_record(path.parent/'global_identity.txt')
        assert manifest['P'] == p and manifest['D_sha'] == digest
        assert manifest['status'] == 'GLOBAL_POLYNOMIAL_IDENTITY_PASS'
        assert manifest['plane'] == 'h=3'
        manifests.append(manifest)
        with np.load(path) as saved:
            assert int(saved['P']) == p
            D = saved['D'].astype(np.int64)
        assert np.all((D >= 0) & (D < p))
        columns, contents = independent_strip(D, p)
        independent.append(columns)
        reference.append(closure.strip(closure.load(str(path), p, True), p, [6, -12]))
        print('INDEPENDENT_STRIP', json.dumps(dict(P=p, order=order, sha256=digest,
              formal_s_degree=len(columns)-1, **contents), sort_keys=True), flush=True)
        del D
    assert len({m['core_sha'] for m in manifests}) == 1
    tests = []
    for factor in factors['factors']:
        if factor['degree'] != 1:
            continue
        c = factor['coefficients']
        assert len(c) == 2 and c[1]
        root = -int(c[0])*pow(int(c[1]), -1, p) % p
        tests.append(('factor_%d' % factor['id'], root))
    if include_special:
        tests.extend(('special_%d' % root, root % p) for root in (0, 6, -12))
    assert tests, 'no selected base-field fibres'
    for label, root in tests:
        t = time.perf_counter()
        ps = [specialize(curve, root, p) for curve in independent]
        fs = [nmod_poly([int(nmod_poly(row.tolist(), p)(root)) for row in curve], p)
              for curve in reference]
        assert all(a == flint_coefficients(b) for a, b in zip(ps, fs)), \
            'independent stripping/specialization differs from production path'
        a, b, c = ps
        mixture = poly_add(c, b, 2, p)
        U = poly_gcd(a, b, p)
        V = poly_gcd(a, mixture, p)
        H = poly_gcd(U, c, p)
        assert H == poly_gcd(U, V, p)
        fa, fb, fc = fs
        refs = [fa.gcd(fb), fa.gcd(fc+2*fb), fa.gcd(fb).gcd(fc)]
        assert all(x == flint_coefficients(y) for x, y in zip((U, V, H), refs)), \
            'independent complete monic gcd differs from FLINT'
        valuation = next((i for i, value in enumerate(H) if value), None)
        print('INDEPENDENT_FIBRE_PASS', json.dumps(dict(P=p, label=label, root=root,
              actual_degrees=[len(f)-1 for f in ps], pair_gcd_degrees=[len(U)-1, len(V)-1],
              triple_gcd_degree=len(H)-1, triple_s_valuation=valuation,
              pair_gcd_sha256=[coefficient_sha(U), coefficient_sha(V)],
              triple_gcd_coefficients=H, seconds=time.perf_counter()-t), sort_keys=True), flush=True)
    print('INDEPENDENT_PRIME_PASS', json.dumps(dict(P=p, fibres=len(tests),
          seconds=time.perf_counter()-started, cpu_seconds=time.process_time()-cpu_started,
          peak_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss), sort_keys=True), flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--primes', type=int, nargs='+', default=[2147483647, 2147483629])
    parser.add_argument('--include-special', action='store_true')
    args = parser.parse_args()
    print('START', datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
          'independent Python-integer fibre checks', flush=True)
    for p in args.primes:
        assert p in (2147483647, 2147483629)
        verify_prime(p, args.include_special)
    print('ALL INDEPENDENT FIBRE CHECKS PASS', flush=True)


if __name__ == '__main__':
    main()
