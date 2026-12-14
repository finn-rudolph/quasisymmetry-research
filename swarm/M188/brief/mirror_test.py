"""M188 brief, first test: a mirror-reversed nonaxisymmetric vacuum field.

Field: B = grad Phi, Phi = phi + eps * Y_n(k R) cosh(k z) sin(n phi) / |Y_n(k R0)|  (harmonic: Y_n solves
Bessel's equation, cosh(kz)'' = k^2 cosh(kz)).  Phi is odd under the reflection y -> -y (phi -> -phi), so the
reflection reverses B.  Every line that crosses both half-planes phi = 0 and phi = pi closes after one turn
(identity return P = 1).

Measured (float64, scipy solve_ivp DOP853, rtol 1e-12):
 1. return error |P(a) - a| after one turn on sample points (expect roundoff);
 2. the period T(a) = closed-line integral of dl/|B| on the section phi = 0; search for an interior local minimum
    (the obstruction quoted in X141 result.md, "the magnetic time period is a submersion on the disk", holds near
    c grad(phi); this checks whether it persists for strong modulation);
 3. evenness of the strength profile F = |B|^2 in potential time about the mirror section, F(a,t) = F(a,-t).
Exit status 3 if a check could not be completed.
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import yv, yvp
from scipy.optimize import minimize

N_MODE = int(sys.argv[1]) if len(sys.argv) > 1 else 9
K = float(sys.argv[2]) if len(sys.argv) > 2 else 1.5
R0 = 1.0
NORM = abs(yv(N_MODE, K * R0))


def field(R, phi, z, eps):
    """Cylindrical components (B_R, B_phi, B_z) of grad Phi and Phi - phi."""
    y = yv(N_MODE, K * R) / NORM
    yp = K * yvp(N_MODE, K * R) / NORM
    ch, sh = np.cosh(K * z), np.sinh(K * z)
    s, c = np.sin(N_MODE * phi), np.cos(N_MODE * phi)
    BR = eps * yp * ch * s
    Bphi = (1.0 + eps * N_MODE * y * ch * c) / R
    Bz = eps * y * K * sh * s
    return BR, Bphi, Bz, eps * y * ch * s


def rhs(phi, u, eps):
    R, z, tau, pot = u
    BR, Bphi, Bz, _ = field(R, phi, z, eps)
    if Bphi <= 0:
        raise RuntimeError("B_phi <= 0 on the line")
    F = BR**2 + Bphi**2 + Bz**2
    return [R * BR / Bphi, R * Bz / Bphi, R / Bphi, R * F / Bphi]


def one_turn(R, z, eps, dense=False):
    sol = solve_ivp(rhs, (0.0, 2 * np.pi), [R, z, 0.0, 0.0], args=(eps,), method="DOP853",
                    rtol=1e-12, atol=1e-13, dense_output=dense)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol


def period(a, eps):
    return one_turn(a[0], a[1], eps).y[2, -1]


def main():
    out = []
    # amplitude: modulation delta = eps*n*Y_n(kR)/|Y_n(kR0)| at R0 = 1 equals eps*n
    for delta in (0.05, 0.3):
        eps = delta / N_MODE
        out.append(f"== n={N_MODE}, k={K}, modulation at R0=1: delta={delta}")
        # 1. identity return
        errs = []
        for R in np.linspace(0.93, 1.05, 4):
            for z in (-0.15, 0.0, 0.2):
                s = one_turn(R, z, eps)
                errs.append(np.hypot(s.y[0, -1] - R, s.y[1, -1] - z))
        out.append(f"   max |P(a)-a| over 12 points: {max(errs):.2e}")
        # 2. period along z = 0
        Rs = np.linspace(0.92, 1.06, 15)
        Ts = [period((R, 0.0), eps) for R in Rs]
        dT = np.diff(Ts)
        out.append("   T(R, 0): " + " ".join(f"{t:.6f}" for t in Ts))
        out.append(f"   sign changes of dT/dR on z=0: {int(np.sum(np.diff(np.sign(dT)) != 0))}")
        if np.all(dT > 0):
            out.append("   T increasing in R on this segment (no critical point here)")
            continue
        i0 = int(np.argmin(Ts))
        res = minimize(lambda a: period(a, eps), x0=[Rs[i0], 0.05], method="Nelder-Mead",
                       options=dict(xatol=1e-9, fatol=1e-13, maxiter=400))
        a0 = res.x
        T0 = res.fun
        h = 1e-3
        H = np.zeros((2, 2))
        for i in range(2):
            for j in range(2):
                e_i, e_j = np.eye(2)[i] * h, np.eye(2)[j] * h
                H[i, j] = (period(a0 + e_i + e_j, eps) - period(a0 + e_i - e_j, eps)
                           - period(a0 - e_i + e_j, eps) + period(a0 - e_i - e_j, eps)) / (4 * h * h)
        g = np.array([(period(a0 + np.eye(2)[i] * h, eps) - period(a0 - np.eye(2)[i] * h, eps)) / (2 * h)
                      for i in range(2)])
        ev = np.linalg.eigvalsh(H)
        out.append(f"   interior critical point of T at (R,z)=({a0[0]:.6f},{a0[1]:.2e}), T={T0:.9f}, "
                   f"|grad T|={np.linalg.norm(g):.1e}, Hessian eigenvalues {ev[0]:.4f}, {ev[1]:.4f}")
        # minimum and maximum of B_phi*R over the closed lines through a circle of radius 0.02 about a0
        lo = np.inf
        for th in np.linspace(0, 2 * np.pi, 9)[:-1]:
            s = one_turn(a0[0] + 0.02 * np.cos(th), a0[1] + 0.02 * np.sin(th), eps, dense=True)
            ph = np.linspace(0, 2 * np.pi, 400)
            Rr, zz = s.sol(ph)[0], s.sol(ph)[1]
            lo = min(lo, np.min([field(Rr[m], ph[m], zz[m], eps)[1] * Rr[m] for m in range(len(ph))]))
        out.append(f"   min R*B_phi on lines through a circle of radius 0.02 about it: {lo:.3f}")
        # 3. evenness of F in potential time about phi = 0 on one line
        s = one_turn(a0[0] + 0.02, a0[1], eps, dense=True)
        ph = np.linspace(0, 2 * np.pi, 2001)
        Y = s.sol(ph)
        pot = ph + np.array([field(Y[0, m], ph[m], Y[1, m], eps)[3] for m in range(len(ph))])
        Fv = np.array([sum(c**2 for c in field(Y[0, m], ph[m], Y[1, m], eps)[:3]) for m in range(len(ph))])
        Ptot = pot[-1] - pot[0]
        t = np.mod(pot - pot[0], Ptot)
        order = np.argsort(t)
        tt, FF = t[order], Fv[order]
        grid = np.linspace(0.05, Ptot - 0.05, 200)
        Fp = np.interp(grid, tt, FF)
        Fm = np.interp(np.mod(-grid, Ptot), tt, FF)
        out.append(f"   potential period {Ptot:.12f}; max |F(t)-F(-t)| / range F = "
                   f"{np.max(np.abs(Fp - Fm)) / (FF.max() - FF.min()):.1e} (interpolation level)")
    print("\n".join(out))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # unfinished, not a result
        print(f"UNFINISHED: {exc!r}")
        sys.exit(3)
