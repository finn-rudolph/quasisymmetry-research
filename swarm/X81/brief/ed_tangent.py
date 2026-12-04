"""X81 brief, first test: the exceptional-direction-field (ED) system in the angular sector lambda = 0,
linearized at X20's hyperboloidal pressure exception.

Meridional strain system for v = e^{lambda phi}(a e_R + b e_phi + c e_z) and direction (s_z, 1, -s_R) of
B = (I/R)(s_z e_R + e_phi - s_R e_z), s = int dpsi/I the normalized flux:
  S_RR = a_R, S_pp = (lam b + a)/R, S_zz = c_z, S_Rp = ((lam a - b)/R + b_R)/2,
  S_Rz = (a_z + c_R)/2, S_pz = (b_z + lam c/R)/2,
  E_R = S_RR s_z + S_Rp - S_Rz s_R, E_p = S_Rp s_z + S_pp - S_pz s_R, E_z = S_Rz s_z + S_pz - S_zz s_R,
  div = a_R + (lam b + a)/R + c_z.
Normalized GS: s_RR - s_R/R + s_zz + U(s)(1 + |grad s|^2) + R^2 V(s) = 0.

Seed (X20, pressure_exception.md): t = sqrt(4z^2 - 2R^2), s = t/2, U = 0, V(s) = 3/(4 s^3), mode
v0 = R e_R + R q e_phi - 2z e_z, q_R = -4z/(Rt), q_z = 4/t, lambda = 0. Centre (R, z) = (2, -3/2), t = 1.

Unknowns of the linearized ED system: sigma (variation of s), (alpha, beta, gamma) (variation of the mode),
mu_m, nu_m (Taylor coefficients of the variations of U, V in s - s0), lam1 (variation of lambda).
Equations through degree D = K - 1. Reported: P(k0, K) = dim of the image of the solution space in the
low jets (sigma deg <= k0+1, mode deg <= k0, profiles m <= k0-1, lam1).
Mode 'strain': only (alpha, beta, gamma) at fixed s (the lambda-sector solution space of V(B)).
"""
import sys, json, argparse
import numpy as np
from math import comb
from flint import nmod_mat
from ser2 import S2


def rank(M, p):
    if M.shape[0] == 0 or M.shape[1] == 0:
        return 0
    return nmod_mat(M.tolist(), p).rank()


def background(S, which):
    p = S.p
    inv2 = pow(2, -1, p)
    x, y = S.mono(1, 0), S.mono(0, 1)
    if which == 'hyperboloid':
        R0, z0 = 2, (-3 * inv2) % p
        R = S.add(S.const(R0), x); z = S.add(S.const(z0), y)
        T2 = S.add(S.const(1), S.scal(-8, x), S.scal(-12, y), S.scal(-2, S.mono(2, 0)), S.scal(4, S.mono(0, 2)))
        t = S.sqrt1(T2); it = S.inv(t)
        s0 = S.scal(inv2, t)
        Rinv = S.inv(R)
        sR, sz = S.dx(s0), S.dy(s0)
        lowd = S.deg < S.N
        assert ((sR - S.scal(-1, S.mul(R, it))) % p)[lowd].sum() == 0
        assert ((sz - S.scal(2, S.mul(z, it))) % p)[lowd].sum() == 0
        qR = S.scal(-4, S.mul(S.mul(z, Rinv), it)); qz = S.scal(4, it)
        q = S.integrate_grad(qR, qz)
        v0 = (R, S.mul(R, q), S.scal(-2, z))
        it2 = S.mul(it, it); it3 = S.mul(it2, it); it4 = S.mul(it2, it2)
        U0 = S.zero(); U0p = S.zero()
        V0 = S.scal(6, it3)                 # V(s0) = 3/(4 s0^3) = 6/t^3
        V0p = S.scal(-36, it4)              # V'(s0) = -9/(4 s0^4) = -36/t^4
        ds = S.add(s0, S.const(-inv2))      # s0 - s0(centre)
        return dict(R=R, Rinv=Rinv, s0=s0, sR=sR, sz=sz, v0=v0, U0=U0, U0p=U0p, V0=V0, V0p=V0p, ds=ds, lam0=0)
    if which == 'solovev':
        # psi = A(R^2 - R0^2)^2 + C R^2 z^2, I = 1, at a generic off-axis point; regular (X79)
        A, C, Rax = 1, 3, 1
        Rc, zc = 3 * inv2 % p, pow(3, -1, p)
        R = S.add(S.const(Rc), x); z = S.add(S.const(zc), y)
        R2 = S.mul(R, R)
        u = S.add(R2, S.const(-Rax * Rax))
        psi = S.add(S.scal(A, S.mul(u, u)), S.scal(C, S.mul(R2, S.mul(z, z))))
        Rinv = S.inv(R)
        return dict(R=R, Rinv=Rinv, s0=psi, sR=S.dx(psi), sz=S.dy(psi), v0=None, lam0=0)
    if which.startswith('sphere'):
        # X19's axisymmetric vacuum exception chi = C(phi + k arsinh(z/R)): s = -k sqrt(R^2 + z^2), U = V = 0.
        # which = 'sphere:<k^2 numerator>/<k^2 denominator>'; the mode is taken from the strain kernel.
        num, den = map(int, which.split(':')[1].split('/'))
        k2 = num * pow(den, -1, p) % p
        k = next(r for r in range(p) if r * r % p == k2)
        R0, z0 = 3, 4
        R = S.add(S.const(R0), x); z = S.add(S.const(z0), y)
        r2 = S.add(S.mul(R, R), S.mul(z, z))
        rho = S.scal(5, S.sqrt1(S.scal(pow(25, -1, p), r2)))
        s0 = S.scal(-k, rho)
        Rinv = S.inv(R)
        Z = S.zero()
        return dict(R=R, Rinv=Rinv, s0=s0, sR=S.dx(s0), sz=S.dy(s0), v0='kernel', U0=Z, U0p=Z, V0=Z, V0p=Z,
                    ds=S.add(s0, S.const(5 * k)), lam0=0)
    raise ValueError(which)


