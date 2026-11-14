"""Exact (mod p) adapted-coordinate jets of a GENERAL axisymmetric equilibrium (arbitrary profiles), for P1's M_N.

Psi(R,Z) = Phi(sigma, Z), sigma = R^2.  Grad-Shafranov  Delta* Psi = -R^2 p'(Psi) - F F'(Psi)  reads
    Phi_ZZ = -4 sigma Phi_ss - sigma p'(Phi) - FF'(Phi).
Cauchy data at Z = Z0:  Phi(sigma, Z0) = sum_{k>=1} f_k (sigma - R0^2)^k,  Phi_Z(sigma, Z0) = sum_{k>=0} g_k (sigma - R0^2)^k
(so Psi0 = 0 at the base point (R0, 0, Z0)); profiles p'(Phi) = sum pi_k Phi^k, FF'(Phi) = sum phi_k Phi^k, F(0) = f0.
B = grad Psi x grad phi + F grad phi, u = (-y, x, 0), psi = Psi (normalised label: u Killing), adapted coordinates
from the transversal (R0 + rho(psi), 0, Z0) as in P1's seed.py.  All arithmetic mod P (serp.P).
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
from fractions import Fraction
import numpy as np
from serp import Ser, P, inv_mod


def q(x):
    if isinstance(x, (int, np.integer)):
        return int(x) % P
    fr = Fraction(x)
    return fr.numerator % P * inv_mod(fr.denominator) % P


def poly_in(coefs, X, n, start=0):
    """sum_k coefs[k] X^(k+start) as a Ser (X a Ser)."""
    out = Ser.const(0, n)
    for k in reversed(range(len(coefs))):
        out = out * X + Ser.const(q(coefs[k]), n)
    for _ in range(start):
        out = out * X
    return out


def gs_phi(n, R0, fco, gco, pco, qco):
    """Phi as a 2-variable series in (a, z) = (sigma - R0^2, Z - Z0), total degree <= n."""
    s0 = q(R0) * q(R0) % P
    a, z = Ser.var(0, n), Ser.var(1, n)
    sig = a + s0
    f = poly_in(fco, a, n, start=1)
    g = poly_in(gco, a, n)
    Phi = f + g * z
    for _ in range(n // 2 + 3):
        rhs = -(sig * Phi.d(0).d(0) * 4) - sig * poly_in(pco, Phi, n) - poly_in(qco, Phi, n)
        Phi = f + g * z + rhs.integ(1).integ(1)
    rhs = -(sig * Phi.d(0).d(0) * 4) - sig * poly_in(pco, Phi, n) - poly_in(qco, Phi, n)
    assert (Phi.d(1).d(1) - rhs).is_zero(n - 2), 'GS recursion failed'
    return Phi


def compose(c, A, Zs):
    """sum_ij c.a[i,j] A^i Zs^j  (A, Zs Ser without constant term)."""
    n = A.n
    m = c.n
    Zp = [Ser.const(1, n)]
    for _ in range(m):
        Zp.append(Zp[-1] * Zs)
    out = Ser.const(0, n)
    for i in reversed(range(m + 1)):
        inner = Ser.const(0, n)
        for j in range(m + 1 - i):
            if c.a[i, j]:
                inner = inner + Zp[j] * int(c.a[i, j])
        out = out * A + inner
    return out


def gs_seed(n, R0, Z0, fco, gco, pco, qco, f0, verbose=False):
    R0q, Z0q, f0q = q(R0), q(Z0), q(f0)
    s0 = R0q * R0q % P
    Phi = gs_phi(n + 2, R0, fco, gco, pco, qco)
    Phi_a, Phi_z = Phi.d(0), Phi.d(1)
    # F^2 = f0^2 + 2 int_0^Phi FF'
    Fsq_co = [0, f0q * f0q % P] + [0] * 0
    psi, t = Ser.var(0, n), Ser.var(1, n)
    one = Ser.const(1, n)

    def Fp_of(Ph):
        I = Ser.const(0, n)
        for k in reversed(range(len(qco))):
            I = I * Ph + Ser.const(q(qco[k]) * inv_mod(k + 1) % P, n)
        I = I * Ph
        return (Ser.const(f0q * f0q % P, n) + I * 2).sqrt(f0q)

    # transversal: psi = Phi((R0+rho)^2 - R0^2, 0) = f(2 R0 rho + rho^2)
    a1 = 2 * R0q * q(fco[0]) % P
    a1inv = inv_mod(a1)
    rho = Ser.const(0, n)
    for _ in range(n + 2):
        A = rho * (2 * R0q) + rho * rho
        full = poly_in(fco, A, n, start=1)
        rho = rho + (psi - full) * a1inv
    A = rho * (2 * R0q) + rho * rho
    assert (poly_in(fco, A, n, start=1) - psi).is_zero(), 'reversion failed'
    gamma = [one * R0q + rho, Ser.const(0, n), one * Z0q]

    def Bfield(X):
        sig = X[0] * X[0] + X[1] * X[1]
        isig = sig.inv()
        A = sig - s0
        Zs = X[2] - Z0q
        Pa = compose(Phi_a, A, Zs)
        Pz = compose(Phi_z, A, Zs)
        Fp = Fp_of(compose(Phi, A, Zs))
        return [-(Pz * X[0] + Fp * X[1]) * isig, (Fp * X[0] - Pz * X[1]) * isig, Pa * 2]

    X = list(gamma)
    for _ in range(n + 1):
        Bx = Bfield(X)
        X = [gamma[i] + Bx[i].integ(1) for i in range(3)]
    Bx = Bfield(X)
    assert all((X[i].d(1) - Bx[i]).is_zero(n - 1) for i in range(3)), 'flow failed'
    Xp = [X[i].d(0) for i in range(3)]
    Xt = [X[i].d(1) for i in range(3)]
    u = [-X[1], X[0], Ser.const(0, n)]
    dot = lambda a, b: a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
    gpp, gps, gpt = dot(Xp, Xp), dot(Xp, u), dot(Xp, Xt)
    gss, gst, gtt = dot(u, u), dot(u, Xt), dot(Xt, Xt)
    det = (gpp * (gss * gtt - gst * gst) - gps * (gps * gtt - gst * gpt) + gpt * (gps * gst - gss * gpt))
    assert (det - 1).is_zero(n - 1), 'det g != 1'
    E = gss * gtt - gst * gst
    F = -(gps * gtt - gpt * gst)
    b, C, w = gtt, gst, gpt
    Pser = w.d(1) - b.d(0)
    assert C.d(1).is_zero(n - 2), 'C depends on t'
    assert Pser.d(1).is_zero(n - 3), 'p-prime depends on t'
    zero = Ser.const(0, n)
    bg = {'E': E, 'E_p': E.d(0), 'E_s': zero, 'E_t': E.d(1), 'E_pp': E.d(0).d(0), 'E_ps': zero, 'E_pt': E.d(0).d(1),
          'E_ss': zero, 'E_st': zero, 'E_tt': E.d(1).d(1),
          'F': F, 'F_p': F.d(0), 'F_s': zero, 'F_t': F.d(1), 'F_pp': F.d(0).d(0), 'F_ps': zero, 'F_pt': F.d(0).d(1),
          'F_ss': zero, 'F_st': zero, 'F_tt': F.d(1).d(1),
          'b': b, 'b_p': b.d(0), 'b_t': b.d(1), 'b_pp': b.d(0).d(0), 'b_pt': b.d(0).d(1), 'b_tt': b.d(1).d(1),
          'w': w, 'w_p': w.d(0), 'C': C, 'C_p': C.d(0), 'C_pp': C.d(0).d(0), 'P': Pser, 'P_p': Pser.d(0)}
    return bg


if __name__ == '__main__':
    # check 1: reproduces P1's Solovev seed A (Psi = c1/8 R^4 + c2/2 Z^2 + c3 R^2 + c4 (R^4 - 4 R^2 Z^2) - Psi0)
    from seed import solovev_seed
    import pickle, sympy as sp
    c1, c2, c3, c4, f0, R0, Z0 = (Fraction(x) for x in ('13/10', '7/10', '-9/20', '11/100', '19/10', '21/20', '3/10'))
    s, Zs = sp.symbols('s Z')
    Phi = sp.Rational(c1) / 8 * s**2 + sp.Rational(c2) / 2 * Zs**2 + sp.Rational(c3) * s + sp.Rational(c4) * (s**2 - 4 * s * Zs**2)
    a = sp.Symbol('a')
    s0 = sp.Rational(R0)**2
    fpoly = sp.Poly(sp.expand(Phi.subs({s: s0 + a, Zs: sp.Rational(Z0)}) - Phi.subs({s: s0, Zs: sp.Rational(Z0)})), a)
    gpoly = sp.Poly(sp.expand(sp.diff(Phi, Zs).subs({s: s0 + a, Zs: sp.Rational(Z0)})), a)
    fco = [str(fpoly.coeff_monomial(a**k)) for k in range(1, 3)]
    gco = [str(gpoly.coeff_monomial(a**k)) for k in range(0, 2)]
    n = 10
    bg = gs_seed(n, str(R0), str(Z0), fco, gco, [str(-c1)], [str(-c2)], str(f0))
    ref = solovev_seed(n, '13/10', '7/10', '-9/20', '11/100', '19/10', '21/20', '3/10', verbose=False)
    print('matches Solovev seed A:', all((bg[k] - ref[k]).is_zero() for k in ref))
    with open('swarm/P1/linop.pkl', 'rb') as fh:
        dat = pickle.load(fh)
    names = dat['syms']
    fn = sp.lambdify([sp.Symbol(nm) for nm in names], dat['num'], modules=[{}], cse=True)
    # check 2: random profiles and Cauchy data: Ricci numerators vanish
    rng = np.random.default_rng(1)
    r = lambda: int(rng.integers(1, P))
    bg = gs_seed(n, r(), r(), [r(), r(), r()], [r(), r(), r()], [r(), r(), r()], [r(), r(), r()], r() if False else 5)
    res = fn(*[bg[nm] for nm in names])
    print('random GS seed: Ricci numerators vanish to degree n-4:', [x.is_zero(n - 4) for x in res])
