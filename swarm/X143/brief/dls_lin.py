"""First test for lane X143 (brief writer): the de Lacy-Sato (dLS, arXiv:2611.16688) recursion, Definition 2.2,
in "sector" form, and its linearisation at the axisymmetric member (all harmonic data zero) in one toroidal sector.

Representation. y = labels, z = y1 + i y2, zeta = z e^{2 i theta} = a1 + i a2.  A scalar is a sum of terms
    c * e^{i kappa theta} * zeta^j * zetabar^k,      degree d = j + k,
stored as {(tag, kappa, d): complex array a[j], j = 0..d}.  kappa is the physical toroidal mode number (dLS eq.
(epsilon-zero-equivariance)); on the label circle |y| = r0 the term is r0^d e^{i n alpha} e^{i (kappa + 2 n) t} with
n = j - k (the poloidal / label frequency).  Vectors are frame components (e1, e_theta, e2).

tag: 'eps' mode: tag = order in epsilon (dLS example, g = cos 3t + sin 5t), products truncated at order E.
     'lin' mode: tag 0 = reference (epsilon = 0), tag c >= 1 = one linear input; products of two inputs dropped.

Commands:
  check   D           dLS example with epsilon kept to order 2: verifies the reduced equations J = 1, F_i = d_i p
                      through degree D-1, prints p2, p3 (paper: p2 = -2|y|^2, p3 = 7/6 eps^2 y2 |y|^2), and the
                      degree-2, epsilon-linear part of F = |B|^2 against S5's formula -eps g Re(zeta^2).
  lin  kappa D r0 [r0 ...]   linear response in sector kappa (odd kappa only: there the QS condition on the torus
                      |y| = r0 is delta F^(kappa) = 0 identically).  Two input sets:
                        restricted: dLS harmonic data only (potentials e^{i kappa t} zeta^{N+1}, zetabar^{N+1}, N>=2)
                        full: in addition the degree-0/1 data (axis X0 and X1 perturbed), subject to the degree-0
                              equations [J]_0, [F_a1]_0, [F_a2]_0, [W]_0 (4 complex conditions on 9 unknowns).
                      Prints singular values of the row-scaled response matrices and, for the full set, the kernel.
"""
import sys
import numpy as np

# ---------------------------------------------------------------- scalar series

class Ctx:
    def __init__(self, mode, E=1):
        self.mode, self.E = mode, E

    def comb(self, t1, t2):
        if self.mode == 'eps':
            t = t1 + t2
            return t if t <= self.E else None
        if t1 and t2:
            return None
        return t1 + t2


def add(*fs):
    out = {}
    for f in fs:
        for key, a in f.items():
            if key in out:
                out[key] = out[key] + a
            else:
                out[key] = a.copy()
    return out


def scal(c, f):
    return {key: c * a for key, a in f.items()}


def neg(f):
    return scal(-1.0, f)


def mul(ctx, f, g, maxdeg):
    out = {}
    for (t1, k1, d1), a in f.items():
        for (t2, k2, d2), b in g.items():
            d = d1 + d2
            if d > maxdeg:
                continue
            t = ctx.comb(t1, t2)
            if t is None:
                continue
            key = (t, k1 + k2, d)
            c = np.convolve(a, b)
            if key in out:
                out[key] = out[key] + c
            else:
                out[key] = c
    return out


def freq(kappa, d):
    j = np.arange(d + 1)
    return kappa + 2 * (2 * j - d)          # theta-frequency of e^{i kappa th} zeta^j zetabar^(d-j)


def dth(f):
    return {key: 1j * freq(key[1], key[2]) * a for key, a in f.items()}


def idth(f):
    out = {}
    for key, a in f.items():
        m = freq(key[1], key[2])
        b = np.zeros_like(a)
        nz = m != 0
        b[nz] = a[nz] / (1j * m[nz])
        out[key] = b
    return out


def mean(f):
    out = {}
    for key, a in f.items():
        m = freq(key[1], key[2])
        b = np.where(m == 0, a, 0)
        if np.any(b != 0):
            out[key] = b
    return out


