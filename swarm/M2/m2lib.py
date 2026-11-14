"""M2 tools: exact elimination of the high levels of the chart jet system (swarm/L5/chart_system.md).

Level of an unknown = X-degree (beta, C, D: degree + 1) = Chart.degy.  Level of an equation: R1, R2 at degree d
-> d + 1; R3 (and rho) at degree d -> d + 2 (so stage N = all equations of level <= N).
Fact used (checked by check_affine below): for N <= 2*K0 the stage-N equations are AFFINE in the unknowns of
level > K0 (a product of two of them lands at level >= 2*K0 + 1).  Hence, for a fixed low jet yL (level <= K0):
    F_low(yL) = 0            (equations of level <= K0, independent of the high unknowns w)
    M(yL) w + h(yL) = 0      (equations of level > K0)
and yL extends to a stage-N solution iff F_low(yL) = 0 and h(yL) is in range M(yL).
"""
import sys, os
import numpy as np
import jax
import jax.numpy as jnp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "L5"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from chart_jets import Chart, lm  # noqa: E402,F401

jax.config.update("jax_enable_x64", True)


def eq_levels(S):
    """Level of every residual component of Chart S (order as in S.residual)."""
    A, N = S.A, S.N
    d1, d2 = A.deg[:S.n1], A.deg[:S.n2]
    lv = [d1 + 1] + ([d1 + 1] if S.use_R2 else []) + [d2 + 2] * 3
    if 'ray' in S.extra:
        lv.append(d2 + 2)
    if S.fix_es is not None:
        lv.append(np.array([1]))
    if 'com' in S.extra:
        lv.append(d2 + 2)
    return np.concatenate(lv)


def closure_drop(S):
    """Indices (in S.residual order) of the R3pb coefficients at monomials with third exponent >= 1: by the closure
    identity d_3 R3pb - d_b R3p3 + d_p R3b3 = (multiples of R3b3 and derivatives of R1) they follow from the other
    equations, degree by degree.  Dropping them removes all closure syzygies."""
    nb = 2 if S.use_R2 else 1
    m = S.A.monos[:S.n2]
    return nb * S.n1 + np.where(m[:, 2] >= 1)[0]


class Elim:
    """Split of the stage-N chart system at level K0 (low: <= K0, high: > K0).  noid=True drops the equations that
    the closure identity makes redundant (closure_drop), so that the left kernel of M holds only genuine conditions."""

    def __init__(self, S, K0, noid=False):
        self.S, self.K0 = S, K0
        self.lv = eq_levels(S)
        keep = np.ones(len(self.lv), bool)
        if noid:
            keep[closure_drop(S)] = False
        self.iL = np.where(S.degy <= K0)[0]
        self.iH = np.where(S.degy > K0)[0]
        self.eL = np.where((self.lv <= K0) & keep)[0]
        self.eH = np.where((self.lv > K0) & keep)[0]
        self.nL, self.nH = len(self.iL), len(self.iH)
        ny = S.ny
        iL, iH = jnp.asarray(self.iL), jnp.asarray(self.iH)

        def embed(yL, w):
            return jnp.zeros(ny, dtype=yL.dtype).at[iL].set(yL).at[iH].set(w)
        self.embed = embed
        eL, eH = jnp.asarray(self.eL), jnp.asarray(self.eH)
        self.FL = jax.jit(lambda yL: S.residual(embed(yL, jnp.zeros(len(self.iH))))[eL])
        self.FH = jax.jit(lambda yL, w: S.residual(embed(yL, w))[eH])
        self._jvpw = jax.jit(lambda yL, W: jax.vmap(lambda v: jax.jvp(lambda w: self.FH(yL, w),
                                                                         (jnp.zeros(len(self.iH)),), (v,))[1])(W))
        self._jvpL = jax.jit(lambda yL, w, V: jax.vmap(lambda v: jax.jvp(
            lambda z: S.residual(embed(z, w)), (yL,), (v,))[1])(V))
        self.chunk = 64

    def split(self, y):
        y = np.asarray(y)
        return y[self.iL], y[self.iH]

    def Mh(self, yL):
        """M = dF_H/dw (constant in w when N <= 2 K0), h = F_H(yL, 0)."""
        yL = jnp.asarray(yL)
        cols = []
        for s0 in range(0, self.nH, self.chunk):
            k = min(self.chunk, self.nH - s0)
            V = np.zeros((self.chunk, self.nH)); V[np.arange(k), s0 + np.arange(k)] = 1.0
            cols.append(np.asarray(self._jvpw(yL, jnp.asarray(V)))[:k])
        M = np.concatenate(cols, axis=0).T
        h = np.asarray(self.FH(yL, jnp.zeros(self.nH)))
        return M, h

    def JL(self, yL, w):
        """d(full residual)/d yL at (yL, w), all equations (rows in S.residual order)."""
        yL, w = jnp.asarray(yL), jnp.asarray(w)
        cols = []
        for s0 in range(0, self.nL, self.chunk):
            k = min(self.chunk, self.nL - s0)
            V = np.zeros((self.chunk, self.nL)); V[np.arange(k), s0 + np.arange(k)] = 1.0
            cols.append(np.asarray(self._jvpL(yL, w, jnp.asarray(V)))[:k])
        return np.concatenate(cols, axis=0).T

    def check_affine(self, yL, rng, scale=0.3):
        """max |F_H(yL, w1 + w2) - F_H(yL, w1) - F_H(yL, w2) + F_H(yL, 0)| (zero iff affine in w)."""
        w1, w2 = rng.normal(size=self.nH) * scale, rng.normal(size=self.nH) * scale
        f = lambda w: np.asarray(self.FH(jnp.asarray(yL), jnp.asarray(w)))
        return np.max(np.abs(f(w1 + w2) - f(w1) - f(w2) + f(np.zeros(self.nH))))


