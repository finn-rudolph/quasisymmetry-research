"""Referee (numerical, float64): two explicit families of noncircular periodic solutions of the first equation alone
("I constant"), and whether their space curves can close.

(b) constant hyperbolic speed: p = q e^{i theta}, theta' = 2(c - q sin theta), u = (c - q sin theta)/beta, a_G = 0,
    a_F = -beta/2 (X59's constant-speed orbit; it satisfies the first equation identically). mu runs on a hyperbolic
    circle. kappa = sqrt(beta/(c - q sin theta)), tau = q sin theta.
(a) geodesic oscillation: m = c0 + r tanh t, u = r sech t, t'' = -sinh t/(2r); a_F = -a_G c0, a_G != 0.
    kappa^2 = cosh t / r, tau = t' sech t / 2.
For each, the Frenet frame is integrated over one period of (kappa, tau); the monodromy is a rigid motion with
rotation angle phi and axial drift d. The curve closes after n periods iff d = 0 and phi in 2 pi Z/n.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def monodromy_b(q, c, beta):
    def rhs(th, Y):
        T, N, B = Y[0:3], Y[3:6], Y[6:9]
        den = c - q * np.sin(th)
        ds = 1.0 / (2 * den)
        k = np.sqrt(beta / den)
        t = q * np.sin(th)
        return np.concatenate([ds * k * N, ds * (-k * T + t * B), ds * (-t * N), ds * T])
    Y0 = np.concatenate([np.eye(3).ravel(), np.zeros(3)])
    sol = solve_ivp(rhs, (0, 2 * np.pi), Y0, rtol=1e-12, atol=1e-13, method="DOP853")
    return motion(sol.y[:, -1])


def motion(Y):
    F = Y[0:9].reshape(3, 3)  # rows: T, N, B at the end, in the initial frame (initial frame = identity)
    d = Y[9:12]
    Rm = F.T  # columns are the new frame vectors
    ang = np.arccos(np.clip((np.trace(Rm) - 1) / 2, -1, 1))
    # axis oriented by the right-hand rule for the angle in (0, pi), so that the axial drift is continuous
    axis = np.array([Rm[2, 1] - Rm[1, 2], Rm[0, 2] - Rm[2, 0], Rm[1, 0] - Rm[0, 1]])
    axis /= np.linalg.norm(axis)
    return ang, float(d @ axis), np.linalg.norm(d)


def monodromy_a(r, E):
    """t'' = -sinh t/(2r), 4E = t'^2 + cosh t / r (needs 4Er > 1); one full period of t, from t = 0 upward."""
    v0 = np.sqrt(4 * E - 1 / r)

    def rhs(s, Y):
        t, tp = Y[12], Y[13]
        T, N, B = Y[0:3], Y[3:6], Y[6:9]
        k = np.sqrt(np.cosh(t) / r)
        ta = tp / np.cosh(t) / 2
        return np.concatenate([k * N, -k * T + ta * B, -ta * N, T, [tp, -np.sinh(t) / (2 * r)]])

    def up(s, Y):
        return Y[12]
    up.direction = 1
    Y0 = np.concatenate([np.eye(3).ravel(), np.zeros(3), [0.0, v0]])
    sol = solve_ivp(rhs, (0, 400), Y0, rtol=1e-12, atol=1e-13, method="DOP853", events=up, dense_output=True)
    per = [x for x in sol.t_events[0] if x > 1e-6][0]
    Y = sol.sol(per)
    return motion(Y[:12]), per


