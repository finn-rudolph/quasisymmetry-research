"""L3's gs_seed (general axisymmetric jets in adapted coordinates, mod p) over dual numbers: every parameter may
carry an eps-part, so the output jets are J + eps dJ with dJ the exact derivative along that parameter direction.
Parameters as in gs_seed: R0, Z0, fco, gco, pco, qco, f0; pass dual values as (value, dvalue) tuples."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
sys.path.insert(0, os.path.dirname(__file__))
from fractions import Fraction
import numpy as np
from serp import Ser, P, inv_mod
from dser import DSer


def q(x):
    if isinstance(x, (int, np.integer)):
        return int(x) % P
    fr = Fraction(x)
    return fr.numerator % P * inv_mod(fr.denominator) % P


def dq(x):
    """(value, derivative) of a parameter."""
    if isinstance(x, tuple):
        return q(x[0]), q(x[1])
    return q(x), 0


def dconst(x, n):
    v, dv = dq(x)
    return DSer.const(v, n, dv)


def poly_in(coefs, X, n, start=0):
    out = DSer.const(0, n)
    for k in reversed(range(len(coefs))):
        out = out * X + dconst(coefs[k], n)
    for _ in range(start):
        out = out * X
    return out


def gs_phi(n, s0, fco, gco, pco, qco):
    a = DSer.lift(Ser.var(0, n)); z = DSer.lift(Ser.var(1, n))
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
    n = A.n; m = c.n
    Zp = [DSer.const(1, n)]
    for _ in range(m):
        Zp.append(Zp[-1] * Zs)
    out = DSer.const(0, n)
    for i in reversed(range(m + 1)):
        inner = DSer.const(0, n)
        for j in range(m + 1 - i):
            if c.a[i, j] or c.b[i, j]:
                inner = inner + Zp[j] * DSer.const(int(c.a[i, j]), n, int(c.b[i, j]))
        out = out * A + inner
    return out


def dgs_seed(n, R0, Z0, fco, gco, pco, qco, f0):
    R0d, Z0d, f0d = dconst(R0, n), dconst(Z0, n), dconst(f0, n)
    s0 = R0d * R0d
    Phi = gs_phi(n + 2, _c(s0, n + 2), fco, gco, pco, qco)
    Phi_a, Phi_z = Phi.d(0), Phi.d(1)
    psi = DSer.lift(Ser.var(0, n)); t = DSer.lift(Ser.var(1, n))

    def Fp_of(Ph):
        I = DSer.const(0, n)
        for k in reversed(range(len(qco))):
            v, dv = dq(qco[k])
            I = I * Ph + DSer.const(v * inv_mod(k + 1) % P, n, dv * inv_mod(k + 1) % P)
        I = I * Ph
        return (f0d * f0d + I * 2).sqrt(dq(f0)[0])

    a1 = R0d * dconst(fco[0], n) * 2
    a1inv = a1.inv()
    rho = DSer.const(0, n)
    for _ in range(n + 3):
        A = rho * R0d * 2 + rho * rho
        full = poly_in(fco, A, n, start=1)
        rho = rho + (psi - full) * a1inv
    A = rho * R0d * 2 + rho * rho
    assert (poly_in(fco, A, n, start=1) - psi).is_zero(), 'reversion failed'
    gamma = [R0d + rho, DSer.const(0, n), Z0d]

    def Bfield(X):
        sig = X[0] * X[0] + X[1] * X[1]
        isig = sig.inv()
        A = sig - s0
        Zs = X[2] - Z0d
        Pa = compose(Phi_a, A, Zs)
        Pz = compose(Phi_z, A, Zs)
        Fp = Fp_of(compose(Phi, A, Zs))
        return [-(Pz * X[0] + Fp * X[1]) * isig, (Fp * X[0] - Pz * X[1]) * isig, Pa * 2]

    X = list(gamma)
    for _ in range(n + 2):
        Bx = Bfield(X)
        X = [gamma[i] + Bx[i].integ(1) for i in range(3)]
    Bx = Bfield(X)
    assert all((X[i].d(1) - Bx[i]).is_zero(n - 1) for i in range(3)), 'flow failed'
    Xp = [X[i].d(0) for i in range(3)]
    Xt = [X[i].d(1) for i in range(3)]
    u = [-X[1], X[0], DSer.const(0, n)]
    dot = lambda a, b: a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
    gpp, gps, gpt = dot(Xp, Xp), dot(Xp, u), dot(Xp, Xt)
    gss, gst, gtt = dot(u, u), dot(u, Xt), dot(Xt, Xt)
    det = (gpp * (gss * gtt - gst * gst) - gps * (gps * gtt - gst * gpt) + gpt * (gps * gst - gss * gpt))
    assert (det - 1).is_zero(n - 1), 'det g != 1'
    E = gss * gtt - gst * gst
    F = -(gps * gtt - gpt * gst)
    b, C, w = gtt, gst, gpt
    Pser = w.d(1) - b.d(0)
    return {'E': E, 'F': F, 'b': b, 'C': C, 'w': w, 'P': Pser}


def _c(x, n):
    """re-truncate a dual constant to series order n."""
    return DSer.const(int(x.a[0, 0]), n, int(x.b[0, 0]))


def full_bg(base, n):
    """P1's bg dict (all jet symbols) from E, F, b, w, C, P (DSer or Ser), s-independent."""
    E, F, b, w, C, Pp = (base[k] for k in ('E', 'F', 'b', 'w', 'C', 'P'))
    z = DSer.const(0, n) if isinstance(E, DSer) else Ser.const(0, n)
    return {'E': E, 'E_p': E.d(0), 'E_s': z, 'E_t': E.d(1), 'E_pp': E.d(0).d(0), 'E_ps': z, 'E_pt': E.d(0).d(1),
            'E_ss': z, 'E_st': z, 'E_tt': E.d(1).d(1),
            'F': F, 'F_p': F.d(0), 'F_s': z, 'F_t': F.d(1), 'F_pp': F.d(0).d(0), 'F_ps': z, 'F_pt': F.d(0).d(1),
            'F_ss': z, 'F_st': z, 'F_tt': F.d(1).d(1),
            'b': b, 'b_p': b.d(0), 'b_t': b.d(1), 'b_pp': b.d(0).d(0), 'b_pt': b.d(0).d(1), 'b_tt': b.d(1).d(1),
            'w': w, 'w_p': w.d(0), 'C': C, 'C_p': C.d(0), 'C_pp': C.d(0).d(0), 'P': Pp, 'P_p': Pp.d(0)}


