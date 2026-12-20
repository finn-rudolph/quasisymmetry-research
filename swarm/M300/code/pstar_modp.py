"""M300: P* is a regular isolated point of V_sigma -- exact modulo primes.

Engine A's recurrence (eng.py: Taylor series at a point of Fix in tau = i t, real chart, X64's export) run over F_p
with first-order jets in the 8 unknowns of the chart k = 1, w = (gam, bet, rho, hF, hFF, omF, lFF, lGG): every
quantity is a vector (value, d/dw_1, ..., d/dw_8) mod p.  At the reduction of P* (M132 exact_point.json; sqrt(D),
gam = sqrt(gam^2) and bet = (gam bet)/gam in F_p) it prints
  - xi_2m mod p for m = 1..MMAX (all must vanish: positive control, P* solves every level-<=4 condition exactly);
  - the rank of the Jacobian of (xi_2, ..., xi_2m) in w, m = 8 .. MMAX, and the determinant for m = 8.
If det != 0 mod p, the Jacobian determinant at P* (an element of Q(sqrt D, gam), integral at the prime above p since
no division by p occurs) is nonzero, so P* is a regular, isolated zero of xi_2 = ... = xi_16 = 0 over C, hence an
isolated point of V_sigma = Fix cap {X^k Xi_4 = 0} in the chart k = 1 (isolated up to the scaling).
Controls: a random F_p point (xi_2m != 0); the series at the real P* in mpmath are eng.series_mp (validate.txt).
Primes: p > 2 MMAX (the recurrence divides by n <= 2 MMAX), p not dividing any denominator (checked).
Usage: swarm/sw run M300 swarm/M300/code/pstar_modp.py [MMAX] [nprimes]
"""
import json
import random
import sys
import time
from fractions import Fraction

import numpy as np

sys.path.insert(0, 'swarm/M300/code')
import eng  # noqa: E402

T0 = time.time()
MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 11
NPR = int(sys.argv[2]) if len(sys.argv) > 2 else 3
N = 2 * MMAX
NV = 8                                    # derivative directions


def isprime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def sqrt_mod(a, p):
    a %= p
    for x in range(p):
        if x * x % p == a:
            return x
    return None


class Jet:
    """vectors (value, 8 partials) mod p as numpy int64 (p < 2^20)"""
    p = None


def jmul(a, b, p):
    out = a[0] * b
    out[1:] += b[0] * a[1:]
    return out % p


def jinv(a, p):
    r = pow(int(a[0]), -1, p)
    out = (-(r * r) % p) * a % p
    out[0] = r
    return out


def series_modp(w, p, N):
    """w: list of 8 jets.  Returns xi (N+1 jets) as array (N+1, 9)."""
    def frac(c):
        c = Fraction(c)
        assert c.denominator % p, 'p divides a denominator'
        return c.numerator * pow(c.denominator, -1, p) % p
    par = w[3:8]
    mono = {}

    def pmval(pd):
        tot = np.zeros(NV + 1, np.int64)
        for pe, c in pd.items():
            if pe not in mono:
                v = np.zeros(NV + 1, np.int64)
                v[0] = 1
                for q, e in zip(par, pe):
                    for _ in range(e):
                        v = jmul(v, q, p)
                mono[pe] = v
            tot = (tot + frac(c) * mono[pe]) % p
        return tot

    def conv(a, b, n):
        s = np.zeros(NV + 1, np.int64)
        for k in range(n + 1):
            s = (s + jmul(a[k], b[n - k], p)) % p
        return s

    Z = lambda: np.zeros((N + 1, NV + 1), np.int64)  # noqa: E731
    X = [Z() for _ in range(13)]
    one = np.zeros(NV + 1, np.int64)
    one[0] = 1
    gam, bet, rho, hF = w[0], w[1], w[2], w[3]
    for v, val in ((0, one), (1, one), (2, gam), (3, gam), (4, bet), (5, bet), (6, rho), (7, rho),
                   (9, one), (10, one), (11, jinv(bet, p)), (12, jinv(bet, p))):
        X[v][0] = val
    regs = {k: [Z() for _ in eng.TAPE[k]] for k in eng.TAPE}
    R2s, R2m = Z(), Z()
    for n in range(N):
        for key in ('R2', 'E'):
            rg = regs[key]
            for r, op in enumerate(eng.TAPE[key]):
                if op[0] == 'm':
                    rg[r][n] = conv(X[op[1]], rg[op[2]], n)
                elif op[0] == 'a':
                    rg[r][n] = (rg[op[1]][n] + rg[op[2]][n]) % p
                elif n == 0:
                    rg[r][0] = pmval(op[1])
        R2s[n] = regs['R2'][-1][n]
        R2m[n] = R2s[n] * (-1)**n % p
        En = regs['E'][-1][n]
        inv2 = pow(2, -1, p)
        d = {0: (X[2][n] - 2 * conv(X[1], X[4], n)) % p,
             2: (-jmul(hF, X[0][n], p) + 2 * conv(X[3], X[4], n)) % p,
             4: (-X[6][n]) % p,
             6: R2s[n] % p,
             8: (-((conv(X[7], R2s, n) + conv(X[6], R2m, n)) * inv2 + En)) % p}
        s = (-1)**(n + 1)
        inv = pow(n + 1, -1, p)
        for v, val in d.items():
            X[v][n + 1] = val * inv % p
            if v != 8:
                X[v + 1][n + 1] = s * X[v][n + 1] % p
        acc = np.zeros(NV + 1, np.int64)
        for i in range(1, n + 2):
            acc = (acc + jmul(X[0][i], X[9][n + 1 - i], p)) % p
        X[9][n + 1] = (-jmul(X[9][0], acc, p)) % p
        X[10][n + 1] = s * X[9][n + 1] % p
        acc = np.zeros(NV + 1, np.int64)
        for i in range(1, n + 2):
            acc = (acc + jmul(X[4][i], X[11][n + 1 - i], p)) % p
        X[11][n + 1] = (-jmul(X[11][0], acc, p)) % p
        X[12][n + 1] = s * X[11][n + 1] % p

    def smul(a, b):
        out = Z()
        for n in range(N + 1):
            out[n] = conv(a, b, n)
        return out

    def ev(node):
        if node[0] == 'c':
            out = Z()
            out[0] = pmval(node[1])
            return out
        if node[0] == 'm':
            if node[2][0] == 'c':
                c = pmval(node[2][1])
                out = Z()
                for n in range(N + 1):
                    out[n] = jmul(c, X[node[1]][n], p)
                return out
            return smul(X[node[1]], ev(node[2]))
        return (ev(node[1]) + ev(node[2])) % p

    return ev(eng.H['Xi'])


