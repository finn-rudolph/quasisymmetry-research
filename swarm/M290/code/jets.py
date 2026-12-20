"""Certified 3-jets for the weak-QS invariant T = det(dF, dG, dH) (L4 Lemma 1), M290.

Functions of cylindrical coordinates (r, th, z) are represented by truncated Taylor polynomials in the offsets
(rho, vt, ze) about a base point, with complex-ball (python-flint acb) coefficients.  Every operation is exact
arithmetic on balls, so a ball for T that excludes 0 certifies T != 0 at the point.

Fields are given by physical cylindrical components (B_r, B_th, B_z).  Conventions:
  F = B.B (bilinear, no conjugation: for complex fields this is the complexified invariant),
  B(f) = B_r f_r + (B_th / r) f_th + B_z f_z,
  T_cyl = det d(F,G,H)/d(r,th,z) = r * T_cart, so T_cyl != 0 iff T != 0 for r > 0.

Chandrasekhar-Kendall (CK) mode (m, k) for curl B = lam B (brief convention, brief/beltrami_sum.py):
  psi = R(r) e^{i(m th + k z)},  R'' + R'/r + (g2 - m^2/r^2) R = 0,  g2 = lam^2 - k^2,
  B_r = lam psi_th / r + psi_rz,  B_th = -lam psi_r + psi_thz / r,  B_z = g2 psi.
  R = J_m(sqrt(g2) r) if g2 > 0, I_m(sqrt(-g2) r) if g2 < 0.
Vacuum mode: B = grad Phi, Phi = R(r) e^{i(m th + k z)}, R = I_m(|k| r) (k != 0) or r^|m| (k = 0).
Real fields are Re(.) of these (cos phase), built as (mode + conj mode)/2.
"""
from math import comb
import itertools
from flint import acb, arb, ctx

ctx.prec = 212


class Jet:
    """Truncated Taylor polynomial in 3 variables, valid to total degree `order`."""
    __slots__ = ('c', 'order')

    def __init__(self, c, order):
        self.c = c          # dict (a,b,c) -> acb
        self.order = order

    @staticmethod
    def const(v, order):
        return Jet({(0, 0, 0): acb(v)}, order)

    def __add__(self, o):
        if not isinstance(o, Jet):
            o = Jet.const(o, self.order)
        n = min(self.order, o.order)
        c = {}
        for k, v in self.c.items():
            if sum(k) <= n:
                c[k] = v
        for k, v in o.c.items():
            if sum(k) <= n:
                c[k] = c[k] + v if k in c else v
        return Jet(c, n)

    __radd__ = __add__

    def __neg__(self):
        return Jet({k: -v for k, v in self.c.items()}, self.order)

    def __sub__(self, o):
        return self + (-o if isinstance(o, Jet) else Jet.const(-acb(o), self.order))

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, Jet):
            o = acb(o)
            return Jet({k: v * o for k, v in self.c.items()}, self.order)
        n = min(self.order, o.order)
        c = {}
        for k1, v1 in self.c.items():
            s1 = sum(k1)
            if s1 > n:
                continue
            for k2, v2 in o.c.items():
                if s1 + sum(k2) > n:
                    continue
                k = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2])
                p = v1 * v2
                c[k] = c[k] + p if k in c else p
        return Jet(c, n)

    __rmul__ = __mul__

    def inv(self):
        """Reciprocal (constant term nonzero)."""
        c0 = self.val()
        dlt = self - c0
        out = Jet.const(1, self.order)
        term = Jet.const(1, self.order)
        for _ in range(self.order):
            term = term * dlt * (-1 / c0)
            out = out + term
        return out * (1 / c0)

    def d(self, i):
        """Partial derivative in variable i (0: r, 1: th, 2: z)."""
        c = {}
        for k, v in self.c.items():
            if k[i] == 0 or sum(k) > self.order:
                continue
            kk = list(k)
            kk[i] -= 1
            c[tuple(kk)] = v * k[i]
        return Jet(c, self.order - 1)

    def val(self):
        return self.c.get((0, 0, 0), acb(0))

    def grad(self):
        g = []
        for i in range(3):
            e = [0, 0, 0]
            e[i] = 1
            g.append(self.c.get(tuple(e), acb(0)))
        return g


def radial(coeffs, order):
    """Jet of a function of r from its Taylor coefficients a_j (f = sum a_j rho^j)."""
    return Jet({(j, 0, 0): acb(coeffs[j]) for j in range(min(order, len(coeffs) - 1) + 1)}, order)


def angular(m, k, th0, z0, order):
    """Jet of exp(i(m th + k z)) about (th0, z0)."""
    base = (acb(0, 1) * (acb(m) * acb(th0) + acb(k) * acb(z0))).exp()
    c = {}
    im, ik = acb(0, 1) * acb(m), acb(0, 1) * acb(k)
    fact = 1
    for j in range(order + 1):
        if j > 0:
            fact *= j
        for b in range(j + 1):
            # (im vt + ik ze)^j / j! -> sum binom(j,b) (im vt)^b (ik ze)^(j-b) / j!
            coef = base * comb(j, b) * im ** b * ik ** (j - b) / fact
            c[(0, b, j - b)] = coef
    return Jet(c, order)


