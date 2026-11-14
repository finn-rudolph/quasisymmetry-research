"""Pitch direction of symmetric jets at an axisymmetric one: equilibria symmetric under the screw field
xi_c = (-y, x, c), at c = eps (dual number, eps^2 = 0).  B = grad psi x h + I(psi) h, h = xi/|xi|^2, psi = Phi(sigma, chi),
sigma = x^2 + y^2, chi = Z - c*phi.  Helical GS (c^2 = 0):  Phi_chichi = -4 sigma Phi_ss - sigma p'(Phi) - FF'(Phi)
- kappa c F(Phi)/sigma, kappa = +-2 (the sign is selected by the equilibrium check: p' must not depend on t).
Same Cauchy data / profiles / base point conventions as L3's gs_seed.  Returns the dual jets (value = gs_seed,
eps-part = d/dc at c = 0)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "P1"))
import numpy as np
from serp import Ser, P, inv_mod
from dser import DSer
from dgs import q, dq, dconst, poly_in, compose, _c


def hel_phi(n, s0, fco, gco, pco, qco, f0q, kappa, c=(0, 1)):
    a = DSer.lift(Ser.var(0, n)); z = DSer.lift(Ser.var(1, n))
    sig = a + s0
    eps = dconst(c, n)
    xi2 = sig + eps * eps
    ixi2 = xi2.inv()
    f = poly_in(fco, a, n, start=1)
    g = poly_in(gco, a, n)

    def Fof(Ph):
        I = DSer.const(0, n)
        for k in reversed(range(len(qco))):
            I = I * Ph + DSer.const(q(qco[k]) * inv_mod(k + 1) % P, n)
        return (DSer.const(f0q * f0q % P, n) + I * Ph * 2).sqrt(f0q)
    Phi = f + g * z

    def rhs(Phi):
        return -(sig * ((sig * Phi.d(0) * 4 * ixi2).d(0) + poly_in(qco, Phi, n) * ixi2 + poly_in(pco, Phi, n)
                        + eps * Fof(Phi) * ixi2 * ixi2 * kappa))
    for _ in range(n // 2 + 3):
        Phi = f + g * z + rhs(Phi).integ(1).integ(1)
    assert (Phi.d(1).d(1) - rhs(Phi)).is_zero(n - 2), 'helical GS recursion failed'
    return Phi, Fof


def atan_ser(w, n):
    out = DSer.const(0, n); wk = w; w2 = w * w
    for k in range(n + 1):
        out = out + wk * (inv_mod(2 * k + 1) * (-1 if k % 2 else 1) % P)
        wk = wk * w2
    return out


def dhel_seed(n, R0, Z0, fco, gco, pco, qco, f0, kappa=-2, c=(0, 1)):
    R0q, Z0q, f0q = q(R0), q(Z0), q(f0)
    s0 = R0q * R0q % P
    Phi, Fof2 = hel_phi(n + 2, DSer.const(s0, n + 2), fco, gco, pco, qco, f0q, kappa, c)
    Phi_a, Phi_z = Phi.d(0), Phi.d(1)
    psi = DSer.lift(Ser.var(0, n))
    eps = dconst(c, n)

    def Fp_of(Ph):
        I = DSer.const(0, n)
        for k in reversed(range(len(qco))):
            I = I * Ph + DSer.const(q(qco[k]) * inv_mod(k + 1) % P, n)
        return (DSer.const(f0q * f0q % P, n) + I * Ph * 2).sqrt(f0q)
    a1 = 2 * R0q * q(fco[0]) % P
    a1inv = inv_mod(a1)
    rho = DSer.const(0, n)
    for _ in range(n + 3):
        A = rho * (2 * R0q) + rho * rho
        rho = rho + (psi - poly_in(fco, A, n, start=1)) * a1inv
    gamma = [DSer.const(R0q, n) + rho, DSer.const(0, n), DSer.const(Z0q, n)]

    def Bfield(X):
        sig = X[0] * X[0] + X[1] * X[1]
        isig = sig.inv()
        ixi2 = (sig + eps * eps).inv()
        A = sig - s0
        phi = atan_ser(X[1] * X[0].inv(), n)
        Zs = X[2] - Z0q - eps * phi                      # chi - Z0
        Pa = compose(Phi_a, A, Zs); Pz = compose(Phi_z, A, Zs)
        Fp = Fp_of(compose(Phi, A, Zs))
        # grad psi = Pa * grad(sigma) + Pz * grad(chi), grad chi = (0,0,1) - eps*(-y, x, 0)/sigma
        gp = [Pa * X[0] * 2 + Pz * eps * X[1] * isig, Pa * X[1] * 2 - Pz * eps * X[0] * isig, Pz]
        h = [-(X[1] * ixi2), X[0] * ixi2, eps * ixi2]
        cr = [gp[1] * h[2] - gp[2] * h[1], gp[2] * h[0] - gp[0] * h[2], gp[0] * h[1] - gp[1] * h[0]]
        return [cr[i] + Fp * h[i] for i in range(3)]
    X = list(gamma)
    for _ in range(n + 2):
        Bx = Bfield(X)
        X = [gamma[i] + Bx[i].integ(1) for i in range(3)]
    Bx = Bfield(X)
    assert all((X[i].d(1) - Bx[i]).is_zero(n - 1) for i in range(3)), 'flow failed'
    Xp = [X[i].d(0) for i in range(3)]
    Xt = [X[i].d(1) for i in range(3)]
    u = [-X[1], X[0], eps]
    dot = lambda a, b: a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
    gpp, gps, gpt = dot(Xp, Xp), dot(Xp, u), dot(Xp, Xt)
    gss, gst, gtt = dot(u, u), dot(u, Xt), dot(Xt, Xt)
    det = (gpp * (gss * gtt - gst * gst) - gps * (gps * gtt - gst * gpt) + gpt * (gps * gst - gss * gpt))
    ok_det = (det - 1).is_zero(n - 1)
    E = gss * gtt - gst * gst
    F = -(gps * gtt - gpt * gst)
    b, C, w = gtt, gst, gpt
    Pser = w.d(1) - b.d(0)
    ok = ok_det and C.d(1).is_zero(n - 2) and Pser.d(1).is_zero(n - 3)
    return {'E': E, 'F': F, 'b': b, 'C': C, 'w': w, 'P': Pser}, ok


if __name__ == '__main__':
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'L3'))
    from gs_seed import gs_seed
    rng = np.random.default_rng(3); r = lambda: int(rng.integers(1, P))
    par = [r(), r(), [r() for _ in range(6)], [r() for _ in range(6)], [r() for _ in range(4)], [r() for _ in range(4)], r()]
    n = 8
    ref = gs_seed(n, *par)
    for kappa, c in ((2, (0, 1)), (-2, (0, 1)), (-2, (r(), 0)), (-2, (r(), 1)), (2, (r(), 0))):
        out, ok = dhel_seed(n, *par, kappa, c)
        same = all((out[k].val() - ref[k]).is_zero(n - 3) for k in out)
        nz = any(np.any(out[k].b) for k in out)
        if c[0]:
            same = 'n/a (finite pitch)'
        print(f'kappa {kappa}, c {c[0] != 0}: equilibrium checks (det g = 1, C, p\' t-independent incl. eps-part): {ok}; '
              f'value = gs_seed: {same}; nonzero pitch derivative: {nz}')