def coker_split(M, h, rtol=1e-10):
    """SVD of M; returns rank r, singular values, the projection of h on the left null space, and w*."""
    U, sv, Vt = np.linalg.svd(M, full_matrices=True)
    r = int(np.sum(sv > rtol * sv[0]))
    c = U[:, r:].T @ h
    w = -Vt[:r].T @ ((U[:, :r].T @ h) / sv[:r])
    return r, sv, c, w, U


# ---------------------------------------------------------------------------------------------------------------
# s-gauge: the third coordinate s (u = d_s) is fixed only up to s -> s + g(p, b).  Gauge fixing: X_z(p, b, 0) = 0
# (X_s(0) || z), i.e. drop the z-coefficients of all monomials p^i b^j s^0 of degree >= 1.

def sfix_chart(N, **kw):
    """Chart in the s-gauge with the residual gauge s -> s + g(p, b) fixed by X_z(p, b, 0) = 0."""
    S = Chart(N, gauge='s', **kw)
    m = S.A.monos
    S.xfree[2] = np.array([i for i in S.xfree[2] if m[i, 2] >= 1])
    sizes = [len(fr) for fr in S.xfree] + [len(S.bfree), len(S.cfree), len(S.pfree)]
    S.off = np.concatenate([[0], np.cumsum(sizes)])
    S.ny = int(S.off[-1])
    S.degy = np.concatenate([m[fr].sum(axis=1) for fr in S.xfree] +
                            [m[S.bfree].sum(axis=1) + 1, m[S.cfree].sum(axis=1) + 1, m[S.pfree].sum(axis=1) + 1])
    S.sfixed = True
    return S


def compose_s(A, X, g):
    """X(p, b, s + g(p, b)) for a series X and an s-independent series g with g(0) = 0 (PAlg A)."""
    out = jnp.array(X)
    term = jnp.array(X)
    gk = A.const(1.0)
    fact = 1.0
    for k in range(1, A.N + 1):
        term = A.d(term, 2)
        gk = A.mul(gk, g)
        fact *= k
        out = out + A.mul(term, gk) / fact
    return out


def s_gauge_fix(S0, y0, S1):
    """Transform a solution y0 of the s-gauge Chart S0 (any residual gauge) into the gauge-fixed layout S1
    (sfix_chart, same N): find g(p, b) with X_z(p, b, g(p, b)) = 0, then X' = X(p, b, s + g)."""
    A = S0.A
    X, beta, C, D = S0.unpack(jnp.asarray(y0))
    snull = jnp.asarray((A.monos[:, 2] == 0).astype(float))
    g = A.const(0.0)
    for _ in range(int(np.ceil(np.log2(A.N + 1))) + 3):
        Xz = compose_s(A, X[2], g) * snull
        Xzs = compose_s(A, A.d(X[2], 2), g) * snull
        g = g - A.mul(Xz, A.inv(Xzs))
        g = g * snull
    Xn = [compose_s(A, X[k], g) for k in range(3)]
    y1 = np.zeros(S1.ny)
    o = S1.off
    for k in range(3):
        y1[o[k]:o[k + 1]] = np.asarray(Xn[k])[S1.xfree[k]]
    y1[o[3]:o[4]] = np.asarray(beta)[S1.bfree]
    y1[o[4]:o[5]] = np.asarray(C)[S1.cfree]
    y1[o[5]:o[6]] = np.asarray(D)[S1.pfree]
    resid_z = float(jnp.max(jnp.abs(Xn[2] * snull)))
    return y1, resid_z


