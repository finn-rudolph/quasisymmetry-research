"""Identity return without a reversing mirror: paraboloidal members with N_f = 2 (zero transform by [a712a9f3]).

Lemma 2 (proof.md): a reversing mirror of (V, B) contains two level disks of Phi in its plane, and B is normal to the
plane there. Test: for a level value s take the points X_i(s) where the axis (i = 0) and several other lines cross
the level Phi = s, and
    defect(s) = max_i [ |Bhat_0 x Bhat_i| + |(X_i - X_0) . Bhat_0| / |X_i - X_0| ].
A mirror needs defect(s0) = 0 for some s0. The script prints min_s defect over one period of Phi, and the closure
max_i |X_i(s + period) - X_i(s)|.  Control: N_f = 1, delta = K'/2 (zero transform by reflection, [a712a9f3]).
Float64, DOP853 rtol 1e-12.  Usage: nomirror.py
"""
import numpy as np
from scipy.integrate import solve_ivp, quad
from web import Parab

NS = 6000


def cart_B(fld, u, v, z):
    Bu, Bv, Bz, _ = fld.contra(u, v, z)
    Xu = np.array([np.cosh(u) * np.cos(z), np.cosh(u) * np.sin(z), np.cosh(u) * np.sinh(v)])
    Xv = np.array([-np.cosh(v) * np.sin(z), -np.cosh(v) * np.cos(z), np.sinh(u) * np.cosh(v)])
    Xz = np.array([-np.sinh(u) * np.sin(z) - np.sinh(v) * np.cos(z), np.sinh(u) * np.cos(z) + np.sinh(v) * np.sin(z),
                   np.cos(2 * z) + 0 * u])
    return Bu * Xu + Bv * Xv + Bz * Xz


def rhs_phi(fld):
    def f(s, y):
        u, v, z = y
        b, e, A = fld.profiles(u, v, z)
        P, E, D = fld.geom(u, v, z)
        h = E / P
        num = b * b + e * e - 2.0 * h * b * e + A * A
        return [(b - h * e) / num, (e - h * b) / num, A / num]
    return f


def phi_rel(fld, p):
    """Phi(p) - Phi(axis point at zeta = 0), by the line integral of b du + e dv + A dzeta on a straight segment."""
    a = np.array([fld.u0, fld.v0, 0.0])
    d = np.array(p) - a

    def g(t):
        q = a + t * d
        b, e, A = fld.profiles(q[0], q[1], q[2])
        return b * d[0] + e * d[1] + A * d[2]
    return quad(g, 0.0, 1.0, epsabs=1e-13, epsrel=1e-13)[0]


def run(ratio, u0, v0, delta, N, offs):
    fld = Parab(ratio, u0, v0, delta, N)
    per = fld.dPhi_turn
    starts = [(u0, v0, 0.0)] + [(u0 + du / fld.kappa, v0 + np.sqrt(fld.k) * dv / fld.kappa, 0.0) for du, dv in offs]
    s0 = [phi_rel(fld, p) for p in starts]
    sgrid = max(s0) + per * np.arange(NS + 1) / NS
    Xs, Bs, clos = [], [], []
    for p, si in zip(starts, s0):
        sol = solve_ivp(rhs_phi(fld), [si, sgrid[-1] + 1e-9], list(p), method='DOP853', rtol=1e-12, atol=1e-14,
                        t_eval=sgrid)
        if not sol.success or sol.y.shape[1] != sgrid.size:
            return fld, None
        u, v, z = sol.y
        X = fld.X(u, v, z)
        B = cart_B(fld, u, v, z)
        Xs.append(X)
        Bs.append(B / np.linalg.norm(B, axis=0))
        clos.append(np.linalg.norm(X[:, -1] - X[:, 0]))
    d = np.zeros(NS + 1)
    sig = []  # signed quantities that all vanish at a mirror level
    for i in range(1, len(starts)):
        dx = Xs[i] - Xs[0]
        cr = np.cross(Bs[0].T, Bs[i].T)
        g = np.sum(dx * Bs[0], axis=0) / np.linalg.norm(dx, axis=0)
        t1 = np.linalg.norm(cr, axis=1)
        d = np.maximum(d, t1 + np.abs(g))
        sig.append(g)
        sig.extend(cr.T)
    sig = np.array(sig)
    # refined: at every zero of the first signed quantity (linear interpolation) the largest of the others
    g1 = sig[0]
    jz = np.nonzero(g1[:-1] * g1[1:] < 0)[0]
    refined = np.inf
    for j in jz:
        lam = g1[j] / (g1[j] - g1[j + 1])
        refined = min(refined, np.abs(sig[:, j] + lam * (sig[:, j + 1] - sig[:, j])).max())
    d = np.append(d, refined)  # last entry: refined value (inf if the first quantity has no zero)
    # on-axis profile evenness: min over centres c of max_s |F(c+s) - F(c-s)| / range(F)
    u, v, z = solve_ivp(rhs_phi(fld), [s0[0], sgrid[-1] + 1e-9], list(starts[0]), method='DOP853', rtol=1e-12,
                        atol=1e-14, t_eval=sgrid).y
    Fa = fld.F(u, v, z)[:-1]
    rngF = np.ptp(Fa)
    ev = min(np.abs(np.roll(Fa, -c) - np.roll(Fa[::-1], c + 1)).max() for c in range(0, NS, 4)) / rngF if rngF > 0 else 0.0
    return fld, (max(clos[1:]), clos[0], d[:-1].min(), d[-1], len(jz), ev, rngF / Fa.mean())


if __name__ == '__main__':
    offs = [(0.25, 0.0), (0.0, 0.25), (-0.2, 0.15), (0.15, -0.2)]
    print("columns: N_f, v0, delta/K', closure off axis, closure axis, min_s defect (sampled), refined defect at the "
          "zeros of the first signed quantity, number of such zeros, axis evenness defect (centres on a grid of 4 "
          "samples), range(F_axis)/mean")
    ratio, u0 = 2.5, 1.0
    Kp = Parab(ratio, u0).Kp
    cases = [(1, 0.0, 0.5), (1, 0.15, 0.5), (1, 0.0, 0.3),
             (2, 0.0, 0.0), (2, 0.0, 0.13), (2, 0.0, 0.25), (2, 0.0, 0.37), (2, 0.0, 0.5), (2, 0.0, 0.75), (2, 0.0, 1.0),
             (2, 0.15, 0.0), (2, 0.15, 0.13), (2, 0.15, 0.25), (2, 0.15, 0.37), (2, 0.15, 0.5), (2, 0.15, 1.0)]
    for N, v0, dk in cases:
        fld, r = run(ratio, u0, v0, dk * Kp, N, offs)
        if r is None:
            print(f"  N_f={N} v0={v0} delta/K'={dk}: integration failed")
            continue
        print(f"  {N}  {v0:5.2f}  {dk:5.2f}   {r[0]:.2e}  {r[1]:.2e}   {r[2]:.3e}  {r[3]:.3e}  {r[4]:3d}   {r[5]:.3e}  {r[6]:.3e}")