def mode_from_kernel(S, bg, K, Kbig):
    """a non-Killing element of the lambda = 0 sector of V(B) as series of degree <= K (from the order-Kbig kernel)"""
    p = S.p
    M, kinds = build(S, bg, Kbig, 'strain')
    X, nul = nmod_mat(M.tolist(), p).nullspace()
    X = np.array([[int(X[i, j]) for j in range(nul)] for i in range(X.nrows())], dtype=np.int64)
    nc = comb(Kbig + 2, 2)
    mons = [(i, d - i) for d in range(Kbig + 1) for i in range(d, -1, -1)]
    lowidx = [c * nc + m for c in range(3) for m in range(len(mons)) if sum(mons[m]) <= 2]
    def killing_low():
        rows_ = []
        for kill in ((S.zero(), bg['R'], S.zero()), (S.zero(), S.zero(), S.const(1))):
            v = np.zeros(3 * nc, dtype=np.int64)
            for c in range(3):
                for m, (i, j) in enumerate(mons):
                    v[c * nc + m] = kill[c][i, j]
            rows_.append(v[lowidx])
        return rows_
    base = killing_low()
    r0 = rank(np.array(base), p)
    for j in range(nul):
        col = X[:, j] % p
        if rank(np.array(base + [col[lowidx]]), p) > r0:
            comps = []
            for c in range(3):
                ser = S.zero()
                for m, (i, jj) in enumerate(mons):
                    if i + jj <= K:
                        ser[i, jj] = col[c * nc + m]
                comps.append(ser)
            return tuple(comps)
    raise RuntimeError('no non-Killing kernel vector')


def rows(S, a, b, c, sR, sz, one, lam, Rinv, with_div=True):
    """the four meridional equations; a, b, c are monomials or series (put first in products)"""
    h = pow(2, -1, S.p)
    aR, az, bR, bz, cR, cz = S.dx(a), S.dy(a), S.dx(b), S.dy(b), S.dx(c), S.dy(c)
    lb_a = S.add(S.scal(lam, b), a)
    S_RR = aR
    S_pp = S.mul(lb_a, Rinv)
    S_zz = cz
    S_Rp = S.scal(h, S.add(S.mul(S.add(S.scal(lam, a), S.scal(-1, b)), Rinv), bR))
    S_Rz = S.scal(h, S.add(az, cR))
    S_pz = S.scal(h, S.add(bz, S.mul(S.scal(lam, c), Rinv)))
    E_R = S.add(S.mul(S_RR, sz), S.scal(one, S_Rp), S.scal(-1, S.mul(S_Rz, sR)))
    E_p = S.add(S.mul(S_Rp, sz), S.scal(one, S_pp), S.scal(-1, S.mul(S_pz, sR)))
    E_z = S.add(S.mul(S_Rz, sz), S.scal(one, S_pz), S.scal(-1, S.mul(S_zz, sR)))
    div = S.add(aR, S_pp, cz) if with_div else S.zero()
    return [E_R, E_p, E_z, div]


