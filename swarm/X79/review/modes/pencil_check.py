"""Referee check of modes/axis_spectrum.md, Sections 1-4 (own derivation of the angular mode pencil).
v = exp(t phi)(a e_R + b e_phi + c e_z); cylindrical strain with d/dphi -> t; field direction (r, 1, -q), q = s_R, r = s_z
for a normalized flux s with a critical point at (R, z) = (1, 0) (no Grad-Shafranov needed, as the claim states).
Equations (multiplied by R): div, and the three rows of (sym Dv) B = 0, through meridional degree n-1, unknowns through n.
Claim checked: for t generic, ker M(t) is inside ker P (P = degree-0 and degree-1 coefficients of a, b, c), n = 9.
At t = 0, +-i the Killing modes must violate the inclusion (sanity check of the pencil)."""
import sys, json, random
import numpy as np
from flint import nmod_mat

p = 40009  # = 1 mod 4, so i exists
I_ = next(x for x in range(2, p) if pow(x, 2, p) == p - 1)


def pmul(A, B, N):
    out = np.zeros((N + 1, N + 1), dtype=np.int64)
    for i in range(N + 1):
        for j in range(N + 1 - i):
            v = int(A[i, j])
            if v:
                for k in range(N + 1 - i - j):
                    m = N + 1 - i - j - k
                    out[i + k, j:j + m] = (out[i + k, j:j + m] + v * B[k, :m]) % p
    return out


def build(svals, n, t):
    N = n + 1
    s = np.zeros((N + 2, N + 2), dtype=np.int64)
    for (i, j), v in svals.items():
        if i + j <= N + 1:
            s[i, j] = v % p
    q = np.zeros((N + 1, N + 1), dtype=np.int64); r = np.zeros_like(q)
    for i in range(N + 1):
        for j in range(N + 1 - i):
            q[i, j] = (i + 1) * s[i + 1, j] % p
            r[i, j] = (j + 1) * s[i, j + 1] % p
    R = np.zeros_like(q); R[0, 0] = 1; R[1, 0] = 1
    one = np.zeros_like(q); one[0, 0] = 1
    Rr = pmul(R, r, N); Rq = pmul(R, q, N)
    h = pow(2, -1, p)
    mons = [(i, j) for d in range(n + 1) for i in range(d + 1) for j in [d - i]]
    rows_m = [(i, j) for d in range(n) for i in range(d + 1) for j in [d - i]]
    ridx = {m: k for k, m in enumerate(rows_m)}
    nr = len(rows_m); nc = len(mons)
    M = np.zeros((4 * nr, 3 * nc), dtype=np.int64)

    def add(eq, comp, col, coeff, dmon, factor):
        # contribution factor * coeff * x^dmon to equation eq, truncated to degree n-1
        if dmon is None:
            return
        for (i, j), k in ridx.items():
            a, b = i - dmon[0], j - dmon[1]
            if a >= 0 and b >= 0 and coeff[a, b]:
                M[eq * nr + k, comp * nc + col] = (M[eq * nr + k, comp * nc + col] + factor * int(coeff[a, b])) % p

    for col, (i, j) in enumerate(mons):
        f = (i, j)
        dR = (i - 1, j) if i else None; dz = (i, j - 1) if j else None
        # components: 0 = a, 1 = b, 2 = c
        # div*R: R a_R + a + t b + R c_z
        add(0, 0, col, R, dR, i); add(0, 0, col, one, f, 1); add(0, 1, col, one, f, t); add(0, 2, col, R, dz, j)
        # row R: R r a_R + (t a + R b_R - b)/2 - R q (a_z + c_R)/2
        add(1, 0, col, Rr, dR, i); add(1, 0, col, one, f, t * h); add(1, 1, col, R, dR, i * h); add(1, 1, col, one, f, -h)
        add(1, 0, col, Rq, dz, -j * h); add(1, 2, col, Rq, dR, -i * h)
        # row phi: r (t a + R b_R - b)/2 + (t b + a) - q (R b_z + t c)/2
        add(2, 0, col, r, f, t * h); add(2, 1, col, pmul(r, R, N), dR, i * h); add(2, 1, col, r, f, -h)
        add(2, 1, col, one, f, t); add(2, 0, col, one, f, 1)
        add(2, 1, col, pmul(q, R, N), dz, -j * h); add(2, 2, col, q, f, -t * h)
        # row z: R r (a_z + c_R)/2 + (R b_z + t c)/2 - R q c_z
        add(3, 0, col, Rr, dz, j * h); add(3, 2, col, Rr, dR, i * h); add(3, 1, col, R, dz, j * h)
        add(3, 2, col, one, f, t * h); add(3, 2, col, Rq, dz, -j)
    Pm = np.zeros((9, 3 * nc), dtype=np.int64)
    k = 0
    for comp in range(3):
        for m in [(0, 0), (1, 0), (0, 1)]:
            Pm[k, comp * nc + mons.index(m)] = 1; k += 1
    return M, Pm


def rk(A):
    return nmod_mat(A.tolist(), p).rank()


def flux(seed, kind):
    rng = random.Random(seed)
    sv = {}
    for d in range(2, 14):
        for i in range(d + 1):
            sv[(i, d - i)] = rng.randrange(p)
    if kind == 'round':
        sv[(2, 0)] = sv[(0, 2)]; sv[(1, 1)] = 0
    return sv


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 9
    for kind in ('generic', 'round'):
        for seed in (1, 2):
            sv = flux(seed, kind)
            out = dict(kind=kind, seed=seed, n=n)
            for name, t in (('rand1', 12345), ('rand2', 777), ('0', 0), ('i', I_), ('-i', p - I_)):
                M, P = build(sv, n, t)
                r1 = rk(M); r2 = rk(np.vstack([M, P]))
                out[name] = dict(nullity=3 * M.shape[1] // 3 - r1, P_excess=r2 - r1)
            print(json.dumps(out), flush=True)

