"""M140: complex128 series engine for Phi = (w_0, Xi_4, M, L) and its derivatives along M126's level-<=4 flow X.

Float version of X73's rank_test.py (mod p), batched over many points: same inputs (X64's export r4_exact.json for
X and Xi_4; X73's res_L45.json for the level-5 rows), same definitions:
  - the orbit of X through a state x0 is a Taylor series in s (ordinary coefficients);
  - M(x(s)) solves the 4x4 system (W12, W21 and their frozen s-derivatives, m held constant) over the series ring;
  - L(x(s)) = h_FFFF solved from the H22 row with h_FFF := Xi_4(x(s)) and m := M(x(s)).
So D^j Phi at s = 0 is j! [s^j] Phi(s).

State order (complexified, bars independent): K0, Kb0, g0, gb0, Q0, Qb0, Q1, Qb1, J.
Constants: hF, hFF, omF, omG, lFF, lFG, lGG.
Arrays: states (B, 9) complex, consts (B, 7) complex.
"""
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
STATE = ['K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J']
CONSTS = ['hF', 'hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG']
NEW_W = ['mFFF', 'mFFG', 'mFGG', 'mGGG']

DATA = json.loads((ROOT / 'swarm/X64/lane/r4_exact.json').read_text())
RES = json.loads((ROOT / 'swarm/X73/brief/res_L45.json').read_text())


# ---------------------------------------------------------------- series arithmetic, arrays (..., T+1)
def smul(A, B):
    T = A.shape[-1] - 1
    C = np.zeros(np.broadcast_shapes(A.shape, B.shape), dtype=complex)
    for n in range(T + 1):
        acc = A[..., 0] * B[..., n]
        for k in range(1, n + 1):
            acc = acc + A[..., k] * B[..., n - k]
        C[..., n] = acc
    return C


def sinv(A):
    T = A.shape[-1] - 1
    B = np.zeros_like(A, dtype=complex)
    B[..., 0] = 1.0 / A[..., 0]
    for n in range(1, T + 1):
        acc = np.zeros(A.shape[:-1], dtype=complex)
        for k in range(1, n + 1):
            acc = acc + A[..., k] * B[..., n - k]
        B[..., n] = -B[..., 0] * acc
    return B


def deriv_series(A, j, T):
    """series of the j-th s-derivative to order T (A needs order >= T + j)."""
    out = np.zeros(A.shape[:-1] + (T + 1,), dtype=complex)
    for n in range(T + 1):
        f = 1.0
        for k in range(n + 1, n + j + 1):
            f *= k
        out[..., n] = A[..., n + j] * f
    return out


# ---------------------------------------------------------------- compiled polynomials
class Poly:
    """terms (num, den, [(var, e), ...]) -> coefficient vector and exponent matrices; 'I' folded in."""

    def __init__(self, terms, linear=()):
        self.parts = {}
        groups = {None: []}
        for u in linear:
            groups[u] = []
        for num, den, mono in terms:
            c = complex(num / den)
            rest = []
            us = []
            for v, e in mono:
                if v == 'I':
                    c *= 1j ** e
                elif v in linear:
                    us.append((v, e))
                else:
                    rest.append((v, e))
            if us:
                assert len(us) == 1 and us[0][1] == 1, ('not linear', mono)
                groups[us[0][0]].append((c, rest))
            else:
                groups[None].append((c, rest))
        for key, lst in groups.items():
            vars_ = sorted({v for _, r in lst for v, _ in r})
            E = np.zeros((len(lst), len(vars_)), dtype=np.int64)
            coef = np.array([c for c, _ in lst], dtype=complex)
            for t, (_, r) in enumerate(lst):
                for v, e in r:
                    E[t, vars_.index(v)] += e
            self.parts[key] = (coef, vars_, E)

    def eval(self, env, T, key=None, pow_cache=None):
        """env: var -> series array (B, T+1) (scalars: constant series). Returns (B, T+1)."""
        coef, vars_, E = self.parts[key]
        if len(coef) == 0:
            B = next(iter(env.values())).shape[0]
            return np.zeros((B, T + 1), dtype=complex)
        if pow_cache is None:
            pow_cache = {}
        B = next(iter(env.values())).shape[0]
        # split: scalar variables (order-0 only) are applied as (nt, B) factors
        S = np.zeros((len(coef), B, T + 1), dtype=complex)
        S[:, :, 0] = coef[:, None]
        for col, v in enumerate(vars_):
            ex = E[:, col]
            idx = np.nonzero(ex)[0]
            if len(idx) == 0:
                continue
            emax = int(ex.max())
            P = pow_cache.get(v)
            if P is None or P.shape[0] <= emax:
                base = env[v][:, :T + 1]
                P = np.zeros((emax + 1, B, T + 1), dtype=complex)
                P[0, :, 0] = 1.0
                for e in range(1, emax + 1):
                    P[e] = smul(P[e - 1], base)
                pow_cache[v] = P
            fac = P[ex[idx]]
            if np.all(np.abs(env[v][:, 1:T + 1]) == 0):
                S[idx] = S[idx] * fac[:, :, :1]
            else:
                S[idx] = smul(S[idx], fac)
        return S.sum(axis=0)


