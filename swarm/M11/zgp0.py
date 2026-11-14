"""Per-curve limit images at a grad P = 0 jet, in M8's Cartesian form (M11).  Exact mod p.
J_c: axisymmetric GS equilibrium (L3's gs_phi, M6's random parameters), grad P = 0 at x0 imposed by (f_2, g_1) (L3's
'crit' solve); B = Btil = grad Psi x xi + F xi (M8's axi), F(Psi) fixed along the curves.
A = A_8(B) (zeta <= 8, equations <= 7; = P1's M_6 plus frozen zeta_8). Top block Q: columns of zeta-degree >= 6, rows
of degree >= 5; it sees only the 2-jet of B (checked). K0 = ker Q(B_c); im O = top-row part of A(B_c) x over x with
the rows of degree <= 4 vanishing, modulo im Q_c.  Curves: GS parameters pi_c + eps pi_1 (+ eps^2 pi_2), only
(f_k, g_k, p_k) varied, so the 2-jet of B is a polynomial in eps (interpolated, degree checked).  Schur complement G(eps)
over F_p[eps]/(eps^K); defect filtration D^(m) (approximate kernel vectors of order m); Im_inf = sum_m D^(m).
Lemma LR (theorem.md Sec. 5): Im_inf cap im O = 0 for every curve => J_c locally regular.
usage: zgp0.py seed ncurves [K]
"""
import sys
sys.path.insert(0, 'swarm/M8'); sys.path.insert(0, 'swarm/L3'); sys.path.insert(0, 'swarm/P1')
import numpy as np
from gs_seed import gs_seed, gs_phi, q as q3
from serp import Ser, P as P1P
from zj import build, Layout, rank, kernel, rref, P, inv_mod
from seeds import axi
assert P == P1P

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 21
ncur = int(sys.argv[2]) if len(sys.argv) > 2 else 3
KO = int(sys.argv[3]) if len(sys.argv) > 3 else 5
rng = np.random.default_rng(seed)
r = lambda: int(rng.integers(1, P))
par = [r(), r(), [r() for _ in range(8)], [r() for _ in range(8)], [r() for _ in range(6)], [r() for _ in range(6)], r()]
L, n = 8, 10


def vals(a, c):
    pp = [list(x) if isinstance(x, list) else x for x in par]
    pp[2][1] = a
    pp[3][1] = c
    bg = gs_seed(4, *pp)
    return np.array([(2 * int(bg['P'].a[0, 0]) + int(bg['b_p'].a[0, 0])) % P, int(bg['b'].a[0, 1]) % P]), pp


v0, _ = vals(0, 0); v1, _ = vals(1, 0); v2, _ = vals(0, 1)
Am = np.array([(v1 - v0) % P, (v2 - v0) % P]).T
di = inv_mod(int((Am[0, 0] * Am[1, 1] - Am[0, 1] * Am[1, 0]) % P))
rhs = (-v0) % P
aa = int((Am[1, 1] * rhs[0] - Am[0, 1] * rhs[1]) % P * di % P)
cc = int((-Am[1, 0] * rhs[0] + Am[0, 0] * rhs[1]) % P * di % P)
vv, par = vals(aa, cc)
assert not vv.any()
import os
MODE = os.environ.get('MODE', 'crit')
if MODE == 'sigma':
    # instead of grad P = 0: transverse shear sigma = 0 at x0 (affine in (f_2, g_1)), from the random parameters
    sys.path.insert(0, 'swarm/M11')
    from theta import jets_from_arrays, shear, theta as theta_
    par = [r(), r(), [r() for _ in range(8)], [r() for _ in range(8)], [r() for _ in range(6)], [r() for _ in range(6)], r()]

    def svals(a, c):
        pp = [list(x) if isinstance(x, list) else x for x in par]
        pp[2][1] = a
        pp[3][1] = c
        R0_, Z0_, fc_, gc_, pc_, qc_, f0_ = pp
        Phi = gs_phi(6, R0_, fc_, gc_, pc_, qc_)
        I_ = Ser.const(0, 6)
        for k in reversed(range(len(qc_))):
            I_ = I_ * Phi + Ser.const(q3(qc_[k]) * inv_mod(k + 1) % P, 6)
        I_ = I_ * Phi
        F_ = (Ser.const(q3(f0_) * q3(f0_) % P, 6) + I_ * 2).sqrt(q3(f0_))
        B_ = axi(4, R0_, Z0_, Phi.a % P, F_.a % P)
        B0_, D1_, D2_ = jets_from_arrays([b.a for b in B_], P)
        sg = shear(B0_, D1_, P, inv_mod)
        return np.array([int(sg[0, 0]) % P, int(sg[0, 1]) % P]), pp, theta_(B0_, D1_, D2_, P)
    w0, _, _ = svals(0, 0); w1, _, _ = svals(1, 0); w2_, _, _ = svals(0, 1); w3, _, _ = svals(1, 1)
    assert not np.any((w3 - w1 - w2_ + w0) % P), 'shear not affine in (f_2, g_1)'
    Am = np.array([(w1 - w0) % P, (w2_ - w0) % P]).T
    di = inv_mod(int((Am[0, 0] * Am[1, 1] - Am[0, 1] * Am[1, 0]) % P))
    rhs = (-w0) % P
    aa = int((Am[1, 1] * rhs[0] - Am[0, 1] * rhs[1]) % P * di % P)
    cc = int((-Am[1, 0] * rhs[0] + Am[0, 0] * rhs[1]) % P * di % P)
    ww, par, thv = svals(aa, cc)
    assert not ww.any()
    print(f'MODE sigma: shear = 0 at x0, Theta~ = {thv} (non-zero: not an accident)', flush=True)