def build(S, bg, K, mode):
    p = S.p
    D = K - 1
    nco = comb(D + 2, 2)
    Rinv, sR, sz, lam0 = bg['Rinv'], bg['sR'], bg['sz'], bg['lam0']
    cols, kinds = [], []          # kinds: (name, degree)

    def add_col(eqs, name, deg):
        cols.append(np.concatenate([S.coeffs(e, D) for e in eqs]))
        kinds.append((name, deg))

    Z = S.zero()
    for comp in range(3):
        for d in range(K + 1):
            for i in range(d, -1, -1):
                m = S.mono(i, d - i)
                abc = [Z, Z, Z]; abc[comp] = m
                eq = rows(S, *abc, sR, sz, 1, lam0, Rinv)
                add_col(eq + [Z], 'abc'[comp], d)
    if mode == 'ed':
        a0, b0, c0 = bg['v0']
        R = bg['R']; R2 = S.mul(R, R)
        grad2 = S.add(S.const(1), S.mul(sR, sR), S.mul(sz, sz))
        dpow = S.compose_powers(bg['ds'], D)
        for d in range(K + 2):
            for i in range(d, -1, -1):
                m = S.mono(i, d - i)
                mR, mz = S.dx(m), S.dy(m)
                # strain: v0 with direction variation (sigma_z, 0, -sigma_R)
                eq = rows(S, a0, b0, c0, mR, mz, 0, lam0, Rinv, with_div=False)
                # GS: Delta_* sigma + U'(s0) sigma (1+|grad s0|^2) + 2 U0 grad s0.grad sigma + R^2 V'(s0) sigma
                gs = S.add(S.dx(mR), S.scal(-1, S.mul(mR, Rinv)), S.dy(mz),
                           S.mul(m, S.mul(bg['U0p'], grad2)),
                           S.scal(2, S.mul(S.add(S.mul(mR, sR), S.mul(mz, sz)), bg['U0'])),
                           S.mul(m, S.mul(R2, bg['V0p'])))
                add_col(eq + [gs], 'sigma', d)
        for mm in range(D + 1):
            add_col([Z, Z, Z, Z, S.mul(dpow[mm], grad2)], 'mu', mm)
            add_col([Z, Z, Z, Z, S.mul(dpow[mm], R2)], 'nu', mm)
        e1 = rows(S, a0, b0, c0, sR, sz, 1, 1, Rinv)
        e0 = rows(S, a0, b0, c0, sR, sz, 1, 0, Rinv)
        add_col([S.add(u, S.scal(-1, w)) for u, w in zip(e1, e0)] + [Z], 'lam1', 0)
    M = np.array(cols, dtype=np.int64).T % p
    return M, kinds


def low(kind, k0):
    name, d = kind
    if name in 'abc':
        return d <= k0
    if name == 'sigma':
        return d <= k0 + 1
    if name in ('mu', 'nu'):
        return d <= k0 - 1
    return True


def projections(M, kinds, p, k0s):
    n = M.shape[1]
    r = rank(M, p)
    out = {}
    for k0 in k0s:
        hi = [j for j, kd in enumerate(kinds) if not low(kd, k0)]
        rh = rank(M[:, hi], p)
        out[k0] = (n - r) - (len(hi) - rh)
    return n - r, out


def check_seed(S, bg, D):
    a0, b0, c0 = bg['v0']
    eq = rows(S, a0, b0, c0, bg['sR'], bg['sz'], 1, 0, bg['Rinv'])
    gs = S.add(S.dx(bg['sR']), S.scal(-1, S.mul(bg['sR'], bg['Rinv'])), S.dy(bg['sz']),
               S.mul(S.mul(bg['R'], bg['R']), bg['V0']))
    res = [int(np.count_nonzero(S.coeffs(e, D - 1))) for e in eq + [gs]]
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--seed', default='hyperboloid')
    ap.add_argument('--mode', default='ed', choices=['ed', 'strain'])
    ap.add_argument('--K', type=int, nargs='+', default=[8, 10, 12])
    ap.add_argument('--p', type=int, default=40009)
    ap.add_argument('--lam', default=None, help="angular exponent for mode strain: an integer, or 'i'")
    ap.add_argument('--exclude', nargs='*', default=[], help='unknown kinds fixed to zero (mu, nu, lam1)')
    a = ap.parse_args()
    for K in a.K:
        S = S2(K + 8 if a.seed.startswith("sphere") else K + 3, a.p)
        bg = background(S, a.seed)
        if a.lam is not None:
            bg['lam0'] = next(r for r in range(a.p) if r * r % a.p == a.p - 1) if a.lam == 'i' else int(a.lam) % a.p
        if isinstance(bg.get('v0'), str):
            bg['v0'] = mode_from_kernel(S, bg, K + 1, K + 6)
        if bg.get('v0') is not None:
            chk = check_seed(S, bg, K)
        else:
            chk = None
        M, kinds = build(S, bg, K, a.mode)
        keep = [j for j, kd in enumerate(kinds) if kd[0] not in a.exclude]
        M = M[:, keep]; kinds = [kinds[j] for j in keep]
        k0s = list(range(1, K - 1))
        tot, pr = projections(M, kinds, a.p, k0s)
        print(json.dumps(dict(seed=a.seed, mode=a.mode, exclude=a.exclude, p=a.p, K=K, shape=list(M.shape), seed_residual_nonzeros=chk,
                              sol_dim=tot, image_dim_by_k0=pr)), flush=True)


if __name__ == '__main__':
    main()
