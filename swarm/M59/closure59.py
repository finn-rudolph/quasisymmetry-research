# Last updated 2026-11-19 17:30 by M59
"""closure59.py: the modular half of Lemma C (theorem.md Sec. 4), after M57's closure_check.py.
From the EXACT certificates A, B, C (recon59.py text; or, with --npz, per-prime biv59 files for a preview) at a prime P:
  - A, B, C = D stripped of h^a s^b and of C7 (exact division over Z, then reduction mod P; flint);
  - A and B must have constant h-leading coefficients (the coefficient of h^(total degree)) not divisible by P;
    C may have a non-constant h-leading coefficient lc_C(s); it must not vanish identically mod P;
  - S12 = Res_h(A, B) mod P, S13 = Res_h(A, C) mod P: evaluation at s = c for d_A d_X + 1 points c (Bezout bound) at
    which deg_h of both specialisations equals the formal degree (points with lc_C(c) = 0 are skipped), univariate
    resultants (flint), interpolation (subproduct tree), 20 extra points to check the interpolant.  With the formal
    degrees kept at every point, the interpolant is the reduction mod P of the integer resultant (Sylvester matrix);
  - report deg S12, ord_s S12, and whether gcd(S12, S13) mod P is a power of s.
Lemma C needs: deg S12 = d_A d_B - LB_inf, ord_s S12 = LB_0 (exact bounds of lemmac59.py), gcd(S12, S13) = s^c.
usage: closure59.py A B C --prime P [--LB0 n] [--LBinf n] [--save PREFIX] [--npz]"""
import sys, os, json, time, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from flint import nmod_poly, fmpz_mpoly_ctx, Ordering

sys.set_int_max_str_digits(0)
T0 = time.time()


def log(*a):
    print('[%6.1fs]' % (time.time() - T0), *a, flush=True)


def load_D(fn, npz):
    if npz:
        Z = np.load(fn)
        Dm = Z['D']
        return {(int(a), int(b)): int(Dm[a, b]) for a, b in np.argwhere(Dm != 0)}, fn.split('/')[-2], int(Z['P'])
    f = open(fn)
    hdr = json.loads(f.readline()[9:])
    t = f.readline().split()
    assert t[0] == 'D'
    D = {}
    for _ in range(int(t[1])):
        a, b, c = f.readline().split()
        D[(int(a), int(b))] = int(c)
    return D, hdr.get('order'), None


def stripped_modp(fn, P, npz):
    D, order, Pz = load_D(fn, npz)
    if npz:
        assert Pz == P, 'file is for another prime'
        from flint import nmod_mpoly_ctx
        ctx = nmod_mpoly_ctx.get(('h', 's'), P, Ordering.lex)
    else:
        ctx = fmpz_mpoly_ctx.get(('h', 's'), Ordering.lex)
    va = min(a for a, b in D)
    vb = min(b for a, b in D)
    F = ctx.from_dict({(a - va, b - vb): c for (a, b), c in D.items()})
    h, s = ctx.gens()
    mult = []
    for c in (3 * h - 4 * s, 4 * h + 3 * s, 32 * h ** 5 + 32 * h ** 3 + 48 * h ** 2 * s + 3 * s):
        k = 0
        while True:
            q, r = divmod(F, c)
            if r != 0:
                break
            F = q
            k += 1
        mult.append(k)
    S = {tuple(int(x) for x in m): int(c) for m, c in zip(F.monoms(), F.coeffs())}
    d = max(a + b for a, b in S)
    dh = max(a for a, b in S)
    Arr = np.zeros((dh + 1, max(b for a, b in S) + 1), dtype=np.int64)
    for (a, b), c in S.items():
        Arr[a, b] = c % P
    lc_const = dh == d and (d, 0) in S
    if lc_const:
        assert S[(d, 0)] % P != 0, 'P divides the constant h-leading coefficient'
    else:
        assert Arr[dh].any(), 'the h-leading coefficient vanishes identically mod P'
    return Arr, d, dh, lc_const, order, mult


