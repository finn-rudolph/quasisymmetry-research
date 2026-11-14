"""M15 tools: class (b) at chart stage 11 (s-gauge chart, sfix layout of swarm/M2/m2lib.py).

Formulation used for the search: unknown y = full stage-11 jet (levels <= 11).  Constraint c(y) = identity-free
stage-10 equations (levels <= 10; they do not involve level-11 unknowns).  Objective f(y) = level-11 equations
(R1, R2' at degree 10, R3 at degree 9, closure-redundant rows dropped).  f is affine in the level-11 unknowns z with
the top block T11 (depends on the 1-jet only), so min_z |f| = |Q^T f(y10, 0)| with Q = coker T11 (45-dim): the
stage-11 conditions on Z_10.  Coordinates rescaled by rho (coefficients of (xi/rho)^m), as in swarm/M9/branch_rho.py.
"""
import sys, os, time
import numpy as np
import jax
import jax.numpy as jnp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M2'))
sys.path.insert(0, os.path.join(HERE, '..', 'L5'))
from m2lib import sfix_chart, closure_drop, eq_levels, transfer  # noqa: E402

jax.config.update("jax_enable_x64", True)


def mk(N, rho=1.0, free=False, C0=0.7, Xe0=1.0, es=1.0):
    """s-gauge sfix chart; fixed slice C0, |u0| = Xe0, e_s(0) = es (free: C0, |u0| unknown)."""
    S = sfix_chart(N, rho=rho, fix_Xe=None if free else rho * Xe0, fix_C=None if free else C0, fix_es=es)
    S.free = free
    return S


def load_vec(f):
    z = np.load(f, allow_pickle=True)
    if z.dtype.kind in 'USO':
        z = np.array([float(v) for v in z])
    return np.asarray(z, dtype=float)


def rescale(Sa, ya, Sb):
    """Copy jet ya of chart Sa into the layout of Sb (other N, rho, fixed/free); coefficient of (xi/rho)^m scales
    by (rho_b/rho_a)^|m|; missing coefficients -> 0; fixed values of Sa become unknowns of Sb if free."""
    Xa, ba, Ca, Da = Sa.unpack(jnp.asarray(ya))
    r = Sb.A.rho / Sa.A.rho
    y = np.zeros(Sb.ny)
    o = Sb.off

    def put(ser, free):
        out = np.zeros(len(free))
        for j, i in enumerate(free):
            m = tuple(Sb.A.monos[i])
            k = Sa.A.index.get(m)
            out[j] = float(ser[k]) * r ** sum(m) if k is not None else 0.0
        return out
    for k in range(3):
        y[o[k]:o[k + 1]] = put(Xa[k], Sb.xfree[k])
    y[o[3]:o[4]] = put(ba, Sb.bfree)
    y[o[4]:o[5]] = put(Ca, Sb.cfree)
    y[o[5]:o[6]] = put(Da, Sb.pfree)
    return y


class Stage:
    """Identity-free stage-N system with row levels and column levels."""

    def __init__(self, S):
        self.S = S
        lv = eq_levels(S)
        keep = np.ones(len(lv), bool)
        keep[closure_drop(S)] = False
        self.keep = keep
        self.lv = lv[keep]
        self.N = S.N

    def F(self, y):
        return np.asarray(self.S.F(jnp.asarray(y)))[self.keep]

    def J(self, y):
        return np.asarray(self.S.Jf(jnp.asarray(y)))[self.keep]


def top_split(St, y):
    """At a stage-N jet y: rows of level N (objective) and below (constraint), columns of level N (z) and below."""
    S = St.S
    rN = St.lv == S.N
    cN = S.degy == S.N
    return rN, cN


def coker_top(St, J, y=None, tol=1e-9):
    """Q = orthonormal basis of the left null space of the top block (level-N rows x level-N columns)."""
    rN, cN = top_split(St, y)
    T = J[np.ix_(rN, cN)]
    U, sv, Vt = np.linalg.svd(T, full_matrices=True)
    r = int(np.sum(sv > tol * sv[0]))
    return U[:, r:], r, sv


def stage_res(St, y):
    """(|c|, |Q^T f|, dim Q): stage-(N-1) residual and the level-N conditions after optimal level-N unknowns."""
    rN, cN = top_split(St, y)
    F = St.F(y)
    J = St.J(y)
    Q, r, sv = coker_top(St, J)
    return np.linalg.norm(F[~rN]), np.linalg.norm(Q.T @ F[rN]), Q.shape[1], J, F


def coef_by_deg(S, y):
    return [float(np.max(np.abs(y[S.degy == k]))) if np.any(S.degy == k) else 0.0 for k in range(1, S.N + 1)]


