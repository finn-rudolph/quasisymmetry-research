"""Independent implementation of the definitions in STATEMENT.md (no project code).

Truncated power series in (x, y, z) at 0 with exact rational coefficients: dict {(i, j, k): Fraction}.
chi: a real sigma-odd harmonic polynomial.  Fields: B = grad chi, F = |B|^2, G = B.grad F, H = B.grad G,
N = grad F x grad G, W = B.N, T = N.grad H, D = N.grad W, u = N/W.
Line quantities on l = x-axis: m = u_y + i u_z, a = e_x.(u x B), s = S_u(e_x, B x e_x), S_u = (Du + Du^T)/2.
"""
from fractions import Fraction as Fr
from math import factorial
import random


def trunc(A, N):
    return {k: v for k, v in A.items() if sum(k) <= N and v != 0}


def add(A, B, cb=1):
    out = dict(A)
    for k, v in B.items():
        out[k] = out.get(k, 0) + cb * v
    return {k: v for k, v in out.items() if v != 0}


def scale(A, c):
    return {k: c * v for k, v in A.items() if c * v != 0}


def mul(A, B, N):
    out = {}
    Bl = list(B.items())
    for k1, v1 in A.items():
        d1 = sum(k1)
        if d1 > N:
            continue
        for k2, v2 in Bl:
            if d1 + sum(k2) <= N:
                key = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2])
                out[key] = out.get(key, 0) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def d(A, ax):
    out = {}
    for k, v in A.items():
        if k[ax] >= 1:
            kk = list(k); kk[ax] -= 1
            out[tuple(kk)] = v * k[ax]
    return out


def grad(A):
    return [d(A, 0), d(A, 1), d(A, 2)]


def dot(U, V, N):
    r = {}
    for i in range(3):
        r = add(r, mul(U[i], V[i], N))
    return r


def cross(U, V, N):
    return [add(mul(U[1], V[2], N), mul(U[2], V[1], N), -1),
            add(mul(U[2], V[0], N), mul(U[0], V[2], N), -1),
            add(mul(U[0], V[1], N), mul(U[1], V[0], N), -1)]


def inv(A, N):
    a0 = A.get((0, 0, 0), 0)
    assert a0 != 0
    R = scale({k: v for k, v in A.items() if k != (0, 0, 0)}, Fr(-1) / a0)   # -(A - a0)/a0
    out = {(0, 0, 0): Fr(1)}
    P = {(0, 0, 0): Fr(1)}
    for _ in range(N):
        P = mul(P, R, N)
        if not P:
            break
        out = add(out, P)
    return scale(out, Fr(1) / a0)


def laplacian(A):
    r = {}
    for ax in range(3):
        r = add(r, d(d(A, ax), ax))
    return r


def is_sigma_odd(A):
    return all((k[1] + k[2]) % 2 == 1 for k in A)


# ---------------------------------------------------------------- building sigma-odd harmonic polynomials
def harmonic_from_slices(d_, phi0, phi1):
    """homogeneous harmonic polynomial of degree d_ with chi|_{x=0} = phi0 (deg d_ in y,z) and d_x chi|_{x=0} = phi1
    (deg d_-1); phi as dicts {(j, k): coeff}.  phi_{i+2} = -Lap_perp(phi_i) / ((i+2)(i+1))."""
    def lap_perp(P):
        out = {}
        for (j, k), v in P.items():
            if j >= 2:
                out[(j - 2, k)] = out.get((j - 2, k), 0) + v * j * (j - 1)
            if k >= 2:
                out[(j, k - 2)] = out.get((j, k - 2), 0) + v * k * (k - 1)
        return {kk: vv for kk, vv in out.items() if vv != 0}
    phis = {0: dict(phi0), 1: dict(phi1)}
    for i in range(0, d_ - 1):
        if i in phis:
            phis[i + 2] = {k: -v / ((i + 2) * (i + 1)) for k, v in lap_perp(phis[i]).items()}
    out = {}
    for i, P in phis.items():
        for (j, k), v in P.items():
            if v != 0:
                assert i + j + k == d_
                out[(i, j, k)] = out.get((i, j, k), 0) + Fr(v)
    return {k: v for k, v in out.items() if v != 0}


def odd_basis(d_):
    """basis of sigma-odd homogeneous harmonic polynomials of degree d_ (as list of dicts)"""
    basis = []
    if d_ % 2 == 1:      # phi0 of odd degree d_ in (y, z), phi1 = 0
        for j in range(d_ + 1):
            basis.append(harmonic_from_slices(d_, {(j, d_ - j): Fr(1)}, {}))
    else:                # phi0 = 0, phi1 of odd degree d_ - 1
        for j in range(d_):
            basis.append(harmonic_from_slices(d_, {}, {(j, d_ - 1 - j): Fr(1)}))
    return basis


