"""M45: monodromy of the regular one-torus system for a Solov'ev equilibrium WITHOUT up-down symmetry.

psi = (R^2 - 1)^2 + c R^2 z^2 + d z   (Delta* psi = (8 + 2c) R^2 for every d: an exact equilibrium with F = 1;
d != 0 breaks the reflection z -> -z, so Lemma 3 of theorem.md does not apply).  The flux curve through
(R0, z_axis) is followed by integrating the field line; the monodromy is the fundamental matrix over one poloidal
period (float64, DOP853).

Questions: is the spectrum still symmetric under lambda -> 1/conj(lambda) (|det M| = 1)?  Does det(M - 1) still vanish
on isolated tori?

Usage:  swarm/sw run M45 swarm/M45/general_mono.py one  <k> <d> <R0> [c]
        swarm/sw run M45 swarm/M45/general_mono.py scan <k> <d> <R0a> <R0b> <n> [c]
        swarm/sw run M45 swarm/M45/general_mono.py min  <k> <d> <R0a> <R0b> [c]     (minimise smin(M - 1) on a bracket)
"""
import sys
import numpy as np
import sympy as sp
from multiprocessing import Pool
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar, brentq

sys.path.insert(0, 'swarm/M45')
import regular as rg                    # noqa: E402
from onetorus import R, z               # noqa: E402


def background(c, d):
    psi = (R ** 2 - 1) ** 2 + sp.nsimplify(c) * R ** 2 * z ** 2 + sp.nsimplify(d) * z
    pR = sp.lambdify((R, z), sp.diff(psi, R), 'numpy')
    pz = sp.lambdify((R, z), sp.diff(psi, z), 'numpy')
    return psi, pR, pz, sp.lambdify((R, z), psi, 'numpy')


def axis(pR, pz):
    """Magnetic axis near (1, 0) by Newton iteration (finite-difference Jacobian)."""
    x = np.array([1.0, 0.0])
    for _ in range(50):
        Fv = np.array([pR(*x), pz(*x)])
        h = 1e-6
        Jm = np.array([[(pR(x[0] + h, x[1]) - pR(x[0] - h, x[1])) / (2 * h), (pR(x[0], x[1] + h) - pR(x[0], x[1] - h)) / (2 * h)],
                       [(pz(x[0] + h, x[1]) - pz(x[0] - h, x[1])) / (2 * h), (pz(x[0], x[1] + h) - pz(x[0], x[1] - h)) / (2 * h)]])
        dx = np.linalg.solve(Jm, Fv)
        x = x - dx
        if np.max(np.abs(dx)) < 1e-15:
            break
    return x


def monodromy(kv, c, d, R0, rtol=1e-12):
    psi, pR, pz, fpsi = background(c, d)
    ax = axis(pR, pz)
    y0 = np.array([R0, ax[1]])
    fl = lambda t, y: [pz(y[0], y[1]) / y[0], -pR(y[0], y[1]) / y[0]]
    dirn = np.sign(fl(0, y0)[1])
    ev = lambda t, y: y[1] - y0[1]
    ev.direction = dirn
    sol = solve_ivp(fl, (0, 200.0), y0, method='DOP853', rtol=1e-13, atol=1e-15, events=ev, dense_output=False)
    te = [t for t in sol.t_events[0] if t > 1e-3]
    Tper = te[0]

    def rhs(t, y):
        Rv, zv = y[0].real, y[1].real
        A, _, _, _ = rg.state_matrix(psi, Rv, zv, kv)
        out = np.empty(27, dtype=complex)
        out[0] = pz(Rv, zv) / Rv
        out[1] = -pR(Rv, zv) / Rv
        out[2:] = (A @ y[2:].reshape(5, 5)).reshape(-1)
        return out

    yy0 = np.concatenate([y0.astype(complex), np.eye(5, dtype=complex).reshape(-1)])
    sol2 = solve_ivp(rhs, (0, Tper), yy0, method='DOP853', rtol=rtol, atol=1e-14)
    yT = sol2.y[:, -1]
    close = abs(yT[0] - y0[0]) + abs(yT[1] - y0[1])
    return yT[2:].reshape(5, 5), Tper, close, fpsi(R0, ax[1]) - fpsi(ax[0], ax[1])


def summary(args):
    kv, c, d, R0 = args
    M, Tper, close, dpsi = monodromy(kv, c, d, R0)
    ev = np.linalg.eigvals(M)
    sym = max(min(abs(l - 1 / np.conj(m)) / abs(l) for m in ev) for l in ev)
    sv = np.linalg.svd(M - np.eye(5), compute_uv=False)
    return R0, dpsi, Tper, close, np.linalg.det(M), sym, sv[-1], sv[-2], np.linalg.det(M - np.eye(5)), ev


if __name__ == '__main__':
    cmd = sys.argv[1]
    kv = int(sys.argv[2]); d = float(sp.Rational(sys.argv[3]))
    if cmd == 'one':
        R0 = float(sys.argv[4]); c = float(sp.Rational(sys.argv[5])) if len(sys.argv) > 5 else 2.0
        R0, dpsi, Tper, close, dm, sym, s1, s2, dd, ev = summary((kv, c, d, R0))
        print(f'k = {kv} c = {c} d = {d} R0 = {R0}: psi - psi_axis = {dpsi:.8f}, period {Tper:.8f}, closure {close:.1e}')
        print(f'  det M = {dm:.8f}, |det M| = {abs(dm):.10f}; spectrum symmetry defect (lambda vs 1/conj) = {sym:.2e}')
        print('  eigenvalue moduli:', ' '.join(f'{abs(e):.6f}' for e in sorted(ev, key=abs)))
        print(f'  det(M - 1) = {dd:.6e}; smallest singular values of M - 1: {s1:.3e} {s2:.3e}')
    elif cmd == 'scan':
        a, b, n = float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
        c = float(sp.Rational(sys.argv[7])) if len(sys.argv) > 7 else 2.0
        with Pool(4) as pool:
            out = pool.map(summary, [(kv, c, d, R0) for R0 in np.linspace(a, b, n)])
        for R0, dpsi, Tper, close, dm, sym, s1, s2, dd, ev in out:
            print(f'R0 = {R0:.5f} dpsi = {dpsi:.5f} |detM| = {abs(dm):.8f} symdefect = {sym:.1e} det(M-1) = {dd:.4e} '
                  f'|det(M-1)| = {abs(dd):.3e} smin = {s1:.3e} {s2:.3e}', flush=True)
    elif cmd == 'min':
        a, b = float(sys.argv[4]), float(sys.argv[5])
        c = float(sp.Rational(sys.argv[6])) if len(sys.argv) > 6 else 2.0
        fun = lambda R0: summary((kv, c, d, R0))[6]
        res = minimize_scalar(fun, bounds=(a, b), method='bounded', options={'xatol': 1e-13})
        R0, dpsi, Tper, close, dm, sym, s1, s2, dd, ev = summary((kv, c, d, res.x))
        print(f'k = {kv} c = {c} d = {d}: min over R0 in [{a}, {b}] of smin(M - 1): R0 = {res.x:.12f} (dpsi = {dpsi:.10f}), '
              f'smin = {s1:.3e}, next {s2:.3e}, |det M| = {abs(dm):.10f}, symmetry defect {sym:.1e}')