R0, Z0, fco, gco, pco, qco, f0 = par
# F(Psi) fixed: coefficients of F as a series in Psi (from F^2 = f0^2 + 2 int FF')
nF = n
psi1 = Ser.var(0, nF)
I = Ser.const(0, nF)
for k in reversed(range(len(qco))):
    I = I * psi1 + Ser.const(q3(qco[k]) * inv_mod(k + 1) % P, nF)
I = I * psi1
f0q = q3(f0)
Fpsi = (Ser.const(f0q * f0q % P, nF) + I * 2).sqrt(f0q)          # series in psi (first variable)
Fco = [int(Fpsi.a[k, 0]) % P for k in range(nF + 1)]


def field(fc, gc, pc):
    Phi = gs_phi(n, R0, fc, gc, pc, qco)
    F = Ser.const(0, n)
    for k in reversed(range(len(Fco))):
        F = F * Phi + Ser.const(Fco[k], n)
    return axi(L - 1, R0, Z0, Phi.a % P, F.a % P)


lay = Layout(L)
Bc = field(fco, gco, pco)
Afull, _ = build([b.a for b in Bc], L, lay)
cdeg = lay.coldeg
rdeg = np.array([sum(m) for m in lay.rm] * 4)
topc = np.nonzero(cdeg >= 6)[0]
topr = np.nonzero(rdeg >= 5)[0]
lowr = np.nonzero(rdeg <= 4)[0]
assert not np.any(Afull[np.ix_(lowr, topc)] % P)


def two_jet(B):
    out = []
    for b in B:
        a = (b.a if hasattr(b, 'a') else b).copy()
        i = np.arange(a.shape[0])
        dg = i[:, None, None] + i[None, :, None] + i[None, None, :]
        a[dg > 2] = 0
        out.append(a)
    return out


def Qof(B2j):
    A, _ = build(B2j, L, lay)
    return A[np.ix_(topr, topc)] % P


Qc = Qof(two_jet(Bc))
assert np.array_equal(Qc, Afull[np.ix_(topr, topc)] % P), 'top block sees more than the 2-jet'
print(f'seed {seed}: rank A_8 {rank(Afull)}, top block {Qc.shape}, rank Q_c {rank(Qc)}', flush=True)
K0 = kernel(Qc)                 # columns
rQ = rank(Qc)
print(f'dim K0 = {K0.shape[1]} (P1: 11 + frozen zeta_8: 12)', flush=True)


def mm(A, B):
    return (A % P).dot(B % P) % P


def inv(Amat):
    m = Amat.shape[0]
    rk, piv, R = rref(np.hstack([Amat % P, np.eye(m, dtype=np.int64)]))
    assert rk >= m and list(piv[:m]) == list(range(m)), 'singular'
    return R[:m, m:] % P


def complete(Bcols, dim):
    cur = Bcols.copy() % P
    for e in range(dim):
        if cur.shape[1] == dim:
            break
        v = np.zeros((dim, 1), dtype=np.int64); v[e] = 1
        t = np.hstack([cur, v])
        if rank(t) > cur.shape[1]:
            cur = t
    return cur