# ---------------------------------------------------------------- the quantities of the statement
class Jet:
    def __init__(self, chi, Nt):
        """chi: polynomial (dict), Nt: truncation degree for u (u computed to total degree Nt)"""
        self.chi = chi
        M = Nt + 3                       # chi derivatives needed to order Nt + 3 for N to degree Nt
        B = grad(chi)
        self.B = B
        F = dot(B, B, M)
        gF = grad(F)
        G = dot(B, gF, M)
        gG = grad(G)
        H = dot(B, gG, M)
        gH = grad(H)
        N = cross(gF, gG, M)
        W = dot(N, B, M)
        gW = grad(W)
        self.F, self.G, self.H, self.N, self.W = F, G, H, N, W
        self.T = dot(N, gH, M)
        self.D = dot(N, gW, M)
        iW = inv(trunc(W, Nt), Nt)
        self.u = [mul(trunc(N[i], Nt), iW, Nt) for i in range(3)]
        self.Nt = Nt

    @staticmethod
    def c(A, k=(0, 0, 0)):
        return A.get(k, Fr(0))

    def line(self, A, n):
        """Taylor coefficients of A restricted to l, orders 0..n"""
        return [A.get((j, 0, 0), Fr(0)) for j in range(n + 1)]

    def conditions(self, L):
        """Taylor coefficients of T and D at 0 of total degree <= L - 4 (dict label -> value)"""
        out = {}
        for nm, A in (('T', self.T), ('D', self.D)):
            for dg in range(0, L - 3):
                for i in range(dg + 1):
                    for j in range(dg - i + 1):
                        k = dg - i - j
                        out['%s[%d,%d,%d]' % (nm, i, j, k)] = A.get((i, j, k), Fr(0))
        return out

    def normal_form(self):
        chi = self.chi
        return dict(chi_y=self.c(chi, (0, 1, 0)), chi_z=self.c(chi, (0, 0, 1)), chi_xy=self.c(chi, (1, 1, 0)),
                    W0=self.c(self.W))

    def params(self):
        h0 = -self.c(self.chi, (1, 0, 1))
        g0 = self.c(self.W) / 2
        return h0, g0

    def m_series(self, n):
        """m = u_y + i u_z on l: list of (re, im), orders 0..n"""
        uy = self.line(self.u[1], n); uz = self.line(self.u[2], n)
        return list(zip(uy, uz))

    def a_series(self, n):
        """a = e_x.(u x B) = u_y B_z - u_z B_y on l"""
        ux = cross(self.u, self.B, n)[0]
        return self.line(ux, n)

    def s_series(self, n):
        """s = S_u(e_x, B x e_x) on l, S_u = (Du + Du^T)/2, (Du)_{ij} = d_j u_i"""
        Nn = n
        B = [trunc(b, Nn) for b in self.B]
        v = cross(B, [{}, {}, {}], Nn)  # placeholder
        ex = [{(0, 0, 0): Fr(1)}, {}, {}]
        v = cross(B, ex, Nn)            # B x e_x
        # S(e_x, v) = 1/2 sum_i [ (Du)_{x i} v_i + (Du)_{i x} v_i ] = 1/2 sum_i [ d_i u_x + d_x u_i ] v_i
        tot = {}
        for i in range(3):
            term = add(d(self.u[0], i), d(self.u[i], 0))
            tot = add(tot, mul(trunc(term, Nn), v[i], Nn))
        return self.line(scale(tot, Fr(1, 2)), n)

    def c_m(self, mdeg, n):
        """c_m(x) = (2/(2^m m!)) (d_y - i d_z)^m chi on l, orders 0..n, as list of (re, im)"""
        # (d_y - i d_z)^m = sum_l C(m,l) d_y^(m-l) (-i d_z)^l
        from math import comb
        res = []
        for j in range(n + 1):
            re = Fr(0); im = Fr(0)
            for l in range(mdeg + 1):
                coef = comb(mdeg, l)
                # (-i)^l
                ph = [(1, 0), (0, -1), (-1, 0), (0, 1)][l % 4]
                # d_x^j d_y^(m-l) d_z^l chi at 0 / j!  (Taylor coefficient in x of order j)
                key = (j, mdeg - l, l)
                val = self.chi.get(key, Fr(0)) * factorial(mdeg - l) * factorial(l)
                re += coef * ph[0] * val
                im += coef * ph[1] * val
            f = Fr(2, 2 ** mdeg * factorial(mdeg))
            res.append((re * f, im * f))
        return res


def rand_q(rng, lo=-9, hi=9, den=7):
    return Fr(rng.randint(lo, hi), rng.randint(1, den))


def random_normal_chi(rng, deg, h0, fix=None):
    """random sigma-odd harmonic polynomial of degree <= deg in normal form (chi_y = 1, chi_z = 0, chi_xy = 1,
    chi_xz = -h0); returns (chi, free) where free[d_] = list of basis polys of degree d_ with their coefficients"""
    chi = harmonic_from_slices(1, {(1, 0): Fr(1)}, {})
    chi = add(chi, harmonic_from_slices(2, {}, {(1, 0): Fr(1), (0, 1): -h0}))
    coeffs = {}
    for d_ in range(3, deg + 1):
        bas = odd_basis(d_)
        cs = [rand_q(rng) for _ in bas]
        if fix and d_ in fix:
            for idx, val in fix[d_].items():
                cs[idx] = val
        coeffs[d_] = (bas, cs)
        for b, c in zip(bas, cs):
            chi = add(chi, scale(b, c))
    return chi, coeffs