POLY_X = {k: Poly(DATA[k]) for k in ('Q2', 'Qb2', 'ImQQ3')}
POLY_XI = Poly(DATA['Xi'])
POLY_W = {k: Poly(RES[k], NEW_W) for k in ('L5_W12', 'L5_W21')}
POLY_H22 = Poly(RES['L5_H22'], NEW_W + ['hFFFF'])
_POLY_OTHER = {}


def poly_other(k):
    if k not in _POLY_OTHER:
        lin = NEW_W + ['hFFFF'] if k.startswith('L5') else []
        _POLY_OTHER[k] = Poly(RES[k], lin)
    return _POLY_OTHER[k]


def const_env(consts, T):
    B = consts.shape[0]
    env = {}
    for i, c in enumerate(CONSTS):
        a = np.zeros((B, T + 1), dtype=complex)
        a[:, 0] = consts[:, i]
        env[c] = a
    return env


def orbit(x0, consts, N):
    """Taylor series (B, N+1) of each state coordinate along X through x0."""
    B = x0.shape[0]
    Y = {}
    for i, v in enumerate(STATE):
        A = np.zeros((B, N + 1), dtype=complex)
        A[:, 0] = x0[:, i]
        Y[v] = A
    hF = consts[:, 0][:, None]
    half_i = -0.5j
    for n in range(N):
        env = {v: Y[v][:, :n + 1] for v in STATE}
        env['u0'] = sinv(env['K0'])
        env['ub0'] = sinv(env['Kb0'])
        env['q0'] = sinv(env['Q0'])
        env['qb0'] = sinv(env['Qb0'])
        env.update(const_env(consts, n))
        cache = {}
        Q2 = POLY_X['Q2'].eval(env, n, pow_cache=cache)
        Qb2 = POLY_X['Qb2'].eval(env, n, pow_cache=cache)
        Im3 = POLY_X['ImQQ3'].eval(env, n, pow_cache=cache)
        K, Kb, g, gb, Q, Qb, Q1, Qb1 = (env[v] for v in STATE[:8])
        rhs = {
            'K0': g - 2 * smul(Kb, Q), 'Kb0': gb - 2 * smul(K, Qb),
            'g0': hF * K - 2 * smul(gb, Q), 'gb0': hF * Kb - 2 * smul(g, Qb),
            'Q0': Q1, 'Qb0': Qb1, 'Q1': Q2, 'Qb1': Qb2,
            'J': (smul(Q2, Qb1) - smul(Qb2, Q1)) * half_i + Im3,
        }
        for v in STATE:
            Y[v][:, n + 1] = rhs[v][:, n] / (n + 1)
    return Y


def solve_series(Amat, bvec):
    """Amat (B, n, n, T+1), bvec (B, n, T+1): series solution x (B, n, T+1) of Amat x = bvec."""
    T = Amat.shape[-1] - 1
    A0 = Amat[..., 0]
    x = np.zeros(bvec.shape, dtype=complex)
    for n in range(T + 1):
        rhs = bvec[..., n].copy()
        for k in range(1, n + 1):
            rhs -= np.einsum('bij,bj->bi', Amat[..., k], x[..., n - k])
        x[..., n] = np.linalg.solve(A0, rhs[..., None])[..., 0]
    return x