def make_chart(N, gauge='e', free=False, sfix=False, C0=0.7, Xe0=1.0, es=None, extra=()):
    kw = dict(fix_Xe=None if free else Xe0, fix_C=None if free else C0, fix_es=es, extra=extra)
    if gauge == 's' and sfix:
        return sfix_chart(N, **kw)
    return Chart(N, gauge=gauge, **kw)


def transfer(So, z, S):
    """Copy the coefficients of a solution z of chart So into the layout of chart S (pad with zeros or truncate);
    works across N and across fixed/free/sfix layouts (missing coefficients -> 0, fixed values -> unknown)."""
    Xo, bo, Co, Do = So.unpack(jnp.asarray(z))
    y = np.zeros(S.ny)
    o = S.off
    def put(ser, free):
        out = np.zeros(len(free))
        for j, i in enumerate(free):
            k = So.A.index.get(tuple(S.A.monos[i]))
            out[j] = float(ser[k]) if k is not None else 0.0
        return out
    for k in range(3):
        y[o[k]:o[k + 1]] = put(Xo[k], S.xfree[k])
    y[o[3]:o[4]] = put(bo, S.bfree)
    y[o[4]:o[5]] = put(Co, S.cfree)
    y[o[5]:o[6]] = put(Do, S.pfree)
    return y


def stage_conditions(S, y, K0, tol_rank=1e-10, noid=False):
    """Conditions of stage S.N on the K0-jet of y: counts, residual, Jacobian rank on T Z_K0."""
    E = Elim(S, K0, noid=noid)
    yL, _ = E.split(y)
    M, h = E.Mh(yL)
    U, sv, Vt = np.linalg.svd(M, full_matrices=False)
    r = int(np.sum(sv > tol_rank * sv[0]))
    w = -Vt[:r].T @ ((U[:, :r].T @ h) / sv[:r])
    rH = M @ w + h
    J = E.JL(yL, w)
    JLo, JH = J[E.eL], J[E.eH]
    Ur = U[:, :r]
    Jr = JH - Ur @ (Ur.T @ JH)
    u2, s2, v2 = np.linalg.svd(JLo)
    rl = int(np.sum(s2 > 1e-10 * s2[0]))
    T = v2[rl:].T
    s3 = np.linalg.svd(Jr @ T, compute_uv=False) if T.shape[1] else np.zeros(0)
    nid = 0 if noid else sum(int(np.sum(S.A.deg == k)) for k in range(max(K0 - 2, 0), S.N - 2))
    return dict(rankM=r, eqH=M.shape[0], nid=nid, genuine=M.shape[0] - r - nid, dimT=T.shape[1], rH=np.linalg.norm(rH),
                svJ=s3, svM=sv, r=r, FL=np.linalg.norm(np.asarray(E.FL(jnp.asarray(yL)))), E=E, w=w, T=T, Jr=Jr)


def vp_eval(E, yL, rank=None):
    """VarPro pieces at yL: residual [F_L; r_H], Kaufman Jacobian rows, rank of M, w*."""
    FL = np.asarray(E.FL(jnp.asarray(yL)))
    M, h = E.Mh(yL)
    U, sv, Vt = np.linalg.svd(M, full_matrices=False)
    r = rank if rank is not None else int(np.sum(sv > 1e-10 * sv[0]))
    w = -Vt[:r].T @ ((U[:, :r].T @ h) / sv[:r])
    rH = M @ w + h
    J = E.JL(yL, w)
    JLo, JH = J[E.eL], J[E.eH]
    Ur = U[:, :r]
    Jr = JH - Ur @ (Ur.T @ JH)
    return FL, rH, JLo, Jr, w, r, sv