def rank_det(M, p):
    """rank of an integer matrix mod p, and the determinant if square"""
    A = [list(map(int, row)) for row in M]
    m, n = len(A), len(A[0])
    rk, det = 0, 1
    for c in range(n):
        piv = next((r for r in range(rk, m) if A[r][c] % p), None)
        if piv is None:
            det = 0
            continue
        if piv != rk:
            A[rk], A[piv] = A[piv], A[rk]
            det = -det
        det = det * A[rk][c] % p
        iv = pow(A[rk][c], -1, p)
        for r in range(m):
            if r != rk and A[r][c] % p:
                f = A[r][c] * iv % p
                A[r] = [(x - f * y) % p for x, y in zip(A[r], A[rk])]
        rk += 1
    return rk, (det % p if m == n else None)


def jets(vals, p):
    out = []
    for i, v in enumerate(vals):
        a = np.zeros(NV + 1, np.int64)
        a[0] = v % p
        a[1 + i] = 1
        out.append(a)
    return out


d = json.load(open('swarm/M132/lane/exact_point.json'))
Dv = d['D']
names = ['rho', 'hF', 'hFF', 'omF', 'lFF', 'lGG']
print('P* (M132 exact_point.json), chart k = 1; xi_2m for m = 1..%d, Jacobian in w = (gam, bet, rho, hF, hFF, omF, lFF, lGG)' % MMAX)
done = 0
for p in range(2 * N + 1, 1 << 16):
    if done >= NPR or not isprime(p):
        continue
    s = sqrt_mod(Dv, p)
    if s is None or s == 0:
        continue
    try:
        for sgn in (1, -1):
            rt = sgn * s % p

            def val(name):
                a, b = d['coords'][name][:2]
                fa, fb = Fraction(a), Fraction(b)
                assert fa.denominator % p and fb.denominator % p
                return (fa.numerator * pow(fa.denominator, -1, p) + fb.numerator * pow(fb.denominator, -1, p) * rt) % p
            g2 = val('gam*gam')
            gam = sqrt_mod(g2, p)
            if gam is None or gam == 0:
                continue
            bet = val('gam*bet') * pow(gam, -1, p) % p
            assert bet * bet % p == val('bet*bet'), 'inconsistent bet'
            if bet == 0:
                continue
            w = [gam, bet] + [val(nm) for nm in names]
            t = time.time()
            xi = series_modp(jets(w, p), p, N)
            vals = [int(xi[2 * m][0]) for m in range(1, MMAX + 1)]
            J = [xi[2 * m][1:] for m in range(1, MMAX + 1)]
            rk8, det8 = rank_det(J[:8], p)
            ranks = [rank_det(J[:m], p)[0] for m in range(8, MMAX + 1)]
            print('p = %d, sqrt(D) = %d, (gam, bet, rho, hF, hFF, omF, lFF, lGG) = %s' % (p, rt, w))
            print('   xi_2m mod p, m = 1..%d: %s   (all zero: %s)' % (MMAX, vals, all(v == 0 for v in vals)))
            print('   Jacobian of xi_2..xi_16: rank %d, det = %d mod p;  ranks with xi_2..xi_2m, m = 8..%d: %s   (%.0f s)'
                  % (rk8, det8, MMAX, ranks, time.time() - t), flush=True)
            # negative control: a random point
            rnd = random.Random(p)
            wr = [rnd.randrange(1, p) for _ in range(8)]
            xr = series_modp(jets(wr, p), p, N)
            print('   control, random F_p point: xi_2..xi_8 mod p = %s' % [int(xr[2 * m][0]) for m in range(1, 5)])
            done += 1
            break
    except AssertionError as ex:
        print('p = %d skipped: %s' % (p, ex))
print('time %.0f s' % (time.time() - T0))