def dz(f):
    out = {}
    for (t, k, d), a in f.items():
        if d == 0:
            continue
        out[(t, k, d - 1)] = a[1:] * np.arange(1, d + 1)
    return out


def dzb(f):
    out = {}
    for (t, k, d), a in f.items():
        if d == 0:
            continue
        out[(t, k, d - 1)] = a[:-1] * (d - np.arange(d))
    return out


def da1(f):
    return add(dz(f), dzb(f))


def da2(f):
    return scal(1j, add(dz(f), neg(dzb(f))))


def lapinv(f):
    out = {}
    for (t, k, d), a in f.items():
        j = np.arange(d + 1)
        b = np.zeros(d + 3, dtype=complex)
        b[1:d + 2] = a / (4.0 * (j + 1) * (d - j + 1))
        out[(t, k, d + 2)] = b
    return out


def deg(f, d):
    return {key: a for key, a in f.items() if key[2] == d}


def upto(f, d):
    return {key: a for key, a in f.items() if key[2] <= d}


def maxabs(f):
    return max([float(np.max(np.abs(a))) for a in f.values()] + [0.0])


# vectors: tuples (w1, wth, w2) in the rotating frame (e1, e_theta, e2), e1 x e_theta = e2

def vadd(*vs):
    return tuple(add(*[v[i] for v in vs]) for i in range(3))


def vdth(v):
    w1, wt, w2 = v
    return (add(dth(w1), neg(wt)), add(dth(wt), w1), dth(w2))


def vmap(fn, v):
    return tuple(fn(x) for x in v)


def dot(ctx, u, v, md):
    return add(*[mul(ctx, u[i], v[i], md) for i in range(3)])


def cross(ctx, u, v, md):
    return (add(mul(ctx, u[1], v[2], md), neg(mul(ctx, u[2], v[1], md))),
            add(mul(ctx, u[2], v[0], md), neg(mul(ctx, u[0], v[2], md))),
            add(mul(ctx, u[0], v[1], md), neg(mul(ctx, u[1], v[0], md))))


def C(x):
    return np.array(x, dtype=complex)


def functionals(ctx, X, md):
    """J, F_a1, F_a2, W of the truncated series X (a vector), up to degree md."""
    Xt = vdth(X)
    Xtt = vdth(Xt)
    A1, A2 = vmap(da1, X), vmap(da2, X)
    A1t, A2t = vmap(da1, Xt), vmap(da2, Xt)
    J = dot(ctx, A1, cross(ctx, Xt, A2, md), md)
    F1 = add(dot(ctx, Xtt, A1, md), neg(dot(ctx, Xt, A1t, md)))
    F2 = add(dot(ctx, Xtt, A2, md), neg(dot(ctx, Xt, A2t, md)))
    W = add(dot(ctx, A1, A2t, md), neg(dot(ctx, A2, A1t, md)))
    return J, F1, F2, W


def a1a2():
    a1 = {(0, 0, 1): C([0.5, 0.5])}               # (zeta + zetabar)/2 ; array index j = power of zeta
    a2 = {(0, 0, 1): C([0.5j, -0.5j])}            # (zeta - zetabar)/(2i)
    return a1, a2


def step(ctx, X, N, h):
    """One step of dLS Definition 2.2 from the degree N-1 sources of the vector X; h = harmonic datum or None."""
    a1, a2 = a1a2()
    J, F1, F2, W = functionals(ctx, X, N - 1)
    return step_from(ctx, deg(J, N - 1), deg(F1, N - 1), deg(F2, N - 1), deg(W, N - 1), N, h)


