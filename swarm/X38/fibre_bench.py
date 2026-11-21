# Last updated 2026-11-21 10:08 by X38 (Codex)
"""Calibrate closure.fibres on dense polynomials over extension fields.

Run only through swarm/sw run X38. Defaults exercise eliminated degree 1100,
retained degree 1400, and extensions of degrees 8, 32, 128. Add 256 explicitly
to --degrees if the earlier cases justify it. --reduced instead keeps retained
degree below each extension degree, isolating the extension-field gcd kernel.

A=(x-y)U and B=(x-y)V use independently generated dense random U,V. The first
gcd therefore retains x-y; the third polynomial C=A+1 forces the full gcd to be
one exactly, without a probabilistic assumption about U,V. The OPEN control
uses C=A instead: its common factor x-y has a nonzero root because the modulus
is irreducible of degree greater than one. No benchmark establishes (AX)(i).

All evidence goes to stdout; the caller redirects it to swarm/X38/runs/*.txt.
The complete modulus coefficients and deterministic RNG seeds are logged.
"""
import argparse
import hashlib
import json
import resource
import time

import numpy as np
from flint import fq_default_ctx, nmod_poly

import closure


def log(kind, **record):
    print(kind, json.dumps(record, sort_keys=True), flush=True)


def times_x_minus_y(U, P):
    """Coefficient array of (x-y)U; rows are x powers, columns y powers."""
    rows, cols = U.shape
    out = np.zeros((rows + 1, cols + 1), dtype=np.int64)
    out[1:, :cols] = U
    out[:rows, 1:] = (out[:rows, 1:] - U) % P
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prime', type=int, default=2147483647)
    parser.add_argument('--degrees', type=int, nargs='+', default=[8, 32, 128])
    parser.add_argument('--eliminated-degree', type=int, default=1100)
    parser.add_argument('--retained-degree', type=int, default=1400)
    parser.add_argument('--reduced', action='store_true')
    parser.add_argument('--seed', type=int, default=38)
    parser.add_argument('--open-degree', type=int, default=8)
    parser.add_argument('--skip-open', action='store_true')
    args = parser.parse_args()
    P = args.prime
    assert 2 < P < 2**31
    assert args.eliminated_degree >= 2 and args.retained_degree >= 1
    assert args.degrees and all(d >= 2 for d in args.degrees)
    log('FIBRE_BENCH_CONFIGURATION', **vars(args))

    for extension in args.degrees:
        t0 = time.perf_counter()
        field = fq_default_ctx(P, extension, fq_type='FQ_NMOD')
        modulus = [int(v) for v in field.modulus().coeffs()]
        q = nmod_poly(modulus, P)
        assert q.degree() == extension and q[0]
        context_seconds = time.perf_counter() - t0
        # Log the actual modulus even if the library's choice varies by version.
        log('FIBRE_MODULUS', prime=P, extension_degree=extension,
            coefficients=modulus, context_seconds=context_seconds,
            sha256=hashlib.sha256(json.dumps(modulus).encode()).hexdigest())
        del field

        retained = extension - 1 if args.reduced else args.retained_degree
        seed = args.seed + 1009 * extension
        rng = np.random.default_rng(seed)
        t0 = time.perf_counter()
        U = rng.integers(1, P, size=(args.eliminated_degree, retained),
                         dtype=np.int64)
        A = times_x_minus_y(U, P)
        del U
        V = rng.integers(1, P, size=(args.eliminated_degree, retained),
                         dtype=np.int64)
        B = times_x_minus_y(V, P)
        del V
        C = A.copy()
        C[0, 0] = (int(C[0, 0]) + 1) % P
        build_seconds = time.perf_counter() - t0
        dimensions = dict(prime=P, extension_degree=extension,
                          eliminated_degree=args.eliminated_degree,
                          retained_degree=retained, shape=list(A.shape),
                          coefficient_slots=int(A.size),
                          input_bytes=int(A.nbytes + B.nbytes + C.nbytes),
                          seed=seed, reduced=args.reduced)
        log('FIBRE_INPUT', **dimensions, build_seconds=build_seconds,
            nonzero_A=int(np.count_nonzero(A)),
            nonzero_B=int(np.count_nonzero(B)))

        t0 = time.perf_counter()
        cpu0 = time.process_time()
        passed = closure.fibres([A, B, C], q, P, extension)
        seconds = time.perf_counter() - t0
        cpu_seconds = time.process_time() - cpu0
        log('FIBRE_BENCH', **dimensions, seconds=seconds,
            cpu_seconds=cpu_seconds, expected='PASS',
            result='PASS' if passed else 'OPEN',
            peak_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        assert passed, 'C=A+1 must exclude every common point'

        if not args.skip_open and extension == args.open_degree:
            t0 = time.perf_counter()
            cpu0 = time.process_time()
            passed = closure.fibres([A, B, A], q, P, extension)
            log('FIBRE_OPEN_CONTROL', **dimensions,
                seconds=time.perf_counter() - t0,
                cpu_seconds=time.process_time() - cpu0, expected='OPEN',
                result='PASS' if passed else 'OPEN',
                peak_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
            assert not passed, 'x-y is an actual common factor away from x=0'
        del A, B, C, q

    log('FIBRE_BENCH_COMPLETE', extensions=args.degrees,
        peak_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)


if __name__ == '__main__':
    main()