def resultant_formal(A, B, P, bound, seed=99):
    """Res_h(A, B) mod P as a polynomial in s, with the formal h-degrees A.shape[0]-1, B.shape[0]-1 kept at every
    evaluation point (points where a leading coefficient vanishes are skipped); deg <= bound."""
    dA, dB = A.shape[0] - 1, B.shape[0] - 1
    M = bound + 1
    rng = random.Random(seed)
    pts, seen = [], set()
    lcA = nmod_poly(A[dA].tolist(), P)
    lcB = nmod_poly(B[dB].tolist(), P)
    while len(pts) < M + 20:
        c = rng.randrange(0, P)
        if c in seen:
            continue
        seen.add(c)
        if int(lcA(c)) == 0 or int(lcB(c)) == 0:
            continue
        pts.append(c)
    pa = np.array(pts, dtype=np.int64)

    def evalcols(C):
        K = C.shape[1]
        V = np.ones((len(pa), K), dtype=np.int64)
        for k in range(1, K):
            V[:, k] = V[:, k - 1] * pa % P
        Vhi, Vlo = V >> 16, V & 0xFFFF
        Ct = C.T.copy()
        return ((Vhi @ Ct) % P * 65536 + (Vlo @ Ct)) % P
    EA = evalcols(A)
    EB = evalcols(B)
    vals = []
    for k in range(len(pts)):
        fa = nmod_poly(EA[k].tolist(), P)
        fb = nmod_poly(EB[k].tolist(), P)
        assert fa.degree() == dA and fb.degree() == dB
        vals.append(int(fa.resultant(fb)))
    del EA, EB
    xs, ys = pts[:M], vals[:M]
    level = [nmod_poly([(-a) % P, 1], P) for a in xs]
    tree = [level]
    while len(level) > 1:
        nxt = [level[i] * level[i + 1] if i + 1 < len(level) else level[i] for i in range(0, len(level), 2)]
        tree.append(nxt)
        level = nxt
    dM = tree[-1][0].derivative()
    rem = [dM]
    for lv in range(len(tree) - 1, -1, -1):
        rem = [rem[i // 2] % node for i, node in enumerate(tree[lv])]
    w = [ys[i] * pow(int(rem[i].coeffs()[0]) if rem[i].degree() >= 0 else 0, -1, P) % P for i in range(M)]
    cur = [nmod_poly([wi], P) for wi in w]
    for lv in range(0, len(tree) - 1):
        nodes = tree[lv]
        nxt = []
        for i in range(0, len(nodes), 2):
            if i + 1 < len(nodes):
                nxt.append(cur[i] * nodes[i + 1] + cur[i + 1] * nodes[i])
            else:
                nxt.append(cur[i])
        cur = nxt
    R = cur[0]
    for c, v in zip(pts[M:], vals[M:]):
        assert int(R(c)) == v, 'interpolation check failed'
    return R


def ords(R):
    c = [int(x) for x in R.coeffs()]
    return next(i for i, x in enumerate(c) if x)


def main():
    argv = sys.argv[1:]
    P = int(argv[argv.index('--prime') + 1])
    npz = '--npz' in argv
    LB0 = int(argv[argv.index('--LB0') + 1]) if '--LB0' in argv else None
    LBi = int(argv[argv.index('--LBinf') + 1]) if '--LBinf' in argv else None
    fa, fb, fc = [a for a in argv if a.endswith('.txt') or a.endswith('.npz')][:3]
    (A, dA, hA, cA, oA, mA), (B, dB, hB, cB, oB, mB), (C, dC, hC, cC, oC, mC) = (stripped_modp(f, P, npz) for f in (fa, fb, fc))
    assert cA and cB, 'A and B need constant h-leading coefficients'
    log('P = %d; %s: total %d, deg_h %d, C7 %s | %s: total %d, deg_h %d, C7 %s | %s: total %d, deg_h %d (lc constant: %s), '
        'C7 %s' % (P, oA, dA, hA, mA, oB, dB, hB, mB, oC, dC, hC, cC, mC))
    S12 = resultant_formal(A, B, P, dA * dB)
    log('S12 = Res_h(A, B) mod P: degree %d (d_A d_B = %d, deficit %d), ord_s %d' % (
        S12.degree(), dA * dB, dA * dB - S12.degree(), ords(S12)))
    S13 = resultant_formal(A, C, P, dA * dC)
    log('S13 = Res_h(A, C) mod P: degree %d (Bezout %d), ord_s %d' % (S13.degree(), dA * dC, ords(S13)))
    if '--save' in argv:
        pre = argv[argv.index('--save') + 1]
        for nm, R in (('S12', S12), ('S13', S13)):
            np.savez_compressed('%s_%s_%d.npz' % (pre, nm, P), P=P, R=np.array([int(c) for c in R.coeffs()], dtype=np.int64))
    Gd = S12.gcd(S13)
    pw = Gd.degree() == ords(Gd)
    log('gcd(S12, S13) mod P: degree %d, ord_s %d: %s' % (Gd.degree(), ords(Gd), 'a power of s' if pw else 'NOT a power of s'))
    ok = pw
    if LB0 is not None:
        ok = ok and ords(S12) == LB0
        log('ord_s S12 = %d vs exact lower bound LB_0 = %d: %s' % (ords(S12), LB0, 'EQUAL' if ords(S12) == LB0 else 'DIFFERENT'))
    if LBi is not None:
        ok = ok and S12.degree() == dA * dB - LBi
        log('deg S12 = %d vs d_A d_B - LB_inf = %d: %s' % (S12.degree(), dA * dB - LBi,
                                                          'EQUAL' if S12.degree() == dA * dB - LBi else 'DIFFERENT'))
    print('RESULT (closure, modular part at P = %d): %s' % (P, 'ALL CONDITIONS HOLD' if ok else 'CONDITIONS FAIL'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