def step_from(ctx, Jh, F1h, F2h, Wh, N, h):
    a1, a2 = a1a2()
    calF = scal(1.0 / N, add(mul(ctx, a1, F1h, N), mul(ctx, a2, F2h, N)))
    # check F_hat_i = d_ai calF (paper, proof of Prop. 3.1)
    chk = max(maxabs(add(F1h, neg(da1(calF)))), maxabs(add(F2h, neg(da2(calF)))))
    Chat = idth(add(Wh, scal(4.0, Jh), da1(calF)))
    LJ, LC = lapinv(Jh), lapinv(Chat)
    w1h = add(neg(da1(LJ)), neg(da2(LC)))             # -grad_a LJ + perp_a LC,  perp = (-d_a2, d_a1)
    w2h = add(neg(da2(LJ)), da1(LC))
    if h is not None:
        w1h, w2h = add(w1h, h[0]), add(w2h, h[1])
    pN = scal(2.0 / 3.0, mean(add(calF, scal(-2.0, w1h))))
    Lp = lapinv(pN)
    q = da2(Lp)
    w1 = add(w1h, scal(-0.5, neg(da2(q))))               # - 1/2 perp_a d_a2 Lp
    w2 = add(w2h, scal(-0.5, da1(q)))
    arg = add(calF, neg(pN), scal(-2.0, w1))
    mres = maxabs(mean(arg))
    wt = idth(arg)
    return (w1, wt, w2), pN, chk, mres


def tagpart(f, ref):
    return {k: a for k, a in f.items() if (k[0] == 0) == ref}


def recursion(ctx, X0, X1, H, D, verbose=False):
    """dLS Definition 2.2.  X0, X1: vectors (may carry tags); H(N) -> planar harmonic datum (h1, h2) or None.
    In 'lin' mode the step is done twice: first for the reference (tag 0), then for the linear inputs with the
    sources of X_{<N} + X_N^ref (the perturbed degree-0/1 data multiply the reference X_N at degree N-1)."""
    Xs = [X0, X1]
    p = {}
    checks = []
    for N in range(2, D + 1):
        h = H(N) if H else None
        X = vadd(*Xs)
        if ctx.mode == 'eps':
            XN, pN, chk, mres = step(ctx, X, N, h)
        else:
            href = None if h is None else tuple(tagpart(c, True) for c in h)
            hpert = None if h is None else tuple(tagpart(c, False) for c in h)
            J, F1, F2, W = functionals(ctx, X, N - 1)
            XNr, pNr, chk0, m0 = step_from(ctx, *[tagpart(deg(f, N - 1), True) for f in (J, F1, F2, W)], N, href)
            J, F1, F2, W = functionals(ctx, vadd(X, XNr), N - 1)
            XNp, pNp, chk1, m1 = step_from(ctx, *[tagpart(deg(f, N - 1), False) for f in (J, F1, F2, W)], N, hpert)
            XN, pN, chk, mres = vadd(XNr, XNp), add(pNr, pNp), max(chk0, chk1), max(m0, m1)
        Xs.append(XN)
        p = add(p, pN)
        checks.append((N, chk, mres))
        if verbose:
            print(f"  degree {N}: max|F_hat - d calF| = {chk:.2e}, max|mean of w_theta source| = {mres:.2e}",
                  flush=True)
    return Xs, p, checks


def verify(ctx, Xs, p, D):
    """Residuals of J = 1, F_ai = d_ai p, theta-independence of W, through degree D-1."""
    X = vadd(*Xs)
    J, F1, F2, W = functionals(ctx, X, D - 1)
    one = {(0, 0, 0): C([1.0])}
    rJ = maxabs(add(J, neg(one)))
    rF = max(maxabs(add(F1, neg(da1(p)))), maxabs(add(F2, neg(da2(p)))))
    rW = maxabs(add(W, neg(mean(W))))
    return rJ, rF, rW


def zero():
    return {}


def ref_X01():
    a1, a2 = a1a2()
    X0 = ({(0, 0, 0): C([1.0])}, zero(), zero())
    X1 = (a1, neg(a2), a2)
    return X0, X1


# ---------------------------------------------------------------- command: check (dLS example)

