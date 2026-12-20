"""Cartesian certified jets for fields about arbitrary straight axes (M290, part B, different axes).

A CK mode about the axis through c with direction Q^T e_z (Q orthogonal): in local coordinates x' = Q (x - c),
  psi = R(r') e^{i(m th' + k z')},  B' = lam curl(psi e_z) + curl curl(psi e_z)
     = lam (psi_y, -psi_x, 0) + (psi_xz, psi_yz, -psi_xx - psi_yy)   (primed coordinates),
and B = Q^T B'.  Lundquist field = lam^-2 CK(0, 0).  Vacuum mode: B' = grad'(R e^{i(m th' + k z')}).
r' = sqrt(x'^2 + y'^2) and e^{i th'} = (x' + i y')/r' are composed as jets.  T_cart = det(dF, dG, dH) with
Cartesian derivatives; F = B.B, G = B.grad F, H = B.grad G.
"""
import sys
sys.path.insert(0, 'swarm/M290/code')
from jets import Jet, acb, arb, bessel_taylor, power_taylor, certified_nonzero, ctx
from math import comb


def coord(i, x0, order):
    c = {(0, 0, 0): acb(x0)}
    e = [0, 0, 0]
    e[i] = 1
    c[tuple(e)] = acb(1)
    return Jet(c, order)


def compose(coeffs, u):
    """sum_j coeffs[j] (u - u0)^j, coeffs = Taylor coefficients about u0 = u.val()."""
    d = u - u.val()
    out = Jet.const(0, u.order)
    pw = Jet.const(1, u.order)
    for j, cj in enumerate(coeffs):
        if j > u.order:
            break
        out = out + pw * cj
        pw = pw * d
    return out


def sqrt_taylor(s0, n):
    # (s0 + d)^(1/2) = sum binom(1/2, j) s0^(1/2 - j) d^j
    out = []
    b = arb(1)
    for j in range(n + 1):
        if j > 0:
            b = b * (arb(1) / 2 - (j - 1)) / j
        out.append(acb(b * s0.sqrt() / s0 ** j))
    return out


def pow_jet(J, n):
    out = Jet.const(1, J.order)
    for _ in range(n):
        out = out * J
    return out


class Frame:
    """Local frame of an axis: centre c (3 arb), rotation Q (3x3 arb rows), base point x0 (3 arb)."""

    def __init__(self, x0, c=(0, 0, 0), Q=None, order=5):
        self.order = order
        X = [coord(i, x0[i], order) for i in range(3)]
        Q = Q or [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
        self.Q = [[arb(q) for q in row] for row in Q]
        self.Xp = [sum((X[j] - arb(c[j])) * self.Q[i][j] for j in range(3)) for i in range(3)]
        xp, yp, zp = self.Xp
        s = xp * xp + yp * yp
        s0 = s.val().real
        self.r = compose(sqrt_taylor(s0, order), s)
        self.rinv = self.r.inv()
        self.eith = (xp + yp * acb(0, 1)) * self.rinv
        self.eith_c = (xp - yp * acb(0, 1)) * self.rinv
        self.zp = zp

    def angular(self, m, k):
        e = self.eith if m >= 0 else self.eith_c
        kz = self.zp * (acb(0, 1) * acb(k))
        # e^{i k z'} by composition of exp about kz0
        z0 = kz.val()
        ex = [z0.exp() / _fact(j) for j in range(self.order + 1)]
        return pow_jet(e, abs(m)) * compose(ex, kz)

    def radial(self, coeffs):
        return compose(coeffs, self.r)

    def to_global(self, Bp):
        # B = Q^T B'
        return [sum(Bp[i] * self.Q[i][j] for i in range(3)) for j in range(3)]


def _fact(j):
    f = 1
    for i in range(2, j + 1):
        f *= i
    return f


def dp(J, i, fr):
    """Derivative in primed coordinate i: d/dx'_i = sum_j Q[i][j] d/dx_j."""
    return sum(J.d(j) * fr.Q[i][j] for j in range(3))


def ck_field(fr, m, k, lam, amp=1, conj=False):
    lam, k = arb(lam), arb(k)
    g2 = lam ** 2 - k ** 2
    n = fr.order
    R = fr.radial(bessel_taylor(abs(m), g2, fr.r.val().real, n))
    if m < 0:
        R = R * ((-1) ** abs(m))       # J_{-m} = (-1)^m J_m ; I_{-m} = I_m (sign absorbed in amplitude for I)
    E = fr.angular(-m if conj else m, -k if conj else k)
    a = acb(amp).conjugate() if conj else acb(amp)
    psi = R * E * a
    px, py = dp(psi, 0, fr), dp(psi, 1, fr)
    Bp = [lam * py + dp(px, 2, fr), -lam * px + dp(py, 2, fr), -(dp(px, 0, fr) + dp(py, 1, fr))]
    return fr.to_global(Bp)


def real_ck_field(fr, m, k, lam, amp=1):
    a = ck_field(fr, m, k, lam, amp)
    b = ck_field(fr, m, k, lam, amp, conj=True)
    return [(x + y) * acb(0.5) for x, y in zip(a, b)]


def lundquist_field(fr, lam, amp=1):
    lam = arb(lam)
    B = ck_field(fr, 0, 0, lam)
    return [x * acb(amp / lam ** 2 if not isinstance(amp, (int, float)) else arb(amp) / lam ** 2) for x in B]


def vac_field(fr, m, k, amp=1, conj=False):
    n = fr.order
    if k != 0:
        R = fr.radial(bessel_taylor(abs(m), -arb(k) ** 2, fr.r.val().real, n))
    else:
        R = fr.radial(power_taylor(abs(m), fr.r.val().real, n))
    E = fr.angular(-m if conj else m, -k if conj else k)
    a = acb(amp).conjugate() if conj else acb(amp)
    Phi = R * E * a
    return fr.to_global([dp(Phi, i, fr) for i in range(3)])


def real_vac_field(fr, m, k, amp=1):
    a, b = vac_field(fr, m, k, amp), vac_field(fr, m, k, amp, conj=True)
    return [(x + y) * acb(0.5) for x, y in zip(a, b)]


def add(*fs):
    out = fs[0]
    for f in fs[1:]:
        out = [a + b for a, b in zip(out, f)]
    return out


def scale(f, s):
    return [x * acb(s) for x in f]


def T_cart(B):
    F = B[0] * B[0] + B[1] * B[1] + B[2] * B[2]
    Bop = lambda f: B[0] * f.d(0) + B[1] * f.d(1) + B[2] * f.d(2)
    G = Bop(F)
    H = Bop(G)
    M = [F.grad(), G.grad(), H.grad()]
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def curl_res(B, lam):
    c = [B[2].d(1) - B[1].d(2), B[0].d(2) - B[2].d(0), B[1].d(0) - B[0].d(1)]
    return max(abs((c[i] - B[i] * acb(lam)).val()).upper() for i in range(3))


def div_res(B):
    return abs((B[0].d(0) + B[1].d(1) + B[2].d(2)).val()).upper()
