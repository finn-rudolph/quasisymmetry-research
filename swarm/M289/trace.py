"""A QA trace with irrational transform on a torus that is not of revolution (numerical).

Trace equations (T) of shear.md, G = 1, kappa = I/G:
    v = x_phi + iota x_theta,  Y = x_theta - kappa x_phi,
    E1 = v.Y = 0,     E2 = |v|^2 - (its phi-mean at fixed theta) = 0   (QA: |v|^2 = h(theta)).
Surface S_eps:  X(t,p) = ((R0 + r cos t) cos p, (R0 + r cos t) sin p, r sin t),  r = r0 (1 + eps cos(mf t - nf p)).
Unknowns: the Boozer angles as a diffeomorphism t = theta + A(theta,phi), p = phi + C(theta,phi), and kappa.
Gauge: A has no phi-independent Fourier modes, C has zero mean (on each surface the QA traces form a family
with one free function of theta; the gauge picks one).
Fourier-Galerkin unknowns, collocation residual on a grid, Gauss-Newton with complex-step Jacobian.

Output: residuals on the solve grid and on a finer grid, spectral decay, |B| profile, and the two means
a1 = <1/|grad psi|^2>, a2 = <tau_g/|grad psi|^2> of the shear identity (S1): for a field with J = lambda B
having this trace,  iota'(psi) = (G + iota I)(lambda a1 - 2 a2).

Usage: swarm/sw run M289 swarm/M289/trace.py [eps] [Nn] [M1 M2 ...]
"""
import os
import sys
import numpy as np
import scipy.linalg

R0, r0 = 1.0, 0.3
mf, nf = 2, 1
iota = (np.sqrt(5.0) - 1) / 2


def mode_list(M, exclude_n0, Nn=None):
    Nn = M if Nn is None else Nn
    L = []
    for m in range(0, M + 1):
        for n in range(-Nn, Nn + 1):
            if m == 0 and n <= 0:
                continue
            if exclude_n0 and n == 0:
                continue
            L.append((m, n))
    return np.array(L)


class Basis:
    def __init__(self, modes, th, ph):
        m = modes[:, 0][None, :]
        n = modes[:, 1][None, :]
        arg = th.ravel()[:, None] * m + ph.ravel()[:, None] * n
        c, s = np.cos(arg), np.sin(arg)
        self.f = np.hstack([c, s])
        self.ft = np.hstack([-m * s, m * c])
        self.fp = np.hstack([-n * s, n * c])
        self.n = self.f.shape[1]


def surf(t, p, eps):
    arg = mf * t - nf * p
    r = r0 * (1 + eps * np.cos(arg))
    rt = -r0 * eps * mf * np.sin(arg)
    rp = r0 * eps * nf * np.sin(arg)
    rho = R0 + r * np.cos(t)
    rho_t = rt * np.cos(t) - r * np.sin(t)
    rho_p = rp * np.cos(t)
    cp, sp = np.cos(p), np.sin(p)
    X = np.stack([rho * cp, rho * sp, r * np.sin(t)])
    Xt = np.stack([rho_t * cp, rho_t * sp, rt * np.sin(t) + r * np.cos(t)])
    Xp = np.stack([rho_p * cp - rho * sp, rho_p * sp + rho * cp, rp * np.sin(t)])
    return X, Xt, Xp


def fields(A, At, Ap, C, Ct, Cp, th, ph, eps):
    X, Xt, Xp = surf(th + A, ph + C, eps)
    xt = Xt * (1 + At) + Xp * Ct
    xp = Xt * Ap + Xp * (1 + Cp)
    return X, xt, xp


def resid(A, At, Ap, C, Ct, Cp, kappa, th, ph, eps, shape):
    X, xt, xp = fields(A, At, Ap, C, Ct, Cp, th, ph, eps)
    v = xp + iota * xt
    Y = xt - kappa * xp
    E1 = np.sum(v * Y, axis=0)
    v2 = np.sum(v * v, axis=0).reshape(shape)
    E2 = (v2 - v2.mean(axis=1, keepdims=True)).ravel()
    return np.concatenate([E1, E2]) / r0**2


def grid(N, Np=None):
    Np = N if Np is None else Np
    a = 2 * np.pi * np.arange(N) / N
    b = 2 * np.pi * np.arange(Np) / Np
    th, ph = np.meshgrid(a, b, indexing='ij')
    return th.ravel(), ph.ravel(), (N, Np)


def unpack(u, bA, bC):
    a, c, kappa = u[:bA.n], u[bA.n:bA.n + bC.n], u[-1]
    return (bA.f @ a, bA.ft @ a, bA.fp @ a, bC.f @ c, bC.ft @ c, bC.fp @ c, kappa)