def phi_series(x0, consts, J, extra_k=3, checks=False):
    """Series of Phi along the orbit through x0, to order J; and k = K Kb to order max(J, extra_k).

    Returns dict with arrays: 'k' (B, Tk+1), 'w0' (B,), 'Xi' (B, J+1), 'M' (B, 4, J+1), 'L' (B, J+1),
    'a', 'b' (B,), 'detA0' (B,) (the 4x4 cubic system at s = 0), 'Da', 'Db' (B,).
    """
    TW = J + 1                          # rows W needed to order J+1 (frozen derivative)
    N = max(TW + 6, extra_k + 1, J + 6)
    Y = orbit(x0, consts, N)
    B = x0.shape[0]
    out = {}
    Tk = max(J, extra_k)
    out['k'] = smul(Y['K0'][:, :Tk + 1], Y['Kb0'][:, :Tk + 1])
    K, Kb, g, gb = (Y[v][:, 0] for v in ('K0', 'Kb0', 'g0', 'gb0'))
    out['w0'] = -2j * (Kb * g - K * gb)
    a_s = smul(Y['g0'][:, :3], sinv(Y['K0'][:, :3]))
    b_s = smul(Y['gb0'][:, :3], sinv(Y['Kb0'][:, :3]))
    out['a'], out['b'] = a_s[:, 0], b_s[:, 0]
    out['Da'], out['Db'] = a_s[:, 1], b_s[:, 1]
    # environment for the rows, to order TW
    def env_rows(T):
        env = {'K0': Y['K0'][:, :T + 1], 'Kb0': Y['Kb0'][:, :T + 1],
               'g0': Y['g0'][:, :T + 1], 'gb0': Y['gb0'][:, :T + 1], 'J': Y['J'][:, :T + 1]}
        env['u0'] = sinv(env['K0'])
        env['ub0'] = sinv(env['Kb0'])
        for jj in range(7):
            env['Q%d' % jj] = deriv_series(Y['Q0'], jj, T)
            env['Qb%d' % jj] = deriv_series(Y['Qb0'], jj, T)
        env['q0'] = sinv(env['Q0'])
        env['qb0'] = sinv(env['Qb0'])
        env.update(const_env(consts, T))
        return env
    envW = env_rows(TW)
    cache = {}
    W = {}
    for key, P in POLY_W.items():
        W[key] = {u: P.eval(envW, TW, u, cache) for u in [None] + NEW_W}
    # 4x4 system over series to order J: rows W12, W21, W12', W21'
    Amat = np.zeros((B, 4, 4, J + 1), dtype=complex)
    bvec = np.zeros((B, 4, J + 1), dtype=complex)
    for r, key in enumerate(('L5_W12', 'L5_W21')):
        for c, u in enumerate(NEW_W):
            Amat[:, r, c] = W[key][u][:, :J + 1]
            Amat[:, r + 2, c] = deriv_series(W[key][u], 1, J)
        bvec[:, r] = -W[key][None][:, :J + 1]
        bvec[:, r + 2] = -deriv_series(W[key][None], 1, J)
    out['detA0'] = np.linalg.det(Amat[..., 0])
    Mser = solve_series(Amat, bvec)
    out['M'] = Mser
    # Xi_4 series to order J
    envX = {v: Y[v][:, :J + 1] for v in STATE}
    envX['u0'] = sinv(envX['K0'])
    envX['ub0'] = sinv(envX['Kb0'])
    envX['q0'] = sinv(envX['Q0'])
    envX['qb0'] = sinv(envX['Qb0'])
    envX.update(const_env(consts, J))
    Xi = POLY_XI.eval(envX, J)
    out['Xi'] = Xi
    # L from H22, order J
    envH = env_rows(J)
    envH['hFFF'] = Xi
    cacheH = {}
    H = {u: POLY_H22.eval(envH, J, u, cacheH) for u in [None] + NEW_W + ['hFFFF']}
    acc = H[None].copy()
    for c, u in enumerate(NEW_W):
        acc += smul(H[u], Mser[:, c])
    out['L'] = -smul(acc, sinv(H['hFFFF']))
    if checks:
        out['checks'] = level_checks(envH, Xi, Mser, out['L'], J)
    return out


def level_checks(envH, Xi, Mser, L, J):
    """Pointwise (s^0) residuals: level-4 rows with h_FFF = Xi_4, all seven level-5 rows with (M, L)."""
    res = {}
    for k in ('L4_W11', 'L4_H03', 'L4_H12', 'L4_H21', 'L4_H30'):
        P = poly_other(k)
        res[k] = np.abs(P.eval(envH, J, None)[:, 0])
    for k in ('L5_W12', 'L5_W21', 'L5_H04', 'L5_H13', 'L5_H22', 'L5_H31', 'L5_H40'):
        P = poly_other(k)
        tot = P.eval(envH, J, None)[:, 0].copy()
        scale = np.abs(tot)
        for c, u in enumerate(NEW_W):
            t = P.eval(envH, J, u)[:, 0] * Mser[:, c, 0]
            tot += t
            scale = np.maximum(scale, np.abs(t))
        t = P.eval(envH, J, 'hFFFF')[:, 0] * L[:, 0]
        tot += t
        scale = np.maximum(scale, np.abs(t))
        res[k] = np.abs(tot) / scale
    return res


# ---------------------------------------------------------------- real chart
def real_state(z, w0=6.0):
    """z (B, 14) real: (log kappa, Re g, Re Q, Im Q, Re Q1, Im Q1, J, hF, hFF, omF, omG, lFF, lFG, lGG).
    Frame fixed by K = Kb = kappa > 0; Im g = w0 / (4 kappa) (w_0 = 4 K Im g)."""
    z = np.atleast_2d(z)
    kap = np.exp(z[:, 0])
    g = z[:, 1] + 1j * w0 / (4 * kap)
    Q = z[:, 2] + 1j * z[:, 3]
    Q1 = z[:, 4] + 1j * z[:, 5]
    x0 = np.stack([kap + 0j, kap + 0j, g, np.conj(g), Q, np.conj(Q), Q1, np.conj(Q1), z[:, 6] + 0j], axis=1)
    consts = z[:, 7:14].astype(complex)
    return x0, consts


def cubic_AAA(Mcoef, a):
    """M(A,A,A) with A = (1, a): Mcoef (..., 4) components (FFF, FFG, FGG, GGG)."""
    return Mcoef[..., 0] + 3 * a * Mcoef[..., 1] + 3 * a ** 2 * Mcoef[..., 2] + a ** 3 * Mcoef[..., 3]
