"""M45: linearised one-torus system (S1) of swarm/M45/NOTES.md at an axisymmetric torus, toroidal mode k.

Unknowns on the poloidal curve Gamma (closed, parameter tau): y = (f_R, f_P, f_Z, g_R, g_P, g_Z),
f_j = v_j|Gamma, g_j = (grad psi . grad v_j)|Gamma, for v = e^{i k phi} (v_R, v_P, v_Z)(R, z) in cylindrical components.
Equations on Gamma (Y = S_v B, S_v = sym grad v):
    E1 = Y.B,  E2 = Y.K (K = R e_phi),  E3 = Y.grad psi,  E4 = div v,  E5 = G(E1),  E6 = G(E2),  G = grad psi . grad.
E1..E4 = linearised (E1)-(E4) of M28 on the torus; E5, E6 = normal derivatives of the linearised (E1), (E2).

Background: psi(R, z), B = (psi_z / R, I / R, -psi_R / R) (I constant). Solov'ev: psi = (R^2-1)^2 + c R^2 z^2.

Usage (from the repository root):
    swarm/sw run M45 swarm/M45/onetorus.py check            # symbolic and discrete self-tests
    swarm/sw run M45 swarm/M45/onetorus.py sv  <s> <k> <N> [c]   # smallest singular values, float64
"""
import sys
import functools
import numpy as np
import sympy as sp
import mpmath as mp

R, z, k = sp.symbols('R z k', real=True)
COMPS = ('R', 'P', 'Z')
JET = {j: sp.symbols(f'v_{j} p_{j} q_{j} r_{j} s_{j} w_{j}') for j in COMPS}   # v, v_R, v_z, v_RR, v_Rz, v_zz


def Dtot(expr, var):
    """Total derivative of an expression in (R, z, jets of order <= 1) with respect to R or z."""
    out = sp.diff(expr, var)
    for j in COMPS:
        v, p, q, r, s_, w = JET[j]
        if var == R:
            out += sp.diff(expr, v) * p + sp.diff(expr, p) * r + sp.diff(expr, q) * s_
        else:
            out += sp.diff(expr, v) * q + sp.diff(expr, p) * s_ + sp.diff(expr, q) * w
    return out


def equations(psi, Ipol=1):
    """The six equations as linear forms in the jets; also the jet map (ft, g, ftt, gt, h) = Mjet (p, q, r, s, w)."""
    psiR, psiz = sp.diff(psi, R), sp.diff(psi, z)
    BR, BP, BZ = psiz / R, sp.Integer(Ipol) / R, -psiR / R
    vR, vP, vZ = JET['R'][0], JET['P'][0], JET['Z'][0]
    dR_ = lambda j: JET[j][1]
    dz_ = lambda j: JET[j][2]
    ik = sp.I * k
    SRR = dR_('R')
    SPP = (ik * vP + vR) / R
    SZZ = dz_('Z')
    SRP = (dR_('P') + (ik * vR - vP) / R) / 2
    SRZ = (dz_('R') + dR_('Z')) / 2
    SPZ = (dz_('P') + ik * vZ / R) / 2
    YR = SRR * BR + SRP * BP + SRZ * BZ
    YP = SRP * BR + SPP * BP + SPZ * BZ
    YZ = SRZ * BR + SPZ * BP + SZZ * BZ
    div = dR_('R') + vR / R + ik * vP / R + dz_('Z')
    G = lambda e: psiR * Dtot(e, R) + psiz * Dtot(e, z)
    E1 = YR * BR + YP * BP + YZ * BZ
    E2 = R * YP
    E3 = YR * psiR + YZ * psiz
    E4 = div
    E5 = G(E1)
    E6 = G(E2)
    eqs = [sp.expand(e) for e in (E1, E2, E3, E4, E5, E6)]
    # jet map for a scalar function (use the symbols of component 'R')
    v, p, q, r, s_, w = JET['R']
    T = lambda e: (psiz * Dtot(e, R) - psiR * Dtot(e, z)) / R
    Tv, Gv = (psiz * p - psiR * q) / R, psiR * p + psiz * q
    Mjet = sp.Matrix([Tv, Gv, T(Tv), T(Gv), G(Gv)]).jacobian(sp.Matrix([p, q, r, s_, w]))
    return eqs, Mjet, (BR, BP, BZ), (psiR, psiz)


@functools.lru_cache(maxsize=None)
def compiled(psi, Ipol=1):
    eqs, Mjet, Bf, dpsi = equations(psi, Ipol)
    A = [[sp.diff(e, JET[j][0]) for j in COMPS] for e in eqs]                        # 6 x 3
    Bc = [[[sp.diff(e, JET[j][m]) for m in range(1, 6)] for j in COMPS] for e in eqs]  # 6 x 3 x 5
    flat = [a for row in A for a in row] + [b for row in Bc for cj in row for b in cj] + list(Mjet)
    fn = sp.lambdify((R, z, k), flat, modules='mpmath', cse=True)
    return fn, eqs, Mjet