def tsvd_newton(E, yL, ngen, its=30, rank=None, verbose=True, tag='', maxstep=None, tol=1e-13):
    """Projected Gauss-Newton on [F_L; r_H] with the step restricted to rank(J_LL) + ngen singular directions
    (ngen = number of genuine conditions; avoids the spurious O(|r_H|) directions of the Kaufman Jacobian)."""
    yL = np.array(yL)
    hist = []
    for it in range(its):
        FL, rH, JLo, Jr, w, r, sv = vp_eval(E, yL, rank)
        if rank is None:
            rank = r
        res = np.concatenate([FL, rH])
        nr = np.linalg.norm(res)
        hist.append(nr)
        u2, s2, v2 = np.linalg.svd(JLo, full_matrices=False)
        rl = int(np.sum(s2 > 1e-10 * s2[0]))
        # step 1: restore the low equations (min-norm), step 2: genuine conditions on the tangent space
        d1 = -v2[:rl].T @ ((u2[:, :rl].T @ FL) / s2[:rl])
        u3, s3, v3 = np.linalg.svd(JLo, full_matrices=True)
        T = v3[rl:].T
        B = Jr @ T
        ub, sb, vb = np.linalg.svd(B, full_matrices=False)
        k = min(ngen, len(sb))
        d2 = -T @ (vb[:k].T @ ((ub[:, :k].T @ (rH + Jr @ d1)) / sb[:k]))
        step = d1 + d2
        if maxstep is not None and np.linalg.norm(step) > maxstep:
            step *= maxstep / np.linalg.norm(step)
        if verbose:
            print(f"[{tag}] it {it}: |F_L|={np.linalg.norm(FL):.2e} |r_H|={np.linalg.norm(rH):.2e} rankM={r} svM[r-1]={sv[r-1]:.1e} "
                  f"sv_gen[k-1]={sb[k-1]:.1e} next={sb[k] if k < len(sb) else 0:.1e} |step|={np.linalg.norm(step):.2e} |yL|={np.linalg.norm(yL):.2e}",
                  flush=True)
        if nr < tol:
            break
        # backtracking on the residual norm
        lam = 1.0
        while lam > 1e-4:
            yn = yL + lam * step
            FLn = np.asarray(E.FL(jnp.asarray(yn)))
            Mn, hn = E.Mh(yn)
            Un, svn, Vtn = np.linalg.svd(Mn, full_matrices=False)
            wn = -Vtn[:rank].T @ ((Un[:, :rank].T @ hn) / svn[:rank])
            nn = np.linalg.norm(np.concatenate([FLn, Mn @ wn + hn]))
            if nn < nr:
                break
            lam /= 2
        yL = yL + lam * step
    FL, rH, JLo, Jr, w, r, sv = vp_eval(E, yL, rank)
    return yL, w, np.linalg.norm(np.concatenate([FL, rH])), hist


def retract(E, yL, its=10, tol=1e-13):
    """Gauss-Newton (min-norm) onto Z_K0 = {F_L = 0}."""
    yL = np.array(yL)
    for _ in range(its):
        FL = np.asarray(E.FL(jnp.asarray(yL)))
        if np.linalg.norm(FL) < tol:
            break
        J = E.JL(yL, np.zeros(E.nH))[E.eL]
        yL = yL - np.linalg.lstsq(J, FL, rcond=1e-12)[0]
    return yL


def proj_res(E, yL, rank, hoff=None):
    M, h = E.Mh(yL)
    if hoff is not None:
        h = h - hoff
    U, sv, Vt = np.linalg.svd(M, full_matrices=False)
    w = -Vt[:rank].T @ ((U[:, :rank].T @ h) / sv[:rank])
    return M @ w + h, w, U[:, :rank], sv


def manifold_newton(E, yL, ngen, rank, hoff=None, its=20, tol=1e-12, tag='', verbose=True):
    """Newton for the genuine conditions on Z_K0 (retraction after every step, truncated SVD with ngen directions,
    backtracking on |r_H|).  hoff: homotopy offset subtracted from h."""
    yL = retract(E, yL)
    rH, w, Ur, sv = proj_res(E, yL, rank, hoff)
    nr = np.linalg.norm(rH)
    for it in range(its):
        if nr < tol:
            break
        J = E.JL(yL, w)
        JLo, JH = J[E.eL], J[E.eH]
        Jr = JH - Ur @ (Ur.T @ JH)
        u3, s3, v3 = np.linalg.svd(JLo, full_matrices=True)
        rl = int(np.sum(s3 > 1e-10 * s3[0]))
        T = v3[rl:].T
        ub, sb, vb = np.linalg.svd(Jr @ T, full_matrices=False)
        k = min(ngen, len(sb))
        d = -T @ (vb[:k].T @ ((ub[:, :k].T @ rH) / sb[:k]))
        lam, ok = 1.0, False
        while lam > 1e-3:
            yt = retract(E, yL + lam * d)
            rt, wt, Urt, svt = proj_res(E, yt, rank, hoff)
            if np.linalg.norm(rt) < nr:
                ok = True
                break
            lam /= 2
        if verbose:
            print(f"[{tag}]   it {it}: |r_H| {nr:.2e} -> {np.linalg.norm(rt):.2e} lam={lam:.3f} |d|={np.linalg.norm(d):.2e} "
                  f"sv_gen[k-1]={sb[k-1]:.1e} next={sb[k] if k < len(sb) else 0:.1e} svM[r-1]={svt[rank-1]:.1e}", flush=True)
        if not ok:
            break
        yL, rH, w, Ur, nr = yt, rt, wt, Urt, np.linalg.norm(rt)
    return yL, w, nr