Kc = complete(K0, len(topc))
V = np.hstack([Kc[:, K0.shape[1]:], K0]) % P
_, piv, _ = rref(Qc.copy())
U = complete(Qc[:, piv], len(topr))
Ui = inv(U)
nc = len(topc) - K0.shape[1]
assert nc == rQ
# im O
KL = kernel(Afull[lowr] % P)
Oc = mm(Ui, mm(Afull[topr], KL))[rQ:]
dO = rank(Oc)
print(f'dim C0 = {len(topr) - rQ}, dim im O = {dO}', flush=True)


def ps_mul(A, B):
    """truncated power series matrices: lists of K coefficient matrices."""
    out = []
    for k in range(KO):
        acc = np.zeros((A[0].shape[0], B[0].shape[1]), dtype=np.int64)
        for j in range(k + 1):
            acc = (acc + mm(A[j], B[k - j])) % P
        out.append(acc)
    return out


def ps_inv(A):
    A0i = inv(A[0])
    out = [A0i]
    for k in range(1, KO):
        acc = np.zeros_like(A0i)
        for j in range(1, k + 1):
            acc = (acc + mm(A[j], out[k - j])) % P
        out.append((-mm(A0i, acc)) % P)
    return out


def interp_coeffs(samples):
    """samples[t] for t = 0..d (arrays): exact polynomial coefficients (Newton divided differences mod p)."""
    d = len(samples) - 1
    dd = [s.copy() % P for s in samples]
    coef = [dd[0]]
    for k in range(1, d + 1):
        dd = [((dd[i + 1] - dd[i]) * inv_mod(k)) % P for i in range(len(dd) - 1)]
        coef.append(dd[0])
    # Newton form at nodes 0..d -> monomial coefficients
    poly = [np.zeros_like(samples[0]) for _ in range(d + 1)]
    basis = [1]                 # coefficients of prod_{i<k} (t - i)
    for k in range(d + 1):
        for j, c in enumerate(basis):
            poly[j] = (poly[j] + c * coef[k]) % P
        nb = [0] * (len(basis) + 1)
        for j, c in enumerate(basis):
            nb[j + 1] = (nb[j + 1] + c) % P
            nb[j] = (nb[j] - k * c) % P
        basis = nb
    return poly


def curve_Q(pi1, pi2, dmax=12):
    """Taylor coefficients Q_0..Q_{KO-1} of the top block along pi_c + t pi1 + t^2 pi2."""
    samp = []
    for t in range(dmax + 2):
        fc = [(fco[i] + t * pi1[0][i] + t * t * pi2[0][i]) % P for i in range(len(fco))]
        gc = [(gco[i] + t * pi1[1][i] + t * t * pi2[1][i]) % P for i in range(len(gco))]
        pc = [(pco[i] + t * pi1[2][i] + t * t * pi2[2][i]) % P for i in range(len(pco))]
        J2 = two_jet(field(fc, gc, pc))
        samp.append(np.concatenate([j.flatten() for j in J2]))
    co = interp_coeffs(samp[:-1])
    # check with the last sample
    t = dmax + 1
    val = sum(c * pow(t, k, P) for k, c in enumerate(co)) % P
    assert np.array_equal(val, samp[-1] % P), 'degree bound too small'
    deg = max(k for k, c in enumerate(co) if np.any(c))
    shape = two_jet(Bc)[0].shape
    sz = int(np.prod(shape))
    Qs = []
    for k in range(KO):
        if k < len(co):
            B2j = [co[k][i * sz:(i + 1) * sz].reshape(shape) for i in range(3)]
            Ak, _ = build(B2j, L, lay)
            Qs.append(Ak[np.ix_(topr, topc)] % P)
        else:
            Qs.append(np.zeros_like(Qc))
    return Qs, deg