def point_coeffs(fn, Rv, zv, kv):
    """Coefficients of (f, ft, g, gt) in the six equations at one point; also the sizes of the ftt and h columns."""
    vals = fn(Rv, zv, kv)
    A = mp.matrix(6, 3)
    Bc = [[None] * 3 for _ in range(6)]
    pos = 0
    for i in range(6):
        for j in range(3):
            A[i, j] = vals[pos]; pos += 1
    for i in range(6):
        for j in range(3):
            Bc[i][j] = mp.matrix([vals[pos + m] for m in range(5)]).T; pos += 5
    Mj = mp.matrix(5, 5)
    for a in range(5):
        for b in range(5):
            Mj[a, b] = vals[pos]; pos += 1
    Minv = Mj ** -1
    cft, cg, cgt = mp.matrix(6, 3), mp.matrix(6, 3), mp.matrix(6, 3)
    junk = mp.mpf(0)
    for i in range(6):
        for j in range(3):
            row = Bc[i][j] * Minv          # coefficients of (ft, g, ftt, gt, h)
            cft[i, j], cg[i, j], cgt[i, j] = row[0], row[1], row[3]
            junk = max(junk, abs(row[2]), abs(row[4]))
    return A, cft, cg, cgt, junk


def fourier_D(N):
    """Fourier differentiation matrix on tau_m = 2 pi m / N, N odd (mpmath)."""
    assert N % 2 == 1
    D = mp.matrix(N, N)
    for m in range(N):
        for n in range(N):
            if m != n:
                D[m, n] = mp.mpf((-1) ** ((m - n) % 2)) / (2 * mp.sin(mp.pi * (m - n) / N))
    return D


def solovev_curve(s, c, N):
    """Points of the flux curve psi = s of psi = (R^2-1)^2 + c R^2 z^2 and d tau / dt = -4 sqrt(c) R."""
    s, c = mp.mpf(s), mp.mpf(c)
    taus = [2 * mp.pi * m / N for m in range(N)]
    Rs = [mp.sqrt(1 + mp.sqrt(s) * mp.cos(t)) for t in taus]
    zs = [mp.sqrt(s / c) * mp.sin(t) / Rm for t, Rm in zip(taus, Rs)]
    taudot = [-4 * mp.sqrt(c) * Rm for Rm in Rs]
    return taus, Rs, zs, taudot


def solovev_psi(c):
    return (R ** 2 - 1) ** 2 + sp.nsimplify(c) * R ** 2 * z ** 2


def assemble(psi, Rs, zs, taudot, kv, Ipol=1, scale=True):
    """Collocation matrix L (6N x 6N, mpmath) acting on (f_R, f_P, f_Z, g_R, g_P, g_Z), each of length N."""
    fn, _, _ = compiled(psi, Ipol)
    N = len(Rs)
    D = fourier_D(N)
    L = mp.matrix(6 * N, 6 * N)
    junk = mp.mpf(0)
    for m in range(N):
        A, cft, cg, cgt, jk = point_coeffs(fn, Rs[m], zs[m], kv)
        junk = max(junk, jk)
        for i in range(6):
            row = i * N + m
            # row scale: largest coefficient of the row's local symbol
            sc = 1
            if scale:
                sc = max([abs(A[i, j]) for j in range(3)] + [abs(cft[i, j]) for j in range(3)] +
                         [abs(cg[i, j]) for j in range(3)] + [abs(cgt[i, j]) for j in range(3)])
            for j in range(3):
                for n in range(N):
                    dt = taudot[m] * D[m, n]
                    L[row, j * N + n] += cft[i, j] * dt / sc
                    L[row, (3 + j) * N + n] += cgt[i, j] * dt / sc
                L[row, j * N + m] += A[i, j] / sc
                L[row, (3 + j) * N + m] += cg[i, j] / sc
    return L, junk


def to_np(L):
    n, m = L.rows, L.cols
    out = np.empty((n, m), dtype=complex)
    for a in range(n):
        for b in range(m):
            out[a, b] = complex(L[a, b])
    return out


def field_on_curve(vexprs, psi, Rs, zs, kv):
    """Sample (f, g) of an explicit field v = (vR, vP, vZ)(R, z) (sympy expressions) on the curve."""
    psiR, psiz = sp.diff(psi, R), sp.diff(psi, z)
    fs = [sp.lambdify((R, z, k), ve, modules='mpmath') for ve in vexprs]
    gs = [sp.lambdify((R, z, k), psiR * sp.diff(ve, R) + psiz * sp.diff(ve, z), modules='mpmath') for ve in vexprs]
    y = []
    for fl in (fs, gs):
        for f_ in fl:
            y += [f_(Rm, zm, kv) for Rm, zm in zip(Rs, zs)]
    return mp.matrix(y)


