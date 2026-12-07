"""Referee check of M153 finding 1 (modchain.py), independent of M153's code and of flint's resultant.

Input: M152's intermediate RV_k (scratch/M152/nz_resV.pkl, regenerable by M152's generator; read only).
Own parser (sympy), own division by q, own Sylvester matrices at formal U-degrees, own batched modular determinants
(numpy int64, primes < 2^31), own interpolation and CRT.  Steps:
  1. B_k = RV_k / q^j (exact division over Q, sympy), primitive integer form; sizes.
  2. Formal W0-degree / order bounds of the Sylvester determinant (assignment problem, scipy) and the row-max bound.
  3. Rbar_i = Res_U(B_3P, B_k) mod p for 6 primes, by evaluating det Syl at D+1 points and interpolating:
     degree and order at W0 = 0, gcd of the W0-stripped reductions (own Euclid mod p).
  4. Generic test: random coefficients mod p on the same (U, W0)-supports; degree and order of the resultant.
     If the random resultant reaches the Sylvester bound, no bound that depends only on the supports can certify
     the true degree: the drop is coefficient-specific.
  5. (--crt) Exact R_i over Z by CRT with enough primes to exceed twice a Hadamard bound (Route B of M153), own code;
     true degree, order, coefficient bit size; then the sound modular gcd with exact guards.
  6. (--crt) The brief writer's pair scratch/M152/nz_RU.pkl: degrees, orders, relation to the exact R_i.
Run: SW_CORES=8-13 SW_MEM_GB=2 swarm/sw run M153 swarm/M153/review/modguard_check.py scratch/M152/nz_resV.pkl [--crt]
"""
import math, pickle, random, sys, time
import numpy as np
import sympy as sp
from scipy.optimize import linear_sum_assignment

T0 = time.time()
U, W = sp.symbols('U W0')
d = pickle.load(open(sys.argv[1], 'rb'))
q = sp.Poly(160*U**2 - 1262*U + 2491, U, W, domain='QQ')