def limit_image(Qs):
    Qt = [mm(mm(Ui, Qk), V) for Qk in Qs]
    Q11 = [x[:rQ, :nc] for x in Qt]; Q12 = [x[:rQ, nc:] for x in Qt]
    Q21 = [x[rQ:, :nc] for x in Qt]; Q22 = [x[rQ:, nc:] for x in Qt]
    G = [(a - b) % P for a, b in zip(Q22, ps_mul(ps_mul(Q21, ps_inv(Q11)), Q12))]
    assert not np.any(G[0])
    k0 = K0.shape[1]
    # defect filtration: unknowns c_0..c_{m-1} (each k0); conditions sum_{j=1}^{i} G_j c_{i-j} = 0, i = 1..m-1
    dims, Dsp = [], np.zeros((G[0].shape[0], 0), dtype=np.int64)
    for m in range(1, KO):
        # block matrix of conditions and of the order-m defect map
        Cond = np.zeros(((m - 1) * G[0].shape[0], m * k0), dtype=np.int64)
        for i in range(1, m):
            for j in range(1, i + 1):
                Cond[(i - 1) * G[0].shape[0]:i * G[0].shape[0], (i - j) * k0:(i - j + 1) * k0] = G[j]
        Def = np.zeros((G[0].shape[0], m * k0), dtype=np.int64)
        for j in range(1, m + 1):
            Def[:, (m - j) * k0:(m - j + 1) * k0] = G[j]
        Ns = kernel(Cond) if m > 1 else np.eye(k0, dtype=np.int64)
        Dm = mm(Def, Ns)
        Dsp = np.hstack([Dsp, Dm]) % P
        dims.append(rank(Dsp))
    return Dsp, dims


def rnd_pi(scale=True):
    return [[r() if i >= 1 else 0 for i in range(len(fco))], [r() for _ in range(len(gco))],
            [r() for _ in range(len(pco))]]


zero = [[0] * len(fco), [0] * len(gco), [0] * len(pco)]
tot = np.zeros((len(topr) - rQ, 0), dtype=np.int64)
kinds = ['line', 'line', 'quad', 'quad', 'tangent'] if len(sys.argv) < 5 else sys.argv[4].split(',')
for cu in range(ncur):
    kind = kinds[cu % len(kinds)]
    pi1 = rnd_pi()
    pi2 = rnd_pi() if kind == 'quad' else zero
    if kind == 'tangent':
        # make pi1 tangent to the critical locus: the eps-derivative of the two grad-P conditions along
        # pi_c + eps pi1 vanishes; the derivative is affine in the (f_2, g_1) components of pi1 with matrix Am
        def cond_at(pp1, t):
            fc = [(fco[i] + t * pp1[0][i]) % P for i in range(len(fco))]
            gc = [(gco[i] + t * pp1[1][i]) % P for i in range(len(gco))]
            pc = [(pco[i] + t * pp1[2][i]) % P for i in range(len(pco))]
            bg = gs_seed(4, *[R0, Z0, fc, gc, pc, qco, f0])
            return np.array([(2 * int(bg['P'].a[0, 0]) + int(bg['b_p'].a[0, 0])) % P, int(bg['b'].a[0, 1]) % P])
        def deriv(pp1, dm=10):
            co = interp_coeffs([cond_at(pp1, t) for t in range(dm + 1)])
            return co[1] % P
        pi1[0][1] = 0
        pi1[1][1] = 0
        d0 = deriv(pi1)
        sol = [int((Am[1, 1] * (-d0[0]) - Am[0, 1] * (-d0[1])) % P * di % P),
               int((-Am[1, 0] * (-d0[0]) + Am[0, 0] * (-d0[1])) % P * di % P)]
        pi1[0][1], pi1[1][1] = sol
        assert not np.any(deriv(pi1)), 'tangency failed'
        pi2 = rnd_pi()
    if kind == 'full':
        # random curve in the FULL space of 2-jets (non-symmetric directions too): Q affine in the 2-jet
        shape = two_jet(Bc)[0].shape
        i3 = np.arange(shape[0]); dg3 = i3[:, None, None] + i3[None, :, None] + i3[None, None, :]
        Qs = [Qc]
        for k in (1, 2):
            lk = [np.where(dg3 <= 2, rng.integers(0, P, size=shape), 0).astype(np.int64) for _ in range(3)]
            Qs.append(Qof(lk))
        Qs += [np.zeros_like(Qc) for _ in range(KO - 3)]
        deg = 2
    else:
        Qs, deg = curve_Q(pi1, pi2)
    Dsp, dims = limit_image(Qs)
    rD = rank(Dsp)
    inter = rD + dO - rank(np.hstack([Dsp, Oc]))
    tot = np.hstack([tot, Dsp]) % P
    print(f'curve {cu} ({kind}): 2-jet degree in eps {deg}; dims of sum_(m<=k) D^(m): {dims}; '
          f'dim(Im_inf cap im O) = {inter}; dim of the sum of all Im_inf so far = {rank(tot)}, '
          f'its intersection with im O = {rank(tot) + dO - rank(np.hstack([tot, Oc]))}', flush=True)