def bessel_taylor(m, g2, r0, n):
    """Taylor coefficients of R(r) about r0, R = J_m(sqrt(g2) r) (g2>0) or I_m(sqrt(-g2) r) (g2<0)."""
    g2 = arb(g2)
    r0 = arb(r0)
    out = []
    fact = 1
    if g2 > 0:
        g = g2.sqrt()
        x = acb(g * r0)
        for j in range(n + 1):
            if j > 0:
                fact *= j
            s = acb(0)
            for i in range(j + 1):
                s += (-1) ** i * comb(j, i) * x.bessel_j(m - j + 2 * i)
            out.append(s * g ** j / (2 ** j) / fact)
    elif g2 < 0:
        g = (-g2).sqrt()
        x = acb(g * r0)
        for j in range(n + 1):
            if j > 0:
                fact *= j
            s = acb(0)
            for i in range(j + 1):
                s += comb(j, i) * x.bessel_i(m - j + 2 * i)
            out.append(s * g ** j / (2 ** j) / fact)
    else:
        raise ValueError('g2 = 0: use null_mode')
    return out


def power_taylor(p, r0, n):
    """Taylor coefficients of r^p about r0."""
    r0 = arb(r0)
    out = []
    for j in range(n + 1):
        out.append(acb(comb(p, j)) * r0 ** (p - j) if j <= p else acb(0))
    return out


class Point:
    def __init__(self, r0, th0, z0, order=3):
        self.r0, self.th0, self.z0 = arb(r0), arb(th0), arb(z0)
        self.order = order
        self.r = radial([self.r0, 1], order + 2)
        self.rinv = radial([(-1) ** j / self.r0 ** (j + 1) for j in range(order + 3)], order + 2)


def ck_mode(P, m, k, lam, amp=1, conj=False):
    """Complex CK mode as physical components (jets valid to order P.order). conj: complex conjugate mode."""
    lam = arb(lam)
    k = arb(k)
    g2 = lam ** 2 - k ** 2
    n = P.order + 2
    R = radial(bessel_taylor(m, g2, P.r0, n), n)
    mm, kk = (-m, -k) if conj else (m, k)
    E = angular(mm, kk, P.th0, P.z0, n)
    # R is real on the real axis, so conj(R e^{i(m th+kz)}) = R e^{-i(m th+kz)}
    a = acb(amp).conjugate() if conj else acb(amp)
    psi = R * E * a
    psi_r, psi_t, psi_z = psi.d(0), psi.d(1), psi.d(2)
    Br = lam * psi_t * P.rinv + psi_r.d(2)
    Bt = -lam * psi_r + psi_t.d(2) * P.rinv
    Bz = g2 * psi
    return [Br, Bt, Bz]


def vac_mode(P, m, k, amp=1, conj=False):
    """Complex vacuum mode grad(R e^{i(m th + k z)})."""
    n = P.order + 1
    if k != 0:
        R = radial(bessel_taylor(m, -arb(k) ** 2, P.r0, n), n)
    else:
        R = radial(power_taylor(abs(m), P.r0, n), n)
    mm, kk = (-m, -k) if conj else (m, k)
    E = angular(mm, kk, P.th0, P.z0, n)
    a = acb(amp).conjugate() if conj else acb(amp)
    Phi = R * E * a
    return [Phi.d(0), Phi.d(1) * P.rinv, Phi.d(2)]


def real_part(field_plus, field_minus):
    return [(a + b) * acb(0.5) for a, b in zip(field_plus, field_minus)]


def add(*fields):
    out = fields[0]
    for f in fields[1:]:
        out = [a + b for a, b in zip(out, f)]
    return out


def scale(f, s):
    return [a * acb(s) for a in f]


def lundquist(P, lam, amp=1):
    n = P.order
    lam = arb(lam)
    J0 = radial(bessel_taylor(0, lam ** 2, P.r0, n), n)
    J1 = radial(bessel_taylor(1, lam ** 2, P.r0, n), n)
    zero = Jet.const(0, n)
    return [zero, J1 * acb(amp), J0 * acb(amp)]


def uniform_z(P, b=1):
    n = P.order
    return [Jet.const(0, n), Jet.const(0, n), Jet.const(b, n)]


def Bop(B, f, P):
    return B[0] * f.d(0) + B[1] * P.rinv * f.d(1) + B[2] * f.d(2)


def T_of(B, P):
    """T_cyl and the gradient matrix (rows dF, dG, dH)."""
    F = B[0] * B[0] + B[1] * B[1] + B[2] * B[2]
    G = Bop(B, F, P)
    H = Bop(B, G, P)
    M = [F.grad(), G.grad(), H.grad()]
    det = (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
           - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
           + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
    return det, M, (F, G, H)


def curl_residual(B, P, lam):
    """Max |curl B - lam B| at the point (physical cylindrical components)."""
    Br, Bt, Bz = B
    cr = P.rinv * Bz.d(1) - Bt.d(2)
    ct = Br.d(2) - Bz.d(0)
    cz = P.rinv * ((P.r * Bt).d(0) - Br.d(1))
    res = [cr - Br * acb(lam), ct - Bt * acb(lam), cz - Bz * acb(lam)]
    return max(abs(x.val()).upper() for x in res)


def div_residual(B, P):
    Br, Bt, Bz = B
    dv = P.rinv * (P.r * Br).d(0) + P.rinv * Bt.d(1) + Bz.d(2)
    return abs(dv.val()).upper()


def certified_nonzero(x):
    """True if the ball x excludes 0."""
    return not x.contains(0)