# ---------------------------------------------------------------------------------------------------------------
# Structured constrained Gauss-Newton on Z_10 (stage 10 exact) for the level-11 equations.
# Columns: L (level <= 6), H (7..10), Z (11).  Rows: low (level <= 6, involve L only), hi (7..10: affine in H with
# matrix M10(L)), new (11: affine in H and Z, T11 = d new / dZ depends on the 1-jet only).  At fixed L the fiber
# (H in y_H + null M10, Z free) enters c and f affinely, so it is optimised exactly; only the base beta (T pi_6(Z_10),
# 6-dim fixed slice, 8 free) is damped.  Rank decisions: largest log-gap of the singular values within a window
# around the expected rank (printed).


def gap_rank(sv, lo, hi):
    """Rank = position of the largest log-gap among sv[lo-1..hi] (1-based ranks lo..hi)."""
    sv = np.asarray(sv)
    if len(sv) == 0:
        return 0, np.inf
    lg = np.log10(np.maximum(sv / sv[0], 1e-300))
    best, kb = -1.0, lo
    for k in range(max(lo, 1), min(hi, len(sv)) + 1):
        g = lg[k - 1] - (lg[k] if k < len(sv) else -17.0)
        if g > best:
            best, kb = g, k
    return kb, best


class Blocks:
    def __init__(self, St, K0=6):
        S = St.S
        self.St, self.S = St, S
        self.cL = np.where(S.degy <= K0)[0]
        self.cH = np.where((S.degy > K0) & (S.degy < S.N))[0]
        self.cZ = np.where(S.degy == S.N)[0]
        lv = St.lv
        self.rlo = np.where(lv <= K0)[0]
        self.rhi = np.where((lv > K0) & (lv < S.N))[0]
        self.rnew = np.where(lv == S.N)[0]


RANKS = dict(lo=198, m10=572, f=233)


def gap_at(sv, k):
    sv = np.asarray(sv)
    nxt = sv[k] if k < len(sv) else 1e-17 * sv[0]
    return np.log10(sv[k - 1] / max(nxt, 1e-300))


def structure(Bk, y, base_dim=None, verbose=False, ranks=RANKS):
    St = Bk.St
    F = St.F(y); J = St.J(y)
    cL, cH, cZ, rlo, rhi, rnew = Bk.cL, Bk.cH, Bk.cZ, Bk.rlo, Bk.rhi, Bk.rnew
    Jlo = J[np.ix_(rlo, cL)]
    u, s, vt = np.linalg.svd(Jlo, full_matrices=True)
    klo = ranks['lo']; glo = gap_at(s, klo)
    T6 = vt[klo:].T                                   # T Z_6 (in L coordinates)
    plo = (vt[:klo].T, u[:, :klo], s[:klo])           # pseudo-inverse pieces of Jlo
    M10 = J[np.ix_(rhi, cH)]
    u1, s1, v1t = np.linalg.svd(M10, full_matrices=True)
    k10 = ranks['m10']; g10 = gap_at(s1, k10)
    U10, S10v, V10 = u1[:, :k10], s1[:k10], v1t[:k10].T
    U10p, N10 = u1[:, k10:], v1t[k10:].T
    JhL = J[np.ix_(rhi, cL)]
    Bc = U10p.T @ JhL @ T6                            # stage-10 conditions on T Z_6
    u2, s2, v2t = np.linalg.svd(Bc, full_matrices=True)
    nb_exp = base_dim if base_dim is not None else None
    if nb_exp is None:
        k2, g2 = gap_rank(s2, max(1, len(s2) - 12), len(s2))
    else:
        k2, g2 = T6.shape[1] - nb_exp, gap_rank(s2, T6.shape[1] - nb_exp, T6.shape[1] - nb_exp)[1]
    B6 = T6 @ v2t[k2:].T                               # base directions (L coordinates)
    pc = (T6 @ v2t[:k2].T, u2[:, :k2], s2[:k2])        # pseudo-inverse of the conditions on T Z_6
    # lift base directions to H
    lift = lambda dL: -V10 @ ((U10.T @ (JhL @ dL)) / S10v)
    dH6 = np.stack([lift(B6[:, i]) for i in range(B6.shape[1])], axis=1) if B6.shape[1] else np.zeros((len(cH), 0))
    JnL, JnH, T11 = J[np.ix_(rnew, cL)], J[np.ix_(rnew, cH)], J[np.ix_(rnew, cZ)]
    Af = np.concatenate([JnH @ N10, T11], axis=1)
    uf, sf, vft = np.linalg.svd(Af, full_matrices=False)
    kf = ranks['f']; gf = gap_at(sf, kf)
    Uf = uf[:, :kf]
    Pp = lambda x: x - Uf @ (Uf.T @ x)
    f = F[rnew]
    Ab = JnL @ B6 + JnH @ dH6
    D = dict(F=F, J=J, f=f, c_lo=F[rlo], c_hi=F[rhi], T6=T6, plo=plo, k10=k10, U10=U10, S10v=S10v, V10=V10, U10p=U10p,
             N10=N10, B6=B6, pc=pc, dH6=dH6, Uf=Uf, sf=sf[:kf], vf=vft[:kf], Af=Af, Ab=Ab, bt=Pp(f), Abt=Pp(Ab),
             obj=np.linalg.norm(Pp(f)), JhL=JhL, gaps=dict(lo=(klo, glo), m10=(k10, g10, s1[k10 - 1] / s1[0]),
             cond=(k2, g2, s2[k2 - 1] if k2 >= 1 else 0, s2[k2] if k2 < len(s2) else 0), f=(kf, gf)),
             base_sv=s2[k2:] if k2 < len(s2) else np.zeros(0), cond_sv=s2)
    return D