def cmd_check(D):
    ctx = Ctx('eps', E=2)
    X0, X1 = ref_X01()
    # g = cos 3t + sin 5t ;  H_2 = eps grad_a [ g/6 Re zeta^3 ]  ->  (eps g/2) (Re zeta^2, -Im zeta^2)
    gterms = {3: 0.5, -3: 0.5, 5: -0.5j, -5: 0.5j}

    def H(N):
        if N != 2:
            return None
        h1, h2 = {}, {}
        for kap, c in gterms.items():
            # Re zeta^2 = (zeta^2 + zetabar^2)/2 ; -Im zeta^2 = -(zeta^2 - zetabar^2)/(2i)
            h1[(1, kap, 2)] = 0.5 * c * C([0.5, 0, 0.5])
            h2[(1, kap, 2)] = 0.5 * c * C([-0.5j, 0, 0.5j])
        return (h1, h2)

    Xs, p, checks = recursion(ctx, X0, X1, H, D, verbose=True)
    rJ, rF, rW = verify(ctx, Xs, p, D)
    print(f"reduced equations through degree {D-1} (eps to order 2): |J-1| {rJ:.2e}, |F-grad p| {rF:.2e}, "
          f"|W - <W>| {rW:.2e}")
    for key in sorted(p):
        if key[2] <= 3:
            print("  p term", key, np.round(p[key], 12))
    print("  paper: p2 = -2 zeta zetabar -> array [0,-2,0] at (0,0,2); p3 = 7/6 eps^2 y2 |y|^2,"
          " y2 |y|^2 = (z - zb)/(2i) z zb -> in zeta form coefficient -7/12 i at e^{-2it} zeta^2 zetabar,"
          " +7/12 i at e^{2it} zeta zetabar^2")
    Xt = vdth(vadd(*Xs))
    F = dot(ctx, Xt, Xt, 2)
    print("F = |B|^2 through degree 2:")
    for key in sorted(F):
        if np.max(np.abs(F[key])) > 1e-14:
            print("  ", key, np.round(F[key], 12))
    print("  S5: F = 1 - 2 a1 + O(r^2); eps-linear degree-2 part = -eps g Re(zeta^2):"
          " sector 3 -> -0.25*[1,0,1], sector -3 -> same, sector 5 -> +0.25i*[1,0,1], sector -5 -> -0.25i*[1,0,1]")


# ---------------------------------------------------------------- command: lin (linear response, odd kappa)

def harmonic_input(kap, N, sign):
    """potential phi = e^{i kap t} zeta^{N+1}/(N+1) (sign +) or zetabar^{N+1}/(N+1) (sign -); H = grad_a phi."""
    a = np.zeros(N + 2, dtype=complex)
    if sign > 0:
        a[N + 1] = 1.0 / (N + 1)
    else:
        a[0] = 1.0 / (N + 1)
    phi = {(0, kap, N + 1): a}
    return da1(phi), da2(phi)


def response(kap, D, inputs01, harm):
    """Linear responses.  inputs01: list of (dX0, dX1) perturbation vectors (each a vector of {(kap,d):array} dicts
    without tag); harm: list of (N, sign).  Returns dict tag -> F perturbation (dict keyed (kap, d) -> array) and the
    reference F (tag 0), and the recursion checks."""
    ctx = Ctx('lin')
    X0, X1 = ref_X01()
    tag = 0
    for (dX0, dX1) in inputs01:
        tag += 1
        X0 = vadd(X0, tuple({(tag,) + k: a for k, a in comp.items()} for comp in dX0))
        X1 = vadd(X1, tuple({(tag,) + k: a for k, a in comp.items()} for comp in dX1))
    htag = {}
    for (N, s) in harm:
        tag += 1
        htag.setdefault(N, []).append((tag, s))

    def H(N):
        if N not in htag:
            return None
        h1, h2 = {}, {}
        for (t, s) in htag[N]:
            g1, g2 = harmonic_input(kap, N, s)
            h1 = add(h1, {(t,) + k[1:]: a for k, a in g1.items()})
            h2 = add(h2, {(t,) + k[1:]: a for k, a in g2.items()})
        return (h1, h2)

    Xs, p, checks = recursion(ctx, X0, X1, H, D)
    res = verify(ctx, Xs, p, D)
    Xt = vdth(vadd(*Xs))
    F = dot(ctx, Xt, Xt, D)
    return F, p, Xs, checks, res, tag


