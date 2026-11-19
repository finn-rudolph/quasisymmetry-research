"""M43: weighted initial forms of psi_1..3 near the boundary branch through O* tangent to a = 0, in coordinates
(sigma, at, b) with a = b^2 A(b) + at (A from branch0's Newton), weights (w_sigma, w_at, 1).  Exact at a rational p.
usage: branch_w.py h,g,s T  ws,wa [ws,wa ...]"""
import sys, os, time
from fractions import Fraction
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ostar import local


def branch_A(psi, N):
    """a = b^2 A(b) on psi_3(0, a, b) = 0 (Newton, coefficient by coefficient); returns A[0..N-6]"""
    A = [Fraction(0)] * (N + 1)
    d3 = sum(c for (k, l, m), c in psi[2].items() if k == 0 and l == 1 and m == 3)
    for it in range(N - 5):
        s = subst(psi[2], A, N, keep_sigma_at=False)
        coeffs = [s.get((0, 0, i), Fraction(0)) for i in range(N + 1)]
        nz = [i for i, v in enumerate(coeffs) if v != 0]
        if not nz or nz[0] - 5 > N - 6:
            break
        A[nz[0] - 5] -= coeffs[nz[0]] / d3
    return A


def subst(ps, A, N, keep_sigma_at=True):
    """psi(sigma, b^2 A(b) + at, b) as dict {(k, l', m'): c}, total degree <= N"""
    # powers of (b^2 A(b)) as b-series
    out = {}
    cache = {0: {0: Fraction(1)}}
    def bpow(r):
        if r not in cache:
            prev = bpow(r - 1)
            cur = {}
            for i, x in prev.items():
                for j, y in enumerate(A):
                    if y and i + j + 2 <= N:
                        cur[i + j + 2] = cur.get(i + j + 2, 0) + x * y
            cache[r] = cur
        return cache[r]
    for (k, l, m), c in ps.items():
        if not keep_sigma_at and k > 0:
            continue
        for lp in range(l + 1):
            if not keep_sigma_at and lp > 0:
                continue
            cf = c * comb(l, lp)
            for i, x in bpow(l - lp).items():
                key = (k, lp, m + i)
                if sum(key) <= N:
                    out[key] = out.get(key, 0) + cf * x
    return {kk: v for kk, v in out.items() if v != 0}


def initial(d, w):
    if not d:
        return None, {}
    lo = min(w[0] * k + w[1] * l + m for (k, l, m) in d)
    return lo, {kk: v for kk, v in d.items() if w[0] * kk[0] + w[1] * kk[1] + kk[2] == lo}


if __name__ == '__main__':
    t0 = time.time()
    pt = tuple(Fraction(v) for v in sys.argv[1].split(','))
    T = int(sys.argv[2])
    L = local(pt, T)
    psi = L['psi']
    A = branch_A(psi, T)
    print('p', [str(v) for v in pt], 'T', T, 'A', [str(x) for x in A[:4]], '%.1fs' % (time.time() - t0))
    Q = [subst(ps, A, T) for ps in psi]
    for wtxt in sys.argv[3:]:
        w = tuple(Fraction(x) for x in wtxt.split(','))
        print('weights sigma:%s at:%s b:1' % (w[0], w[1]))
        for i, q in enumerate(Q):
            lo, ini = initial(q, w)
            print('   psi_%d: weight %s, initial %s' % (i + 1, lo, {kk: str(v) for kk, v in sorted(ini.items())}))
