"""Exact (mod p) Taylor jets, in adapted coordinates (psi, s, t), of a Solov'ev-type axisymmetric equilibrium.

Psi(R,Z) = c1/8 R^4 + c2/2 Z^2 + c3 R^2 + c4 (R^4 - 4 R^2 Z^2)   (Delta* Psi = c1 R^2 + c2)
B = grad Psi x grad phi + Fpol grad phi,  Fpol^2 = f0^2 - 2 c2 (Psi - Psi0)
u = k0 (-y, x, 0) (Killing),  psi = k0 (Psi - Psi0),  B x u = -grad psi,  x(psi, s, t) = Rot_z(k0 s) X(psi, t),
X_t = B(X), X(psi, 0) = (R0 + rho(psi), 0, Z0).
Returns series in (psi, t) for E = |grad psi|^2, F = grad psi . grad s, b = |B|^2, w = x_psi . x_t,
C = u . B, P = w_t - b_psi (= p'(psi) for this label) and all jets needed by the linearised operator.
"""
from fractions import Fraction
from serp import Ser, P, inv_mod


def q(x):
    """Fraction/int/str -> residue mod p."""
    fr = Fraction(x)
    return fr.numerator % P * inv_mod(fr.denominator) % P


def solovev_seed(n, c1, c2, c3, c4, f0, R0, Z0, k0=1, verbose=True):
    c1, c2, c3, c4, f0, R0, Z0, k0 = (q(v) for v in (c1, c2, c3, c4, f0, R0, Z0, k0))
    psi, t = Ser.var(0, n), Ser.var(1, n)
    one = Ser.const(1, n)
    i8, i2, i4 = inv_mod(8), inv_mod(2), inv_mod(4)

    def Psi_of(sig, Z):
        return sig * sig * (c1 * i8 % P) + Z * Z * (c2 * i2 % P) + sig * c3 + (sig * sig - sig * Z * Z * 4) * c4

    def dPsi(sig, Z):
        Psig = sig * (c1 * i4 % P) + one * c3 + (sig * 2 - Z * Z * 4) * c4
        PZ = Z * c2 - sig * Z * (8 * c4 % P)
        return Psig, PZ

    Psi0 = int(Psi_of(one * (R0 * R0 % P), one * Z0).a[0, 0])
    # reversion: psi = k0 (Psi(R0 + rho, Z0) - Psi0)  ->  rho(psi)
    rho = Ser.const(0, n)
    R0s, Z0s = one * R0, one * Z0
    # linear coefficient a1 = k0 dPsi/dR = k0 * 2 R0 Psi_sigma
    a1 = k0 * 2 * R0 % P * int(dPsi(R0s * R0s, Z0s)[0].a[0, 0]) % P
    a1inv = inv_mod(a1)
    for _ in range(n + 2):
        Rr = R0s + rho
        full = (Psi_of(Rr * Rr, Z0s) - Psi0) * k0
        rho = rho + (psi - full) * a1inv
    Rr = R0s + rho
    assert ((Psi_of(Rr * Rr, Z0s) - Psi0) * k0 - psi).is_zero(), 'reversion failed'
    gamma = [Rr, Ser.const(0, n), Z0s]

    def Bfield(X):
        sig = X[0] * X[0] + X[1] * X[1]
        isig = sig.inv()
        Psig, PZ = dPsi(sig, X[2])
        if c2 == 0:
            Fp = one * f0
        else:
            Fp = (one * (f0 * f0 % P) - (Psi_of(sig, X[2]) - Psi0) * (2 * c2 % P)).sqrt(f0)
        return [-(PZ * X[0] + Fp * X[1]) * isig, (Fp * X[0] - PZ * X[1]) * isig, Psig * 2]

    X = list(gamma)
    for _ in range(n + 1):
        Bx = Bfield(X)
        X = [gamma[i] + Bx[i].integ(1) for i in range(3)]
    Bx = Bfield(X)
    assert all((X[i].d(1) - Bx[i]).is_zero(n - 1) for i in range(3)), 'flow failed'

    Xp = [X[i].d(0) for i in range(3)]
    Xt = [X[i].d(1) for i in range(3)]
    u = [-(X[1] * k0), X[0] * k0, Ser.const(0, n)]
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
    bg = {
        'E': E, 'E_p': E.d(0), 'E_s': zero, 'E_t': E.d(1), 'E_pp': E.d(0).d(0), 'E_ps': zero, 'E_pt': E.d(0).d(1),
        'E_ss': zero, 'E_st': zero, 'E_tt': E.d(1).d(1),
        'F': F, 'F_p': F.d(0), 'F_s': zero, 'F_t': F.d(1), 'F_pp': F.d(0).d(0), 'F_ps': zero, 'F_pt': F.d(0).d(1),
        'F_ss': zero, 'F_st': zero, 'F_tt': F.d(1).d(1),
        'b': b, 'b_p': b.d(0), 'b_t': b.d(1), 'b_pp': b.d(0).d(0), 'b_pt': b.d(0).d(1), 'b_tt': b.d(1).d(1),
        'w': w, 'w_p': w.d(0),
        'C': C, 'C_p': C.d(0), 'C_pp': C.d(0).d(0),
        'P': Pser, 'P_p': Pser.d(0),
    }
    if verbose:
        print('seed: E0=%d F0=%d b0=%d C0=%d P0=%d (mod p); b_t(0)=%d, E_t(0)=%d' % (
            E.a[0, 0], F.a[0, 0], b.a[0, 0], C.a[0, 0], Pser.a[0, 0], b.a[0, 1], E.a[0, 1]))
    return bg


if __name__ == '__main__':
    import pickle
    import sympy as sp
    n = 10
    bg = solovev_seed(n, '13/10', '7/10', '-9/20', '11/100', '19/10', '21/20', '3/10')
    with open('swarm/P1/linop.pkl', 'rb') as fh:
        dat = pickle.load(fh)
    names = dat['syms']
    f = sp.lambdify([sp.Symbol(nm) for nm in names], dat['num'], modules=[{}], cse=True)
    res = f(*[bg[nm] for nm in names])
    for lab, r in zip(['pp', 'ps', 'pt', 'ss', 'st', 'tt'], res):
        print('Ricci numerator', lab, 'vanishes to degree n-4:', r.is_zero(n - 4))