def solve(eps, M, u0=None, modes0=None, verbose=True, Nn=None):
    Nn = M if Nn is None else Nn
    th, ph, shape = grid(4 * M, 4 * Nn)
    mA, mC = mode_list(M, True, Nn), mode_list(M, False, Nn)
    bA, bC = Basis(mA, th, ph), Basis(mC, th, ph)
    nu = bA.n + bC.n + 1
    u = np.zeros(nu)
    u[-1] = iota * r0**2 / R0**2
    if u0 is not None:
        # embed a coarser solution
        mA0, mC0, uu = modes0[0], modes0[1], u0

        def embed(mnew, mold, cold):
            out = np.zeros(2 * len(mnew))
            idx = {tuple(k): i for i, k in enumerate(map(tuple, mnew))}
            for j, k in enumerate(map(tuple, mold)):
                out[idx[k]] = cold[j]
                out[len(mnew) + idx[k]] = cold[len(mold) + j]
            return out
        u[:bA.n] = embed(mA, mA0, uu[:2 * len(mA0)])
        u[bA.n:bA.n + bC.n] = embed(mC, mC0, uu[2 * len(mA0):-1])
        u[-1] = uu[-1]
    h = 1e-30
    for it in range(30):
        A, At, Ap, C, Ct, Cp, kappa = unpack(u, bA, bC)
        R = resid(A, At, Ap, C, Ct, Cp, kappa, th, ph, eps, shape)
        nrm = np.abs(R).max()
        if verbose:
            print("  M=%d it %2d  max|res| = %.3e" % (M, it, nrm), flush=True)
        if nrm < 5e-13 or (it > 2 and nrm > 0.3 * last):
            break
        last = nrm
        J = np.empty((R.size, nu))
        for k in range(bA.n):
            J[:, k] = resid(A + 1j * h * bA.f[:, k], At + 1j * h * bA.ft[:, k], Ap + 1j * h * bA.fp[:, k],
                            C, Ct, Cp, kappa, th, ph, eps, shape).imag / h
        for k in range(bC.n):
            J[:, bA.n + k] = resid(A, At, Ap, C + 1j * h * bC.f[:, k], Ct + 1j * h * bC.ft[:, k],
                                   Cp + 1j * h * bC.fp[:, k], kappa, th, ph, eps, shape).imag / h
        J[:, -1] = resid(A, At, Ap, C, Ct, Cp, kappa + 1j * h, th, ph, eps, shape).imag / h
        du, _, rank, _ = scipy.linalg.lstsq(J, -R, lapack_driver='gelsy', overwrite_a=True, check_finite=False)
        if verbose and it == 0:
            print("  unknowns %d, residuals %d, rank %d" % (nu, R.size, rank), flush=True)
        u = u + du
    return u, (mA, mC), nrm


def diagnostics(u, modes, eps, Nf, Npf=None):
    mA, mC = modes
    th, ph, shape = grid(Nf, Npf)
    bA, bC = Basis(mA, th, ph), Basis(mC, th, ph)
    A, At, Ap, C, Ct, Cp, kappa = unpack(u, bA, bC)
    R = resid(A, At, Ap, C, Ct, Cp, kappa, th, ph, eps, shape)
    X, xt, xp = fields(A, At, Ap, C, Ct, Cp, th, ph, eps)
    v = xp + iota * xt
    Y = xt - kappa * xp
    v2 = np.sum(v * v, axis=0)
    GI = 1 + iota * kappa
    sqrtg = v2 / GI
    Bmod = GI / np.sqrt(v2)
    nvec = np.cross(xt, xp, axis=0)
    area = np.sqrt(np.sum(nvec**2, axis=0))
    nvec = nvec / area
    gpsi = area / sqrtg
    # second derivatives: d_v Y by FFT differentiation on the grid
    kt, kp = np.meshgrid(np.fft.fftfreq(shape[0], 1.0 / shape[0]), np.fft.fftfreq(shape[1], 1.0 / shape[1]),
                         indexing='ij')
    dvY = np.empty_like(Y)
    for i in range(3):
        F = np.fft.fft2(Y[i].reshape(shape))
        dvY[i] = np.real(np.fft.ifft2(1j * (kp + iota * kt) * F)).ravel()
    Ynorm = np.sqrt(np.sum(Y * Y, axis=0))
    tau_g = -np.sum(nvec * dvY, axis=0) / (np.sqrt(v2) * Ynorm)
    a1 = np.mean(1 / gpsi**2)
    a2 = np.mean(tau_g / gpsi**2)
    # consistency: |Y| = sqrt(g) |B| |grad psi|
    cons = np.abs(Ynorm - sqrtg * Bmod * gpsi).max()
    Bg = Bmod.reshape(shape)
    return dict(res=np.abs(R).max(), kappa=kappa, GI=GI, a1=a1, a2=a2, cons=cons,
                Bmin=Bg.min(), Bmax=Bg.max(), Bphi=np.abs(Bg - Bg.mean(axis=1, keepdims=True)).max(),
                gpsi=(gpsi.min(), gpsi.max()), A=np.abs(A).max(), C=np.abs(C).max(),
                jac=(1 + At) * (1 + Cp) - Ap * Ct)


