"""Shared helpers for M6: P1's matrix M_N from precomputed coefficient series (so that the eps-part of a dual
background gives dM exactly), kernels mod p, accident finder for GS jets (L3's method)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'L3'))
sys.path.insert(0, os.path.dirname(__file__))
import pickle
import numpy as np
import sympy as sp
from serp import Ser, P, inv_mod
from rigid_rank import load_lin, rref_mod_p, monos, ALPHA
from topblock import top_block
from gs_seed import gs_seed
from dser import DSer
from dgs import dgs_seed, full_bg

LIN_FUN, LIN_KEYS = load_lin()
with open('swarm/P1/linop.pkl', 'rb') as fh:
    _dat = pickle.load(fh)
NAMES = _dat['syms']
NUMF = sp.lambdify([sp.Symbol(nm) for nm in NAMES], _dat['num'], modules=[{}], cse=True)


def coef_args(bg):
    return LIN_FUN(bg)


def build_from_args(args, N, keys=LIN_KEYS, eqs=range(6)):
    """P1's build_matrix with the coefficient series given (list aligned with keys, objects with .a)."""
    cols = monos(N)
    ncol = 2 * len(cols)
    rowmaps, nrow = {}, 0
    dmax = {m: (N - 1 if m == 5 else N - 2) for m in eqs}
    for m in eqs:
        rm = -np.ones((N + 1, N + 1, N + 1), dtype=np.int64)
        for mono in monos(dmax[m]):
            rm[mono] = nrow
            nrow += 1
        rowmaps[m] = rm
    M = np.zeros((nrow, ncol), dtype=np.int64)
    ff = lambda a, k: int(np.prod([a - r for r in range(k)])) if k else 1
    for (m, jn), cser in zip(keys, args):
        if m not in rowmaps:
            continue
        comp = 0 if jn[0] == 'E' else 1
        al = ALPHA[jn[1:]]
        ca = cser.a
        for ci, (i, j, k) in enumerate(cols):
            if i < al[0] or j < al[1] or k < al[2]:
                continue
            fac = ff(i, al[0]) * ff(j, al[1]) * ff(k, al[2]) % P
            i0, j0, k0 = i - al[0], j - al[1], k - al[2]
            A = dmax[m] - (i0 + j0 + k0)
            if A < 0:
                continue
            rows = rowmaps[m][i0:i0 + A + 1, j0, k0:k0 + A + 1]
            blk = ca[:A + 1, :A + 1]
            ok = rows >= 0
            col = comp * len(cols) + ci
            M[rows[ok], col] = (M[rows[ok], col] + fac * blk[ok]) % P
    return M, cols


def M_of(bg, N):
    return build_from_args(coef_args(bg), N)


def dM_of(dbg, N):
    """value and eps-part matrices for a dual background."""
    args = coef_args(dbg)
    M0, cols = build_from_args([Ser(x.a, x.n) if isinstance(x, DSer) else x for x in args], N)
    M1, _ = build_from_args([Ser(x.b, x.n) if isinstance(x, DSer) else Ser(np.zeros_like(x.a), x.n) for x in args], N)
    return M0, M1, cols


def nullspace(M):
    """basis of the right kernel mod P (rows of returned array)."""
    rk, piv, R = rref_mod_p(M.copy())
    ncol = M.shape[1]
    free = [c for c in range(ncol) if c not in set(piv)]
    out = []
    for f in free:
        v = np.zeros(ncol, dtype=np.int64); v[f] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-R[i, f]) % P
        out.append(v)
    return np.array(out, dtype=np.int64).reshape(len(out), ncol)


def rank(M):
    return rref_mod_p(M.copy())[0]


def coldeg(cols):
    return np.array([sum(c) for c in cols] * 2)


def det_mod(A):
    A = A.copy() % P; n = len(A); d = 1
    for c in range(n):
        nz = np.nonzero(A[c:, c])[0]
        if len(nz) == 0:
            return 0
        k = c + nz[0]
        if k != c:
            A[[c, k]] = A[[k, c]]; d = -d
        d = d * int(A[c, c]) % P
        iv = inv_mod(int(A[c, c]))
        A[c + 1:] = (A[c + 1:] - (A[c + 1:, c:c + 1] * iv % P) * A[c][None, :]) % P
    return d % P


def find_accident(par, slot=3, idx=2, n=8, N=4, deg=12):
    """choose par[slot][idx] so that the top block Q_N has an extra kernel vector (Q_N affine in it; L3):
    a fixed maximal minor of Q(t) = Q0 + t Q1 is interpolated (degree <= deg) and its linear factors tried."""
    def Q_at(t):
        pp = [list(x) if isinstance(x, list) else x for x in par]
        pp[slot][idx] = int(t) % P
        M, cols = M_of(gs_seed(n, *pp), N)
        return top_block(M, N, cols)
    Qa, Qb, Qc = Q_at(0), Q_at(1), Q_at(2)
    assert not np.any((Qc - 2 * Qb + Qa) % P), 'Q not affine in the parameter'
    Q0, Q1 = Qa % P, (Qb - Qa) % P
    t0 = 12345
    Qt = (Q0 + t0 * Q1) % P
    rk, pivc, _ = rref_mod_p(Qt.copy())
    _, pivr, _ = rref_mod_p(Qt[:, pivc].T.copy())
    sub = lambda t: ((Q0 + t * Q1) % P)[np.ix_(pivr, pivc)]
    xs = list(range(1, deg + 3)); ys = [det_mod(sub(x)) for x in xs]
    tt = sp.Symbol('t')
    Vm = sp.Matrix([[pow(x, k, P) for k in range(len(xs))] for x in xs]).inv_mod(P)
    cf = [int(c) % P for c in (Vm * sp.Matrix(ys))]
    if cf[-1] or cf[-2]:
        return None, 'minor degree exceeds bound'
    poly = sp.Poly(list(reversed(cf)), tt, modulus=P)
    roots = []
    for f, e in sp.factor_list(poly.as_expr(), tt, modulus=P)[1]:
        fp = sp.Poly(f, tt, modulus=P)
        if fp.degree() == 1:
            a1, a0 = [int(c) % P for c in fp.all_coeffs()]
            roots.append((-a0 * inv_mod(a1)) % P)
    for z in roots:
        rkz = rank((Q0 + z * Q1) % P)
        if rkz == rk - 1:
            pp = [list(x) if isinstance(x, list) else x for x in par]
            pp[slot][idx] = int(z)
            return pp, f'accident at t*={z}: rank Q_{N} {rkz} (generic {rk}); minor degree {poly.degree()}, linear roots {len(roots)}'
    return None, f'no accident root (minor degree {poly.degree()}, linear roots {roots})'


def _bg(g, n):
    return full_bg({k: g[k] for k in ('E', 'F', 'b', 'w', 'C', 'P')}, n)
