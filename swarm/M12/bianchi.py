"""Linearised contracted Bianchi identity as explicit row syzygies of P1's (extended) matrix.

For any metric, B_j = g^{ik} nabla_k R_ij - (1/2) d_j R = 0.  Linearising at a background J and writing
R_ij = num_ij / den_ij:  dB_j = sum_m [ A^k_{jm} d_k(dnum_m) + C_{jm} dnum_m ] + (terms proportional to Ric(J), which on
columns of degree >= N-1 only reach degree >= N-2).  So for every J the rows
    Y[(j, mu), (m, nu)] = coefficient of x^mu in  A^k_{jm} d_k x^nu + C_{jm} x^nu ,   |mu| <= N-3,
are left-kernel vectors of the top-two-block matrix T2 (columns of degree N-1, N), and at a solution jet of all of M.
build_Y(jets, N, rowmeta, dB) returns Y (rows (j, mu) with |mu| <= dB) in the row order of m12lib.build.
"""
import pickle
import numpy as np
import sympy as sp
from m12lib import S3, P, inv_mod, monos3

IDX = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
MOF = {}
for m, (i, j) in enumerate(IDX):
    MOF[(i, j)] = m; MOF[(j, i)] = m


def inv(a):
    """power-series inverse (a.a[0,0,0] != 0)."""
    n = a.n
    a0 = int(a.a[0, 0, 0]); i0 = inv_mod(a0)
    b = S3.const(i0, n)
    one = S3.const(1, n)
    it = 1
    while (1 << (it - 1)) <= n + 1:
        b = b + b * (one - a * b)
        it += 1
    return b


def geometry(jets):
    E, F, b, W, C = (jets[k] for k in ('E', 'F', 'b', 'W', 'C'))
    n = E.n
    iE, ib = inv(E), inv(b)
    H = (b + F * F) * iE
    gi = [[None] * 3 for _ in range(3)]
    gi[0][0] = E; gi[0][1] = gi[1][0] = F; gi[1][1] = H
    gi[0][2] = gi[2][0] = -(W * E + C * F) * ib
    gi[1][2] = gi[2][1] = -(W * F + C * H) * ib
    gi[2][2] = (1 + (W * W * E + 2 * (W * C * F) + C * C * H) * ib) * ib
    # metric = adjugate (det = 1)
    g = [[None] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            r = [x for x in range(3) if x != j]; c = [x for x in range(3) if x != i]
            minor = gi[r[0]][c[0]] * gi[r[1]][c[1]] - gi[r[0]][c[1]] * gi[r[1]][c[0]]
            g[i][j] = minor if (i + j) % 2 == 0 else -minor
    dg = [[[g[i][j].d(k) for k in range(3)] for j in range(3)] for i in range(3)]
    i2 = inv_mod(2)
    Gam = [[[None] * 3 for _ in range(3)] for _ in range(3)]
    for l in range(3):
        for i in range(3):
            for k in range(i, 3):
                s = S3.zero(n)
                for m in range(3):
                    s = s + gi[l][m] * (dg[m][k][i] + dg[m][i][k] - dg[i][k][m])
                Gam[l][i][k] = Gam[l][k][i] = s * i2
    return gi, g, Gam


def bianchi_coeffs(jets, dens):
    """A[j][m][k], C[j][m]: dB_j = sum_m A^k_{jm} d_k dnum_m + C_{jm} dnum_m."""
    gi, g, Gam = geometry(jets)
    n = jets['E'].n
    i2 = inv_mod(2)
    a = [[[S3.zero(n) for _ in range(3)] for _ in range(6)] for _ in range(3)]   # coefficient of d_k rho_m
    bb = [[S3.zero(n) for _ in range(6)] for _ in range(3)]                      # coefficient of rho_m
    V = [S3.zero(n) for _ in range(3)]
    for l in range(3):
        for i in range(3):
            for k in range(3):
                V[l] = V[l] + gi[i][k] * Gam[l][i][k]
    for j in range(3):
        for i in range(3):
            for k in range(3):
                m = MOF[(i, j)]
                a[j][m][k] = a[j][m][k] + gi[i][k]                        # term 1
        for l in range(3):
            m = MOF[(l, j)]
            bb[j][m] = bb[j][m] - V[l]                                     # term 2
        for i in range(3):
            for l in range(3):
                m = MOF[(i, l)]
                s = S3.zero(n)
                for k in range(3):
                    s = s + gi[i][k] * Gam[l][j][k]
                bb[j][m] = bb[j][m] - s                                    # term 3
        for k in range(3):
            for l in range(3):
                m = MOF[(k, l)]
                bb[j][m] = bb[j][m] - gi[k][l].d(j) * i2                  # term 4
                a[j][m][j] = a[j][m][j] - gi[k][l] * i2                   # term 5
    # rho_m = dnum_m * invden_m
    A = [[[None] * 3 for _ in range(6)] for _ in range(3)]
    Cc = [[None] * 6 for _ in range(3)]
    for m in range(6):
        idn = inv(dens[m])
        didn = [idn.d(k) for k in range(3)]
        for j in range(3):
            c = bb[j][m] * idn
            for k in range(3):
                A[j][m][k] = a[j][m][k] * idn
                c = c + a[j][m][k] * didn[k]
            Cc[j][m] = c
    return A, Cc


def den_series(jets):
    dat = pickle.load(open('swarm/M12/ext_sym.pkl', 'rb'))
    out = []
    for d in dat['den']:
        f = sp.lambdify([sp.Symbol('E'), sp.Symbol('b')], d, modules=[{}])
        out.append(f(jets['E'], jets['b']))
    return out


def build_Y(jets, N, rowmeta, dB):
    A, Cc = bianchi_coeffs(jets, den_series(jets))
    rowidx = {rm: r for r, rm in enumerate(rowmeta)}
    outs = [(j, mu) for j in range(3) for mu in monos3(dB)]
    oidx = {o: q for q, o in enumerate(outs)}
    Y = np.zeros((len(outs), len(rowmeta)), dtype=np.int64)
    for (m, nu), r in rowidx.items():
        for j in range(3):
            terms = [(Cc[j][m], nu, 1)]
            for k in range(3):
                if nu[k] > 0:
                    nu2 = list(nu); nu2[k] -= 1
                    terms.append((A[j][m][k], tuple(nu2), nu[k]))
            for ser, base, fac in terms:
                A_ = dB - sum(base)
                if A_ < 0:
                    continue
                blk = ser.a[:A_ + 1, :A_ + 1, :A_ + 1]
                for (i0, j0, k0) in zip(*np.nonzero(blk)):
                    mu = (base[0] + i0, base[1] + j0, base[2] + k0)
                    if sum(mu) <= dB:
                        q = oidx[(j, mu)]
                        Y[q, r] = (Y[q, r] + fac * int(blk[i0, j0, k0])) % P
    return Y, outs