def direct_residuals(vexprs, psi, Rs, zs, kv, Ipol=1):
    """The six equations evaluated directly (symbolic derivatives of an explicit field) at the curve points."""
    _, eqs, _ = compiled(psi, Ipol)
    sub = {}
    for j, ve in zip(COMPS, vexprs):
        v, p, q, r, s_, w = JET[j]
        sub.update({v: ve, p: sp.diff(ve, R), q: sp.diff(ve, z), r: sp.diff(ve, R, 2),
                    s_: sp.diff(ve, R, z), w: sp.diff(ve, z, 2)})
    out = []
    for e in eqs:
        fe = sp.lambdify((R, z, k), e.subs(sub), modules='mpmath')
        out.append([fe(Rm, zm, kv) for Rm, zm in zip(Rs, zs)])
    return out, [sp.simplify(e.subs(sub)) for e in eqs]


KILLING = {
    0: [(sp.Integer(0), sp.Integer(0), sp.Integer(1)), (sp.Integer(0), R, sp.Integer(0))],
    1: [(sp.Integer(1), sp.I, sp.Integer(0)), (sp.I * z, -z, -sp.I * R)],
    -1: [(sp.Integer(1), -sp.I, sp.Integer(0)), (-sp.I * z, -z, sp.I * R)],
}


def check(c=2, s='1/4', N=41):
    mp.mp.dps = 30
    psi = solovev_psi(c)
    fn, eqs, Mjet = compiled(psi)
    print('symbolic: Killing fields in the six equations (must be 0 identically)')
    for kk, fields in KILLING.items():
        for ve in fields:
            sub = {}
            for j, vj in zip(COMPS, ve):
                v, p, q, r, s_, w = JET[j]
                sub.update({v: vj, p: sp.diff(vj, R), q: sp.diff(vj, z), r: sp.diff(vj, R, 2),
                            s_: sp.diff(vj, R, z), w: sp.diff(vj, z, 2)})
            res = [sp.simplify(e.subs(sub).subs(k, kk)) for e in eqs]
            print('  k =', kk, ve, '->', res)
    s = mp.mpf(sp.Rational(s).p) / sp.Rational(s).q
    taus, Rs, zs, taudot = solovev_curve(s, c, N)
    # psi on the curve
    fpsi = sp.lambdify((R, z), psi, modules='mpmath')
    print('curve: max |psi - s| =', mp.nstr(max(abs(fpsi(a, b) - s) for a, b in zip(Rs, zs)), 3))
    for kv in (0, 1, 2, 3):
        L, junk = assemble(psi, Rs, zs, taudot, kv, scale=False)
        # test field (not in the kernel)
        vt = (R * z + sp.Rational(3, 10) * R ** 2 - z ** 2 + 1, sp.Rational(1, 2) * R ** 2 * z - R + sp.I * z,
              z ** 3 - R ** 2 + sp.Rational(1, 3) * R * z)
        y = field_on_curve(vt, psi, Rs, zs, kv)
        res, _ = direct_residuals(vt, psi, Rs, zs, kv)
        Ly = L * y
        err = max(abs(Ly[i * N + m] - res[i][m]) for i in range(6) for m in range(N))
        big = max(abs(res[i][m]) for i in range(6) for m in range(N))
        print(f'k = {kv}: N = {N}, columns of ftt and h: {mp.nstr(junk, 3)}; test field: |L y - direct| = '
              f'{mp.nstr(err, 3)} (residual size {mp.nstr(big, 3)})')
        for ve in KILLING.get(kv, []):
            yk = field_on_curve(ve, psi, Rs, zs, kv)
            Lk = L * yk
            print('    Killing', ve, ': |L y| =', mp.nstr(max(abs(Lk[a]) for a in range(6 * N)), 3))


def singular_values(s, kv, N, c=2, dps=20, nsv=8):
    mp.mp.dps = dps
    psi = solovev_psi(c)
    taus, Rs, zs, taudot = solovev_curve(mp.mpf(s), c, N)
    L, junk = assemble(psi, Rs, zs, taudot, kv)
    Ln = to_np(L)
    sv = np.linalg.svd(Ln, compute_uv=False)
    return sv[::-1][:nsv], sv[0], Ln


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'check':
        check()
    elif cmd == 'sv':
        s = float(sp.Rational(sys.argv[2]))
        kv = int(sys.argv[3])
        Ns = [int(a) for a in sys.argv[4].split(',')]
        c = sp.Rational(sys.argv[5]) if len(sys.argv) > 5 else 2
        for N in Ns:
            sv, top, _ = singular_values(sp.Rational(sys.argv[2]), kv, N, c)
            print(f's = {sys.argv[2]} k = {kv} N = {N}: smallest singular values',
                  ' '.join(f'{x:.3e}' for x in sv), f'| largest {top:.3e}', flush=True)
