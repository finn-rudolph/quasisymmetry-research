"""Linearized closure on the X31 axes: (1) closure_jacobian against central finite differences; (2) the rank of the
six closure conditions of the 3-period circuit under perturbations of k, tau that keep the data period L0 = pi/nu
(expected 2: only the screw angle and pitch of the one-period motion can move) versus perturbations of period 3 L0
(expected 6). (3) The image for period-L0 perturbations is spanned by the twist about and the slide along the screw
axis of one period: (a, p x a) and (0, a). Run from the repository root:
    swarm/M178/run.sh swarm/M178/jacobian_rank.py     (or swarm/sw run M178 swarm/M178/jacobian_rank.py)
Writes swarm/M178/runs/jacobian_rank.json.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from closure import circuit_motion, closure, closure_jacobian  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / 'runs'


def x31(ex):
    A, nu, I2 = (float(ex[key]) for key in ('A', 'nu', 'I2'))
    B = math.sqrt(A * A - 1)
    return (lambda s: np.sqrt(A + B * np.cos(2 * nu * s)), lambda s: I2 - nu / (A + B * np.cos(2 * nu * s)), nu)


def fourier_basis(period, mmax, phase=0.0):
    out = [lambda s: np.ones_like(np.asarray(s, float))]
    for m in range(1, mmax + 1):
        out.append(lambda s, m=m: np.cos(2 * np.pi * m * (s - phase) / period))
        out.append(lambda s, m=m: np.sin(2 * np.pi * m * (s - phase) / period))
    return out


def fd_column(k, tau, T, f, which, eps=1e-6):
    """Central differences of (dphi, dX) along k + eps f (which = 'k') or tau + eps f."""
    res = []
    for sg in (1, -1):
        kk = (lambda s: k(s) + sg * eps * f(s)) if which == 'k' else k
        tt = (lambda s: tau(s) + sg * eps * f(s)) if which == 'tau' else tau
        res.append(circuit_motion(kk, tt, T, N=512)[:2])
    M0 = circuit_motion(k, tau, T, N=512)[0]
    D = (res[0][0] - res[1][0]) / (2 * eps) @ M0.T
    dphi = 0.5 * np.array([D[2, 1] - D[1, 2], D[0, 2] - D[2, 0], D[1, 0] - D[0, 1]])
    return np.concatenate([dphi, (res[0][1] - res[1][1]) / (2 * eps)])


def main():
    exs = json.loads((ROOT / 'swarm/X31/runs/closure_mp.json').read_text())
    out = []
    for ex in exs:
        k, tau, nu = x31(ex)
        L0 = math.pi / nu
        rec = dict(rho=ex['rho'])
        # (1) finite differences, on one period (not closed) and on the closed circuit
        for n in (1, 3):
            fk = lambda s: np.cos(2 * np.pi * 2 * s / (3 * L0) + 0.3)
            ft = lambda s: np.sin(2 * np.pi * s / (3 * L0)) * np.cos(s)
            J = closure_jacobian(k, tau, n * L0, [fk], [ft])
            F = np.column_stack([fd_column(k, tau, n * L0, fk, 'k'), fd_column(k, tau, n * L0, ft, 'tau')])
            rec[f'fd_rel_diff_{n}'] = float(np.linalg.norm(J - F) / np.linalg.norm(J))
        # (2) rank on the closed circuit 3 L0
        bk = fourier_basis(L0, 6)
        Jp = closure_jacobian(k, tau, 3 * L0, bk, bk, N=768)
        bk3 = fourier_basis(3 * L0, 6)
        Jn = closure_jacobian(k, tau, 3 * L0, bk3, bk3, N=768)
        sp, sn = np.linalg.svd(Jp, compute_uv=False), np.linalg.svd(Jn, compute_uv=False)
        rec['sv_period_L0'] = sp.tolist()
        rec['sv_period_3L0'] = sn.tolist()
        # (3) image for period-L0 perturbations vs the twist/slide of the one-period screw
        r1 = closure(k, tau, L0, crosscheck=False)
        a, p = r1.screw['axis'], r1.screw['point']
        Bimg = np.column_stack([np.concatenate([a, np.cross(p, a)]), np.concatenate([np.zeros(3), a])])
        Q, _ = np.linalg.qr(Bimg)
        U = np.linalg.svd(Jp)[0][:, :2]
        rec['image_vs_screw_residual'] = float(np.linalg.norm(U - Q @ (Q.T @ U)))
        print(json.dumps(rec), flush=True)
        out.append(rec)
    OUT.mkdir(exist_ok=True)
    (OUT / 'jacobian_rank.json').write_text(json.dumps(out, indent=1) + '\n')
    print('DONE')


if __name__ == '__main__':
    main()