def spectrum(u, modes):
    mA, mC = modes
    nA, nC = len(mA), len(mC)
    a = np.hypot(u[:nA], u[nA:2 * nA])
    c = np.hypot(u[2 * nA:2 * nA + nC], u[2 * nA + nC:2 * nA + 2 * nC])
    out = []
    M = mC[:, 0].max()
    for d in range(1, M + 1):
        sa = a[np.maximum(np.abs(mA[:, 0]), np.abs(mA[:, 1])) == d]
        sc = c[np.maximum(np.abs(mC[:, 0]), np.abs(mC[:, 1])) == d]
        out.append((d, sa.max() if sa.size else 0.0, sc.max()))
    return out


def nonaxisym(u, modes):
    """largest Fourier amplitude with n != 0 in C (A has only such modes)"""
    mA, mC = modes
    nA, nC = len(mA), len(mC)
    c = np.hypot(u[2 * nA:2 * nA + nC], u[2 * nA + nC:2 * nA + 2 * nC])
    return c[mC[:, 1] != 0].max() if (mC[:, 1] != 0).any() else 0.0


def main():
    eps = float(sys.argv[1]) if len(sys.argv) > 1 else 0.002
    Nn = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    init = [a[5:] for a in sys.argv[3:] if a.startswith("init=")]
    Ms = [int(a) for a in sys.argv[3:] if not a.startswith("init=")] or [16, 24, 32]
    print("QA trace on the torus r = r0(1 + eps cos(%d t - %d p)), R0 = %g, r0 = %g, eps = %g, iota = %.15f" %
          (mf, nf, R0, r0, eps, iota))
    print("Fourier modes |m| <= M (poloidal), |n| <= %d (toroidal)" % Nn)
    u, modes, prev = None, None, None
    if init:
        z = np.load(init[0])
        u, modes = z['u'], (z['mA'], z['mC'])
        print("initial guess from %s (%d coefficients)" % (init[0], u.size))
    here = os.path.dirname(os.path.abspath(__file__))
    for M in Ms:
        u, modes, nrm = solve(eps, M, u, modes, Nn=Nn)
        os.makedirs(os.path.join(here, "out"), exist_ok=True)
        np.savez(os.path.join(here, "out", "trace_eps%g_M%d_N%d.npz" % (eps, M, Nn)), u=u, mA=modes[0], mC=modes[1],
                 eps=eps, iota=iota, R0=R0, r0=r0, mf=mf, nf=nf)
        Nf = min(8 * M, 288)
        Npf = min(8 * Nn, 48)
        d = diagnostics(u, modes, eps, Nf, Npf)
        print("M = %d: residual on the solve grid %.2e, on the grid %dx%d %.2e" % (M, nrm, Nf, Npf, d['res']))
        print("   kappa = I/G = %.12f, G + iota I = %.12f" % (d['kappa'], d['GI']))
        print("   |B| in [%.6f, %.6f], max phi-variation of |B| at fixed theta %.2e" % (d['Bmin'], d['Bmax'], d['Bphi']))
        print("   max|A| = %.4e, max|C| = %.4e, min Jacobian of the angle map %.4f" % (d['A'], d['C'], d['jac'].min()))
        print("   |grad psi| in [%.5f, %.5f], consistency |Y| - sqrt(g)|B||grad psi| %.1e" % (d['gpsi'] + (d['cons'],)))
        print("   a1 = <1/|grad psi|^2> = %.10f, a2 = <tau_g/|grad psi|^2> = %.10f, lambda_* = 2 a2/a1 = %.10f" %
              (d['a1'], d['a2'], 2 * d['a2'] / d['a1']))
        print("   vacuum-type value (lambda = 0): iota'(psi) = %.10f" % (-2 * d['GI'] * d['a2']))
        print("   largest non-axisymmetric coefficient of C: %.4e" % nonaxisym(u, modes))
        if prev is not None:
            print("   change from previous M: kappa %.2e, a1 %.2e, a2 %.2e" %
                  (d['kappa'] - prev['kappa'], d['a1'] - prev['a1'], d['a2'] - prev['a2']))
        prev = d
    mA, mC = modes
    nA, nC = len(mA), len(mC)
    a = np.hypot(u[:nA], u[nA:2 * nA])
    c = np.hypot(u[2 * nA:2 * nA + nC], u[2 * nA + nC:2 * nA + 2 * nC])
    print("largest coefficient of A and of C by toroidal number n (all m), and by poloidal number m (all n):")
    for n in range(0, Nn + 1):
        sa = a[np.abs(mA[:, 1]) == n]
        sc = c[np.abs(mC[:, 1]) == n]
        print("   |n| = %d  A %.3e  C %.3e" % (n, sa.max() if sa.size else 0.0, sc.max()))
    for m in range(0, mC[:, 0].max() + 1, 2):
        sa = a[mA[:, 0] == m]
        sc = c[mC[:, 0] == m]
        print("   m = %2d  A %.3e  C %.3e" % (m, sa.max() if sa.size else 0.0, sc.max()))
    ok = d['res'] < 1e-8 and d['Bphi'] < 1e-8 and d['jac'].min() > 0.2
    print("PASS" if ok else "FAIL (no converged trace at this resolution)")
    sys.exit(0 if ok else 3)


if __name__ == "__main__":
    main()