if __name__ == "__main__":
    print("(b) constant speed on a hyperbolic circle, q = 1, c = 2: drift along the screw axis vs beta")
    q, c = 1.0, 2.0
    betas = np.linspace(0.2, 20, 60)
    vals = [monodromy_b(q, c, b) for b in betas]
    for b, (ang, drift, dn) in list(zip(betas, vals))[::6]:
        print(f"  beta = {b:6.3f}: angle/2pi = {ang / (2 * np.pi):.6f}, axial drift = {drift:+.6e}, |d| = {dn:.4f}")
    sgn = [np.sign(v[1]) for v in vals]
    ch = [i for i in range(len(sgn) - 1) if sgn[i] != sgn[i + 1]]
    print("  sign changes of the axial drift at beta in", [(betas[i], betas[i + 1]) for i in ch])
    for i in ch[:2]:
        b0 = brentq(lambda b: monodromy_b(q, c, b)[1], betas[i], betas[i + 1], xtol=1e-12)
        ang, drift, dn = monodromy_b(q, c, b0)
        note = "spurious: at angle pi the axis is undefined" if abs(ang - np.pi) < 1e-4 else "closes iff rational"
        print(f"  zero drift at beta = {b0:.10f}: angle/2pi = {ang / (2 * np.pi):.8f} ({note})")
    # angle varies with c at zero drift: track it
    print("  angle at zero drift as c varies (q = 1; entries with angle/2pi = 0.5 are spurious, see above):")
    for c in (1.5, 2.0, 3.0, 5.0):
        bb = np.linspace(0.2, 40, 80)
        dv = [monodromy_b(q, c, b)[1] for b in bb]
        zs = [i for i in range(len(bb) - 1) if np.sign(dv[i]) != np.sign(dv[i + 1])]
        out = []
        for i in zs[:2]:
            b0 = brentq(lambda b: monodromy_b(q, c, b)[1], bb[i], bb[i + 1], xtol=1e-12)
            out.append((round(b0, 6), round(monodromy_b(q, c, b0)[0] / (2 * np.pi), 6)))
        print(f"    c = {c}: (beta, angle/2pi) at zero drift: {out}")
    print("(a) oscillation on a semicircular geodesic: drift vs energy, r = 1")
    for E in (0.3, 0.5, 1.0, 2.0, 4.0):
        (ang, drift, dn), per = monodromy_a(1.0, E)
        print(f"  E = {E}: period {per:.4f}, angle/2pi = {ang / (2 * np.pi):.6f}, axial drift = {drift:+.6e}")


def closure_check_b(q, c, beta, n):
    """Integrate n periods of family (b) and return the gap |gamma(nP) - gamma(0)| and frame error."""
    def rhs(th, Y):
        T, N, B = Y[0:3], Y[3:6], Y[6:9]
        den = c - q * np.sin(th)
        ds = 1.0 / (2 * den)
        k = np.sqrt(beta / den)
        t = q * np.sin(th)
        return np.concatenate([ds * k * N, ds * (-k * T + t * B), ds * (-t * N), ds * T])
    Y0 = np.concatenate([np.eye(3).ravel(), np.zeros(3)])
    sol = solve_ivp(rhs, (0, 2 * np.pi * n), Y0, rtol=1e-12, atol=1e-13, method="DOP853")
    Y = sol.y[:, -1]
    return np.linalg.norm(Y[9:12]), np.linalg.norm(Y[0:9] - np.eye(3).ravel())


def closure_check_a(r, E, n):
    (ang, drift, dn), per = monodromy_a(r, E)
    v0 = np.sqrt(4 * E - 1 / r)

    def rhs(s, Y):
        t, tp = Y[12], Y[13]
        T, N, B = Y[0:3], Y[3:6], Y[6:9]
        k = np.sqrt(np.cosh(t) / r)
        ta = tp / np.cosh(t) / 2
        return np.concatenate([k * N, -k * T + ta * B, -ta * N, T, [tp, -np.sinh(t) / (2 * r)]])
    Y0 = np.concatenate([np.eye(3).ravel(), np.zeros(3), [0.0, v0]])
    sol = solve_ivp(rhs, (0, n * per), Y0, rtol=1e-12, atol=1e-13, method="DOP853")
    Y = sol.y[:, -1]
    return np.linalg.norm(Y[9:12]), np.linalg.norm(Y[0:9] - np.eye(3).ravel())