if __name__ == '__main__':
    # check against L3's gs_seed (value part) and against a finite-difference-free identity: derivative wrt a
    # Cauchy datum by polynomial interpolation in that datum
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'L3'))
    from gs_seed import gs_seed
    rng = np.random.default_rng(2)
    r = lambda: int(rng.integers(1, P))
    par = [r(), r(), [r(), r(), r(), r()], [r(), r(), r(), r()], [r(), r(), r()], [r(), r(), r()], r()]
    n = 7
    ref = gs_seed(n, *par)
    dpar = [list(x) if isinstance(x, list) else x for x in par]
    dpar[3][2] = (par[3][2], 1)
    out = dgs_seed(n, *dpar)
    print('value part = gs_seed:', all((out[k].val() - ref[k]).is_zero(n - 2) for k in out))
    # interpolation derivative in gco[2]: values at gco[2] + j, j = 0..D
    D = 10
    vals = []
    for j in range(D + 1):
        pp = [list(x) if isinstance(x, list) else x for x in par]; pp[3][2] = (par[3][2] + j) % P
        vals.append(gs_seed(n, *pp))
    # derivative at j=0 by Lagrange: sum_j L_j'(0) f(j)
    xs = list(range(D + 1))
    def lag_d0(j):
        # derivative at 0 of prod_{k!=j} (x - k)/(j - k)
        den = 1
        for k in xs:
            if k != j: den = den * (j - k) % P
        # derivative of numerator at 0
        others = [k for k in xs if k != j]
        s = 0
        for m in others:
            prod = 1
            for k in others:
                if k != m: prod = prod * (-k) % P
            s = (s + prod) % P
        return s * inv_mod(den) % P
    ok = True
    for key in ('E', 'F', 'b', 'w'):
        dnum = sum(lag_d0(j) * vals[j][key].a for j in xs) % P
        ok &= bool(Ser((dnum - out[key].b) % P, n).is_zero(n - 2))
    print('eps-part = interpolated derivative (deg <= 10):', ok)