def correct_c(Bk, y, D, its=8, tol=1e-12):
    """Chord Newton back to Z_10: low rows by min-norm in L, stage-10 conditions within T Z_6, H by M10^+."""
    St = Bk.St
    cL, cH = Bk.cL, Bk.cH
    VL, UL, SL = D['plo']
    Pc, Uc, Sc = D['pc']
    y = y.copy()
    for _ in range(its):
        F = St.F(y)
        clo, chi = F[Bk.rlo], F[Bk.rhi]
        nc = np.hypot(np.linalg.norm(clo), np.linalg.norm(chi))
        if nc < tol:
            break
        dL = -VL @ ((UL.T @ clo) / SL)
        r = chi + D['JhL'] @ dL
        dL = dL - Pc @ ((Uc.T @ (D['U10p'].T @ r)) / Sc)
        r = chi + D['JhL'] @ dL
        dH = -D['V10'] @ ((D['U10'].T @ r) / D['S10v'])
        y[cL] += dL
        y[cH] += dH
    F = St.F(y)
    return y, np.hypot(np.linalg.norm(F[Bk.rlo]), np.linalg.norm(F[Bk.rhi]))


def base_step(Bk, y, D, beta):
    """Point for base coordinates beta (linear model): L + B6 beta, H + dH6 beta + N10 a, Z + dZ (a, dZ optimal)."""
    rhs = D['f'] + D['Ab'] @ beta
    x = -D['vf'].T @ ((D['Uf'].T @ rhs) / D['sf'])
    n10 = D['N10'].shape[1]
    yn = y.copy()
    yn[Bk.cL] += D['B6'] @ beta
    yn[Bk.cH] += D['dH6'] @ beta + D['N10'] @ x[:n10]
    yn[Bk.cZ] += x[n10:]
    return yn


def fiber_opt(Bk, y, D):
    """Exact optimisation of the fiber at fixed L (beta = 0)."""
    return base_step(Bk, y, D, np.zeros(D['B6'].shape[1]))


def correct_fresh(Bk, y, base_dim, its=4, tol=1e-11, verbose=False):
    """Newton back to Z_10 with a fresh structure (Jacobian) at every iterate; returns y, |c|, D at the end."""
    D = None
    for k in range(its):
        D = structure(Bk, y, base_dim=base_dim)
        nc = np.hypot(np.linalg.norm(D['c_lo']), np.linalg.norm(D['c_hi']))
        if verbose:
            print(f"      correct {k}: |c|={nc:.2e}", flush=True)
        if nc < tol:
            return y, nc, D
        y, _ = correct_c(Bk, y, D, its=1, tol=tol)
    D = structure(Bk, y, base_dim=base_dim)
    return y, np.hypot(np.linalg.norm(D['c_lo']), np.linalg.norm(D['c_hi'])), D


def tr_beta(Abt, bt, B6, tr):
    """Levenberg-Marquardt step in the base with |B6 beta| <= tr (bisection on the damping)."""
    ua, sa, vat = np.linalg.svd(Abt, full_matrices=False)
    g = ua.T @ bt
    beta = lambda lam: -vat.T @ ((sa / (sa ** 2 + lam)) * g)
    b0 = beta(0.0)
    if np.linalg.norm(B6 @ b0) <= tr:
        return b0, 0.0
    lo, hi = -40.0, np.log10(sa[0] ** 2) + 12
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if np.linalg.norm(B6 @ beta(10 ** mid)) > tr:
            lo = mid
        else:
            hi = mid
    return beta(10 ** hi), 10 ** hi