def matrix(F, kap, ntags, D, r0):
    """rows n = -D..D (label frequency on |y| = r0), columns tags 1..ntags; entry = sum_d r0^d coeff."""
    M = np.zeros((2 * D + 1, ntags), dtype=complex)
    for (t, k, d), a in F.items():
        if t == 0 or k != kap:
            continue
        for j in range(d + 1):
            n = 2 * j - d
            M[n + D, t - 1] += a[j] * r0 ** d
    return M


def degree0_constraints(kap):
    """9 unit perturbations: dX0 = e^{i kap t} e_s (s = 1, th, 2); dX1 = e^{i kap t} zeta e_s, zetabar e_s.
    Returns the 4 x 9 matrix of ([J]_0, [F_a1]_0, [F_a2]_0, [W]_0) sector-kap coefficients."""
    units = []
    for s in range(3):
        v = [dict(), dict(), dict()]
        v[s] = {(kap, 0): C([1.0])}
        units.append((tuple(v), (dict(), dict(), dict())))
    for s in range(3):
        for which in (1, 0):            # zeta (array index 1) and zetabar (index 0)
            v = [dict(), dict(), dict()]
            a = np.zeros(2, dtype=complex)
            a[which] = 1.0
            v[s] = {(kap, 1): a}
            units.append(((dict(), dict(), dict()), tuple(v)))
    ctx = Ctx('lin')
    X0, X1 = ref_X01()
    for t, (dX0, dX1) in enumerate(units, start=1):
        X0 = vadd(X0, tuple({(t,) + k: a for k, a in comp.items()} for comp in dX0))
        X1 = vadd(X1, tuple({(t,) + k: a for k, a in comp.items()} for comp in dX1))
    J, F1, F2, W = functionals(ctx, vadd(X0, X1), 0)
    A = np.zeros((4, 9), dtype=complex)
    for row, f in enumerate((J, F1, F2, W)):
        for (t, k, d), a in f.items():
            if t >= 1 and d == 0:
                A[row, t - 1] += a[0]
    return A, units


def combine_units(units, vec):
    dX0 = [dict(), dict(), dict()]
    dX1 = [dict(), dict(), dict()]
    for c, (u0, u1) in zip(vec, units):
        if abs(c) < 1e-15:
            continue
        for s in range(3):
            dX0[s] = add(dX0[s], scal(c, u0[s]))
            dX1[s] = add(dX1[s], scal(c, u1[s]))
    return tuple(dX0), tuple(dX1)


def scaled_sv(M, D, r0, cols_deg):
    """Row n scaled by r0^-|n|, column with leading degree N scaled by r0^N (so the leading block is O(1))."""
    rs = np.array([r0 ** (-abs(n)) for n in range(-D, D + 1)])
    cs = np.array([r0 ** dg for dg in cols_deg])
    S = (M * rs[:, None]) * cs[None, :]
    return S, np.linalg.svd(S, compute_uv=False)


