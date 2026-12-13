"""The three closed M23 axes certified by X31 (knowledge graph e9ddaa30), with the closure routine of this lane.
Run from the repository root:  swarm/M178/run.sh swarm/M178/x31_axes.py [--no-mp]   (or swarm/sw run M178 ...)
Writes swarm/M178/runs/x31_axes.json and prints a table.

Per axis (rho = I2/nu = 0, 1/5, 2/5; parameters A, nu, I2 from swarm/X31/runs/closure_mp.json, 60 digits):
 1. float64 closure() on one intrinsic period pi/nu and on the circuit 3 pi/nu, in arclength s with
    kappa^2 = A + sqrt(A^2-1) cos(2 nu s), tau_f = I2 - nu/kappa^2 (X31 closure_proof.md, M23 class).
 2. Independent equations: X31's own mpmath Taylor integrator of the Bishop system (closure_mp.integrate, variables
    t = nu s, X = nu x, curvature vector k1 + i k2 = exp(i rho t)(a cos t - i b sin t)) over t in [0, pi] and [0, 3 pi].
    Its Frenet frame at the end is (T, N, T x N) with N = (k1 E1 + k2 E2)/kappa; at t = 0 the Frenet frame is
    (e3, e1, e2), so our world coordinates are Q^T (Bishop coordinates), Q = [e3 e1 e2]. Compared with step 1.
 3. Precision tracking: closure_mp (Gauss, mpmath) on 3 pi/nu at 40 digits: the float64 residual ~1e-14 must fall
    to the new working precision if it is an integration/rounding residual.
"""
import json
import math
import sys
import time
from pathlib import Path

import mpmath
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from closure import closure, closure_mp  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / 'runs'


def x31_integrate():
    sys.path.insert(0, str(ROOT / 'swarm' / 'X31'))
    import closure_mp as x31                               # X31's Bishop Taylor integrator (mpmath global context)
    return x31.integrate


def bishop_motion(integrate, a, b, rho, periods, nu, dps=30):
    """(M, dX) of `periods` intrinsic periods from X31's Bishop integration, in our convention."""
    with mpmath.workdps(dps):
        mp = mpmath.mp
        a, b, rho = mp.mpf(a), mp.mpf(b), mp.mpf(rho)
        y = integrate(a, b, rho, periods * mp.pi, steps=24 * periods, order=50)
        t = periods * mp.pi
        K = mp.exp(1j * rho * t) * (a * mp.cos(t) - 1j * b * mp.sin(t))
        kap = abs(K)
        T = np.array([float(y[3 + j]) for j in range(3)])
        N = np.array([float((mp.re(K) * y[6 + j] + mp.im(K) * y[9 + j]) / kap) for j in range(3)])
        X = np.array([float(y[j] / mp.mpf(nu)) for j in range(3)])
    B = np.cross(T, N)
    Q = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], dtype=float)   # columns e3, e1, e2
    Mb = Q.T @ np.column_stack([T, N, B])                           # R_ours = Q^T R_bishop, R_bishop(0) = Q
    return Mb, Q.T @ X


def main():
    use_mp = '--no-mp' not in sys.argv
    exs = json.loads((ROOT / 'swarm/X31/runs/closure_mp.json').read_text())
    integrate = x31_integrate()
    results = []
    for ex in exs:
        A, nu, I2 = (float(ex[key]) for key in ('A', 'nu', 'I2'))
        B = math.sqrt(A * A - 1)

        def k(s):
            return np.sqrt(A + B * np.cos(2 * nu * s))

        def tau(s):
            return I2 - nu / (A + B * np.cos(2 * nu * s))

        rec = dict(rho=ex['rho'], A=ex['A'], nu=ex['nu'], I2=ex['I2'], length_x31=ex['length'])
        for n in (1, 3):
            t0 = time.time()
            r = closure(k, tau, n * math.pi / nu)
            Mb, Xb = bishop_motion(integrate, ex['a'], ex['b'], ex['rho'], n, ex['nu'])
            from closure import rotation_angle_axis
            rec[f'periods_{n}'] = dict(
                L=r.L, dX=r.dX.tolist(), pos=r.pos, theta=r.theta, theta_over_pi=r.theta / math.pi,
                axis=None if r.axis is None else r.axis.tolist(), err=r.err, verdict=r.verdict,
                pitch=r.screw['pitch'], pitch_err=r.pitch_error(), perp=r.screw['perp'],
                repetitions_to_close=r.repetitions_to_close(), levels=r.levels,
                bishop_diff_pos=float(np.linalg.norm(Xb - r.dX) / r.L),
                bishop_diff_theta=rotation_angle_axis(Mb.T @ r.M)[0], seconds=time.time() - t0)
            print(f"rho={ex['rho']} periods={n}:\n" + r.summary(), flush=True)
            print('   Bishop (X31 integrator) vs Frenet: |dX diff|/L = %.1e, frame diff angle = %.1e' % (
                rec[f'periods_{n}']['bishop_diff_pos'], rec[f'periods_{n}']['bishop_diff_theta']), flush=True)
        if use_mp:
            t0 = time.time()
            with mpmath.workdps(60):                      # every constant, and T, at 60 digits (see closure_mp)
                mp = mpmath.mp
                Am, num, I2m = (mp.mpf(ex[key]) for key in ('A', 'nu', 'I2'))
                Bm = mp.sqrt(Am * Am - 1)
                Tm = 3 * mp.pi / num
            mp = mpmath.mp
            out = closure_mp(lambda s: mp.sqrt(Am + Bm * mp.cos(2 * num * s)),
                             lambda s: I2m - num / (Am + Bm * mp.cos(2 * num * s)),
                             Tm, dps=40, N=72, stages=12)
            rec['mp_3_periods'] = {key: mpmath.nstr(v, 6) for key, v in out.items() if key not in ('M', 'dX')}
            rec['mp_3_periods']['seconds'] = time.time() - t0
            print('   mpmath 40 digits, 3 periods:', rec['mp_3_periods'], flush=True)
        results.append(rec)
        OUT.mkdir(exist_ok=True)
        (OUT / 'x31_axes.json').write_text(json.dumps(results, indent=1, default=float) + '\n')
    print('DONE', flush=True)


if __name__ == '__main__':
    main()