if __name__ == "__main__":
    from scipy.optimize import fsolve
    print("closed examples:")
    # (a): angle 1/3 of a turn: closes after 3 periods
    E13 = brentq(lambda E: monodromy_a(1.0, E)[0][0] / (2 * np.pi) - 1 / 3, 0.5, 1.0, xtol=1e-13)
    gap, ferr = closure_check_a(1.0, E13, 3)
    print(f"  (a) r = 1, E = {E13:.12f}: after 3 periods gap = {gap:.2e}, frame error = {ferr:.2e}")
    # (b): zero axial drift away from angle pi (there the axis is undefined and the sign flips spuriously);
    # follow the branch through (c, beta) = (1.5, 6.35), (2.0, 30.95) and take angle 2/7: closes after 7 periods
    def beta_zero(c_):
        bb = np.geomspace(4.0, 60.0, 120)
        mv = [monodromy_b(1.0, c_, b) for b in bb]
        for i in range(len(bb) - 1):
            if np.sign(mv[i][1]) != np.sign(mv[i + 1][1]) and max(mv[i][0], mv[i + 1][0]) / (2 * np.pi) < 0.49:
                return brentq(lambda b: monodromy_b(1.0, c_, b)[1], bb[i], bb[i + 1], xtol=1e-14)
        return None

    def ang_at(c_):
        return monodromy_b(1.0, c_, beta_zero(c_))[0] / (2 * np.pi)
    for c_ in (1.5, 1.625, 1.75, 1.875, 2.0):
        bz = beta_zero(c_)
        print(f"    branch: c = {c_}, beta = {bz:.8f}, angle/2pi = {monodromy_b(1.0, c_, bz)[0] / (2 * np.pi):.8f}")
    cz = brentq(lambda c_: ang_at(c_) - 2 / 7, 1.5, 2.0, xtol=1e-13)
    bz = beta_zero(cz)
    ang, drift, _ = monodromy_b(1.0, cz, bz)
    gap, ferr = closure_check_b(1.0, cz, bz, 7)
    print(f"  (b) q = 1, c = {cz:.12f}, beta = {bz:.12f}: angle/2pi = {ang / (2 * np.pi):.12f}, "
          f"drift = {drift:.1e}; after 7 periods gap = {gap:.2e}, frame error = {ferr:.2e}")
    gap1, _ = closure_check_b(1.0, cz, bz, 1)
    print(f"      (after 1 period the gap is {gap1:.3f}: not closed before 7 periods)")


def sample_curve(rhs, Y0, x_end, npts):
    sol = solve_ivp(rhs, (0, x_end), Y0, rtol=1e-11, atol=1e-12, method="DOP853", dense_output=True)
    xs = np.linspace(0, x_end, npts, endpoint=False)
    pts = np.array([sol.sol(x)[9:12] for x in xs])
    return xs, pts


def min_nonlocal_distance(pts, arclen, exclude):
    from scipy.spatial.distance import cdist
    D = cdist(pts, pts)
    L = arclen[-1] + (arclen[-1] - arclen[-2])
    ds = np.abs(arclen[:, None] - arclen[None, :])
    ds = np.minimum(ds, L - ds)
    D[ds < exclude] = np.inf
    return D.min()


if __name__ == "__main__":
    print("embeddedness of the two closed examples (float64; min distance between points at")
    print("arclength distance > 0.5):")
    import sys as _s
    for NPTS in (2400, 7200):
      print("  sample points:", NPTS)
      r, E = 1.0, E13
      v0 = np.sqrt(4 * E - 1 / r)
      per = monodromy_a(r, E)[1]

      def rhs_a(s, Y):
          t, tp = Y[12], Y[13]
          T, N, B = Y[0:3], Y[3:6], Y[6:9]
          k = np.sqrt(np.cosh(t) / r)
          ta = tp / np.cosh(t) / 2
          return np.concatenate([k * N, -k * T + ta * B, -ta * N, T, [tp, -np.sinh(t) / (2 * r)]])
      xs, pts = sample_curve(rhs_a, np.concatenate([np.eye(3).ravel(), np.zeros(3), [0.0, v0]]), 3 * per, NPTS)
      print(f"  (a): length {3 * per:.4f}, min nonlocal distance {min_nonlocal_distance(pts, xs, 0.5):.4f}")
      q_, c_, b_ = 1.0, cz, bz

      def rhs_b(th, Y):
          T, N, B = Y[0:3], Y[3:6], Y[6:9]
          den = c_ - q_ * np.sin(th)
          ds = 1.0 / (2 * den)
          k = np.sqrt(b_ / den)
          t = q_ * np.sin(th)
          return np.concatenate([ds * k * N, ds * (-k * T + t * B), ds * (-t * N), ds * T])
      ths, pts = sample_curve(rhs_b, np.concatenate([np.eye(3).ravel(), np.zeros(3)]), 7 * 2 * np.pi, NPTS)
      # arclength along theta: s(theta) = int dtheta / (2 (c - q sin theta))
      from scipy.integrate import cumulative_trapezoid
      fine = np.linspace(0, 7 * 2 * np.pi, NPTS * 20 + 1)
      sfine = cumulative_trapezoid(1 / (2 * (c_ - q_ * np.sin(fine))), fine, initial=0)
      arcl = np.interp(ths, fine, sfine)
      print(f"  (b): length {sfine[-1]:.4f}, min nonlocal distance {min_nonlocal_distance(pts, arcl, 0.5):.4f}")