def cmd_lin(kap, D, r0s):
    print(f"sector kappa = {kap}, truncation degree D = {D}")
    A, units = degree0_constraints(kap)
    sv = np.linalg.svd(A, compute_uv=False)
    print("degree-0 constraint matrix (4 x 9): singular values", np.round(sv, 6))
    _, _, Vh = np.linalg.svd(A)
    rank = int(np.sum(sv > 1e-10))
    null = Vh[rank:].conj()               # rows span the null space
    print(f"  rank {rank}, free degree-0/1 directions: {null.shape[0]}")
    inputs01 = [combine_units(units, v) for v in null]
    harm = [(N, s) for N in range(2, D + 1) for s in (+1, -1)]
    F, p, Xs, checks, res, ntag = response(kap, D, inputs01, harm)
    print(f"  recursion checks: max|F_hat - d calF| {max(c[1] for c in checks):.2e}, "
          f"max mean residual {max(c[2] for c in checks):.2e}; reduced equations |J-1| {res[0]:.2e}, "
          f"|F-grad p| {res[1]:.2e}, |W-<W>| {res[2]:.2e}")
    # reference: p radial?  F0 on the circle
    nonrad = max([float(np.max(np.abs(np.where(freq(k[1], k[2]) != 0, a, 0)))) for k, a in p.items()
                  if k[0] == 0] + [0.0])
    print(f"  reference pressure: max coefficient off the radial terms {nonrad:.1e}; p terms (tag 0):",
          {k[2]: np.round(a, 6).tolist() for k, a in sorted(p.items()) if k[0] == 0 and k[2] <= 6})
    # first appearance of each column in the low rows -1, 0, 1 (exact degrees)
    n01 = len(inputs01)
    print("  lowest degree at which each harmonic column (N, sign) reaches rows n = -1, 0, 1 (|coeff| > 1e-12):")
    for c, (N, s) in enumerate(harm, start=n01 + 1):
        first = {}
        for (t, k, d), a in F.items():
            if t != c or k != kap:
                continue
            for j in range(d + 1):
                n = 2 * j - d
                if n in (-1, 0, 1) and abs(a[j]) > 1e-12:
                    first[n] = min(first.get(n, 99), d)
        if N <= 6:
            print(f"    N={N} sign={s:+d}: {dict(sorted(first.items()))}")
    harmcols = list(range(n01, n01 + len(harm)))
    for r0 in r0s:
        M = matrix(F, kap, ntag, D, r0)
        # unknowns: degree-0/1 directions x (natural), harmonic data d_N = c_N r0^N (leading trace amplitude)
        cs = np.array([1.0] * n01 + [r0 ** (-N) for (N, s) in harm])
        S = M * cs[None, :]
        rows = np.arange(-D, D + 1)
        sq, low = np.abs(rows) >= 2, np.abs(rows) <= 1
        # square block: rows |n| >= 2 against harmonic columns (ordered N=2+,2-,3+,...); restricted system
        Ssq = S[np.ix_(sq, harmcols)]
        Sr = S[:, harmcols]
        svr = np.linalg.svd(Sr, compute_uv=False)
        svq = np.linalg.svd(Ssq, compute_uv=False)
        print(f"  r0 = {r0}:")
        print(f"    restricted (harmonic data only, {Sr.shape[0]} x {Sr.shape[1]}): singular values min {svr[-1]:.4f},"
              f" max {svr[0]:.4f}; square block |n|>=2: min {svq[-1]:.4f}, max {svq[0]:.4f}")
        # full: eliminate harmonic data through the square block, then the low rows give B_eff (3 x n01)
        S01sq = S[np.ix_(sq, list(range(n01)))]
        G = -np.linalg.solve(Ssq, S01sq)                  # d = G x
        Beff = S[np.ix_(low, list(range(n01)))] + S[np.ix_(low, harmcols)] @ G
        svb = np.linalg.svd(Beff, compute_uv=False)
        _, _, vh = np.linalg.svd(Beff)
        K = vh[np.sum(svb > 1e-10 * svb[0]):].conj()
        print(f"    full: B_eff (rows -1,0,1 after eliminating the harmonic data) singular values "
              f"{np.array2string(svb, precision=4)}; kernel dimension {K.shape[0]}")
        for kv in K:
            d = G @ kv
            mags = {}
            for (N, s), val in zip(harm, d):
                mags[N] = max(mags.get(N, 0.0), abs(val))
            print(f"      kernel vector (|x| = 1): max|d_N| (= |c_N| r0^N), N=2..{D}: "
                  + " ".join(f"{mags[N]:.2e}" for N in range(2, D + 1)))
            print(f"        |c_N| = |d_N| r0^-N: " + " ".join(f"{mags[N]*r0**(-N):.2e}" for N in range(2, D + 1)))
            resid = np.linalg.norm(S @ np.concatenate([kv, d]))
            print(f"        residual of all {S.shape[0]} rows: {resid:.2e}; first entries x = "
                  + " ".join(f"{abs(v):.3f}" for v in kv))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'check':
        cmd_check(int(sys.argv[2]))
    elif cmd == 'lin':
        cmd_lin(int(sys.argv[2]), int(sys.argv[3]), [float(x) for x in sys.argv[4:]])
    else:
        print(__doc__)
        sys.exit(2)
