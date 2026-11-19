# Last updated 2026-11-19 14:59 by M57
"""closure_check.py: the modular half of Lemma C (theorem.md): from the EXACT certificates A, B, C (recon_biv.py JSON;
A, B the main pair, C the third), at a prime P:
  - reduce the stripped denominators A', B', C' (monomial content removed) mod P; assert that P divides no h-leading
    coefficient (the coefficient of h^(total degree), a non-zero integer constant), so that the reduction of
    Res_h is the resultant of the reductions (the number of coefficients divisible by P is reported, not needed);
  - S12 = Res_h(A', B') mod P and S13 = Res_h(A', C') mod P (res_modp.resultant_g: deterministic evaluation at
    d_A d_B + 1 points + interpolation + 20 check points);
  - report deg S12, ord_g S12, and whether gcd(S12, S13) mod P is a power of g.
Lemma C needs: deg S12 = d_A d_B - LB_inf, ord_g S12 = LB_0 (the exact lower bounds of exact_geom.py /
origin_exact.py), gcd(S12, S13) = g^c.
usage: closure_check.py CERT_A CERT_B CERT_C --prime P [--LB0 n] [--LBinf n] [--save PREFIX]"""
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from flint import nmod_poly
from res_modp import resultant_g, ordg

sys.set_int_max_str_digits(0)
T0 = time.time()


def log(*a):
    print('[%6.1fs]' % (time.time() - T0), *a, flush=True)


def stripped_modp(fn, P):
    cert = json.load(open(fn))
    D = {(int(a), int(b)): int(c) for a, b, c in cert['D']}
    va = min(a for a, b in D)
    vb = min(b for a, b in D)
    D = {(a - va, b - vb): c for (a, b), c in D.items()}
    d = max(a + b for a, b in D)
    assert max(a for a, b in D) == d and (d, 0) in D, 'h-leading coefficient is not a constant'
    assert D[(d, 0)] % P != 0, 'P divides the h-leading coefficient'
    Arr = np.zeros((d + 1, max(b for a, b in D) + 1), dtype=np.int64)
    nz = 0
    for (a, b), c in D.items():
        Arr[a, b] = c % P
        nz += c % P == 0
    return Arr, d, nz, cert.get('order')


def main():
    argv = sys.argv[1:]
    P = int(argv[argv.index('--prime') + 1])
    LB0 = int(argv[argv.index('--LB0') + 1]) if '--LB0' in argv else None
    LBi = int(argv[argv.index('--LBinf') + 1]) if '--LBinf' in argv else None
    fa, fb, fc = [a for a in argv if a.endswith('.json')][:3]
    (A, dA, zA, oA), (B, dB, zB, oB), (C, dC, zC, oC) = (stripped_modp(f, P) for f in (fa, fb, fc))
    log('P = %d; total degrees %s %d, %s %d, %s %d; coefficients vanishing mod P: %d, %d, %d' % (
        P, oA, dA, oB, dB, oC, dC, zA, zB, zC))
    S12 = resultant_g(A, B, P, dA, dB)
    log('S12 = Res_h(A\', B\') mod P: degree %d (d_A d_B = %d, deficit %d), ord_g %d' % (
        S12.degree(), dA * dB, dA * dB - S12.degree(), ordg(S12)))
    S13 = resultant_g(A, C, P, dA, dC)
    log('S13 = Res_h(A\', C\') mod P: degree %d (deficit %d), ord_g %d' % (S13.degree(), dA * dC - S13.degree(), ordg(S13)))
    if '--save' in argv:
        pre = argv[argv.index('--save') + 1]
        for nm, R in (('S12', S12), ('S13', S13)):
            np.savez_compressed('%s_%s_%d.npz' % (pre, nm, P), P=P, R=np.array([int(c) for c in R.coeffs()], dtype=np.int64))
    G = S12.gcd(S13)
    pw = G.degree() == ordg(G)
    log('gcd(S12, S13) mod P: degree %d, ord_g %d: %s' % (G.degree(), ordg(G), 'a power of g' if pw else 'NOT a power of g'))
    ok = pw
    if LB0 is not None:
        ok = ok and ordg(S12) == LB0
        log('ord_g S12 = %d vs exact lower bound LB_0 = %d: %s' % (ordg(S12), LB0, 'EQUAL' if ordg(S12) == LB0 else 'DIFFERENT'))
    if LBi is not None:
        ok = ok and S12.degree() == dA * dB - LBi
        log('deg S12 = %d vs d_A d_B - LB_inf = %d: %s' % (S12.degree(), dA * dB - LBi,
                                                          'EQUAL' if S12.degree() == dA * dB - LBi else 'DIFFERENT'))
    print('RESULT (closure, modular part at P = %d): %s' % (P, 'ALL CONDITIONS HOLD' if ok else 'CONDITIONS FAIL'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