def to_int_coeffs(P):
    """primitive integer multiple; returns dict (i, j) -> int for U^i W0^j"""
    dd = P.as_dict()
    den = 1
    for c in dd.values():
        den = sp.ilcm(den, sp.Rational(c).q)
    zi = {e: int(sp.Rational(c) * den) for e, c in dd.items()}
    g = 0
    for v in zi.values():
        g = math.gcd(g, v)
    return {e: v // g for e, v in zi.items()}


B = {}
for k in ('3P', '34', '45'):
    P = sp.Poly(sp.sympify(d[k].replace('^', '**'), locals={'U': U, 'W0': W}), U, W, domain='QQ')
    mW = min(e[1] for e in P.monoms())
    assert mW == 0, (k, mW)
    j = 0
    while True:
        Qt, R = sp.div(P, q)
        if not R.is_zero:
            break
        P, j = Qt, j + 1
    B[k] = to_int_coeffs(P)
    degU = max(e[0] for e in B[k]); degW = max(e[1] for e in B[k])
    bits = max(abs(v).bit_length() for v in B[k].values())
    print(f'B_{k} = RV_{k}/q^{j}: {len(B[k])} terms, deg_U {degU}, deg_W0 {degW}, max coefficient {bits} bits',
          flush=True)
print(f'parse+divide {time.time()-T0:.1f} s', flush=True)


def ucoeffs(f):
    """list over U-degree i (0..m) of dict W0-exp -> int"""
    m = max(e[0] for e in f)
    out = [dict() for _ in range(m + 1)]
    for (i, jj), c in f.items():
        out[i][jj] = c
    return out


def syl_layout(f, g):
    """Sylvester matrix at formal U-degrees m, n: entry (r, c) -> (which, U-degree) or None"""
    a, b = ucoeffs(f), ucoeffs(g)
    m, n = len(a) - 1, len(b) - 1
    N = m + n
    lay = [[None] * N for _ in range(N)]
    for r in range(n):
        for i in range(m + 1):
            lay[r][r + i] = (0, m - i)
    for r in range(m):
        for i in range(n + 1):
            lay[n + r][r + i] = (1, n - i)
    return a, b, m, n, N, lay


def formal_bounds(f, g):
    a, b, m, n, N, lay = syl_layout(f, g)
    NEG, BIG = -10 ** 6, 10 ** 6
    dg = np.full((N, N), NEG); od = np.full((N, N), BIG)
    for r in range(N):
        for c in range(N):
            if lay[r][c] is None:
                continue
            w, i = lay[r][c]
            cd = (a if w == 0 else b)[i]
            if cd:
                dg[r, c] = max(cd); od[r, c] = min(cd)
    ri, ci = linear_sum_assignment(dg, maximize=True)
    D = int(dg[ri, ci].sum())
    ri, ci = linear_sum_assignment(od)
    L = int(od[ri, ci].sum())
    rowmax = int(sum(max(x for x in dg[r] if x > NEG) for r in range(N)))
    return D, L, rowmax, N


def modpow_vec(x, e, p):
    r = np.ones_like(x); x = x % p
    while e:
        if e & 1:
            r = r * x % p
        x = x * x % p
        e >>= 1
    return r


def batched_det_mod(A, p):
    """A: (K, N, N) int64 with entries in [0, p); determinants mod p"""
    A = A.copy()
    K, N, _ = A.shape
    det = np.ones(K, dtype=np.int64)
    idx = np.arange(K)
    for k in range(N):
        nz = A[:, k:, k] != 0
        has = nz.any(axis=1)
        piv = np.argmax(nz, axis=1) + k
        det[~has] = 0
        rk = A[idx, k, :].copy(); rp = A[idx, piv, :].copy()
        A[idx, k, :] = rp; A[idx, piv, :] = rk
        sw = (piv != k) & has
        det[sw] = (p - det[sw]) % p
        pv = np.where(has, A[:, k, k], 1)
        det = det * pv % p
        inv = modpow_vec(pv, p - 2, p)
        if k + 1 < N:
            fac = A[:, k + 1:, k] * inv[:, None] % p
            fac[~has] = 0
            A[:, k + 1:, k:] = (A[:, k + 1:, k:] - fac[:, :, None] * A[:, None, k, k:] % p) % p
    return det


def eval_entries(cd_list, p, pts):
    """for each U-degree i: values mod p of the W0-polynomial at pts"""
    out = []
    for cd in cd_list:
        v = np.zeros(len(pts), dtype=np.int64)
        for jj, c in cd.items():
            v = (v + (c % p) * modpow_list(pts, jj, p)) % p
        out.append(v)
    return out


_powcache = {}
def modpow_list(pts, e, p):
    key = (len(pts), e, p)
    if key not in _powcache:
        _powcache[key] = modpow_vec(np.array(pts, dtype=np.int64), e, p)
    return _powcache[key]


def res_mod_p(f, g, p, D):
    """Res_U(f, g) mod p at formal degrees, as coefficient list (index = W0-degree, length D+1)"""
    a, b, m, n, N, lay = syl_layout(f, g)
    pts = list(range(D + 1))
    ea, eb = eval_entries(a, p, pts), eval_entries(b, p, pts)
    K = len(pts)
    A = np.zeros((K, N, N), dtype=np.int64)
    for r in range(N):
        for c in range(N):
            if lay[r][c] is not None:
                w, i = lay[r][c]
                A[:, r, c] = (ea if w == 0 else eb)[i]
    vals = batched_det_mod(A, p)
    return interp(vals, p)


def interp(vals, p):
    """values at x = 0..D -> coefficients (Newton divided differences, x_i - x_{i-j} = j)"""
    n = len(vals)
    dd = np.array(vals, dtype=np.int64) % p
    for j in range(1, n):
        invj = pow(j, p - 2, p)
        dd[j:] = (dd[j:] - dd[j - 1:-1]) % p * invj % p
    coef = np.zeros(n, dtype=np.int64)
    coef[0] = dd[n - 1]
    deg = 0
    for j in range(n - 2, -1, -1):
        # coef <- coef * (x - j) + dd[j]
        new = np.zeros(n, dtype=np.int64)
        new[1:deg + 2] = coef[:deg + 1]
        new[:deg + 1] = (new[:deg + 1] - coef[:deg + 1] * j % p) % p
        new[0] = (new[0] + dd[j]) % p
        coef = new
        deg += 1
    return [int(x) for x in coef]


def deg_ord(c):
    nz = [i for i, x in enumerate(c) if x % 1 != 0 or x != 0]
    return (max(nz), min(nz)) if nz else (None, None)


def polygcd_mod(a, b, p):
    """gcd of coefficient lists mod p (own Euclid); returns degree"""
    def trim(x):
        x = [v % p for v in x]
        while x and x[-1] == 0:
            x.pop()
        return x
    a, b = trim(a), trim(b)
    while b:
        inv = pow(b[-1], p - 2, p)
        while len(a) >= len(b) and a:
            f = a[-1] * inv % p
            s = len(a) - len(b)
            for i in range(len(b)):
                a[s + i] = (a[s + i] - f * b[i]) % p
            a = trim(a)
        a, b = b, a
    return len(a) - 1


pairs = [('3P', '34'), ('3P', '45')]
FB = {}
for a, b in pairs:
    D, L, rowmax, N = formal_bounds(B[a], B[b])
    FB[(a, b)] = (D, L)
    print(f'Res_U(B_{a}, B_{b}): Sylvester order {N}; assignment bounds deg <= {D}, ord >= {L}; row-max {rowmax}',
          flush=True)

primes = [2147483647, 2147483629, 2147483587, 2147483579, 2147483563, 65521]
for p in primes:
    t0 = time.time()
    S = []
    line = []
    for a, b in pairs:
        D, L = FB[(a, b)]
        c = res_mod_p(B[a], B[b], p, D)
        hi, lo = deg_ord(c)
        line.append(f'Rbar_{a}{b} deg {hi} ord {lo}')
        S.append(c[lo:hi + 1])
    g = polygcd_mod(S[0], S[1], p)
    print(f'p={p}: ' + '; '.join(line) + f'; gcd of W0-stripped reductions: degree {g} ({time.time()-t0:.2f} s)',
          flush=True)

# generic test: random coefficients on the same supports
rng = random.Random(20261207)
p = 2147483647
for trial in range(3):
    line = []
    for a, b in pairs:
        D, L = FB[(a, b)]
        fa = {e: rng.randrange(1, p) for e in B[a]}
        fb = {e: rng.randrange(1, p) for e in B[b]}
        hi, lo = deg_ord(res_mod_p(fa, fb, p, D))
        line.append(f'random on supp(B_{a}), supp(B_{b}): deg {hi} ord {lo} (bounds {D}, {L})')
    print(f'generic trial {trial}: ' + '; '.join(line), flush=True)

if '--crt' in sys.argv:
    from sympy import prevprime
    EX = {}
    for a, b in pairs:
        t0 = time.time()
        D, L = FB[(a, b)]
        A_, B_, m, n, N, lay = syl_layout(B[a], B[b])
        l1a = [sum(abs(c) for c in cd.values()) for cd in A_]
        l1b = [sum(abs(c) for c in cd.values()) for cd in B_]
        # Hadamard on |w| = 1: n rows carry f's coefficients, m rows g's; coefficient <= max |R| on the circle
        lg = n * 0.5 * math.log2(sum(x * x for x in l1a)) + m * 0.5 * math.log2(sum(x * x for x in l1b))
        need = lg + 2
        M, X = 1, [0] * (D + 1)
        pr, used = 2 ** 31, 0
        while math.log2(M) < need:
            pr = prevprime(pr)
            c = res_mod_p(B[a], B[b], pr, D)
            invM = pow(M % pr, pr - 2, pr)
            X = [x + M * (((ci - x) % pr) * invM % pr) for x, ci in zip(X, c)]
            M *= pr
            used += 1
        X = [x - M if x > M // 2 else x for x in X]
        hi, lo = deg_ord(X)
        bits = max(abs(x).bit_length() for x in X)
        EX[(a, b)] = X
        print(f'exact Res_U(B_{a}, B_{b}) by CRT: Hadamard {lg:.0f} bits, {used} primes < 2^31; degree {hi}, '
              f'order {lo}, max coefficient {bits} bits; {time.time()-t0:.1f} s', flush=True)
    # sound modular closing with exact guards
    S = []
    for (a, b), X in EX.items():
        hi, lo = deg_ord(X)
        S.append((X[lo:hi + 1], hi, lo))
    for p in (65521, 2147483647):
        ok = all(s[0][-1] % p != 0 for s in S)
        g = polygcd_mod([x % p for x in S[0][0]], [x % p for x in S[1][0]], p)
        print(f'exact guards: p={p} keeps both leading coefficients: {ok}; gcd mod p of R_i/W0^ord_i: degree {g}',
              flush=True)
    # the brief writer's pair
    try:
        dr = pickle.load(open(sys.argv[1].replace('nz_resV', 'nz_RU'), 'rb'))
        Wp = sp.Symbol('W0')
        for k, v in dr.items():
            P = sp.Poly(sp.sympify(v.replace('^', '**'), locals={'W0': Wp}), Wp, domain='QQ')
            cs = P.all_coeffs()[::-1]
            nzs = [i for i, c in enumerate(cs) if c != 0]
            print(f'nz_RU {k}: degree {max(nzs)}, order {min(nzs)}', flush=True)
            for (a, b), X in EX.items():
                Pi = sp.Poly(list(reversed(X)), Wp, domain='QQ')
                G = sp.gcd(P, Pi)
                print(f'   gcd with exact Res_U(B_{a}, B_{b}): degree {G.degree()}', flush=True)
    except FileNotFoundError:
        print('nz_RU.pkl not found; skipped')
print(f'DONE {time.time()-T0:.1f} s')
