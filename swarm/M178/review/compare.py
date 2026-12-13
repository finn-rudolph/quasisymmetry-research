"""Referee checks against M178. From the repo root, through swarm/sw run M178.
Use directly differentiated equations for a rotating normal basis, then
compare the endpoint and all 26 sensitivities with the lane library.
"""
import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp

from closure import closure, closure_jacobian


def independent(A, w, rho, cells, mode_period):
    # E=[T U V], N=(c U - s V) / hypot(c,s), c=a cos(t), s=b sin(t).
    # The normal angle in E remains fixed under k,tau perturbations.
    # Differentiate E'=E C and X'=T/w directly, including the spin of E.
    alpha = math.sqrt(A+math.sqrt(A*A-1))
    a, b = alpha/w, 1/(w*alpha)
    freq = 2*np.arange(1, 7)/mode_period

    def rhs(t, y):
        Y = y.reshape(27, 3, 4)
        c, s = a*math.cos(t), b*math.sin(t)
        phase = freq*t
        f = np.r_[1., np.column_stack([np.cos(phase), np.sin(phase)]).ravel()]/w
        C = np.array([[0., -c, s, 1/w], [c, 0., -rho, 0.], [-s, rho, 0., 0.]])
        dCk = np.array([[0., -c, s, 0.], [c, 0., 0., 0.], [-s, 0., 0., 0.]])/math.hypot(c, s)
        dCt = np.array([[0., 0., 0., 0.], [0., 0., -1., 0.], [0., 1., 0., 0.]])
        out = Y[:, :, :3] @ C
        out[1:14] += f[:, None, None]*(Y[0, :, :3] @ dCk)
        out[14:] += f[:, None, None]*(Y[0, :, :3] @ dCt)
        return out.ravel()

    init = np.zeros((27, 3, 4))
    init[0, :, :3] = np.eye(3)
    sol = solve_ivp(rhs, (0., cells*np.pi), init.ravel(), method='DOP853',
                    atol=3e-16, rtol=3e-14, max_step=0.04)
    if not sol.success:
        raise RuntimeError(sol.message)
    Y = sol.y[:, -1].reshape(init.shape)
    R = Y[0, :, :3] @ np.diag([1., (-1.)**cells, (-1.)**cells])
    rot = Y[1:, :, :3] @ Y[0, :, :3].T
    skew = (rot - rot.transpose(0, 2, 1))/2
    return R, Y[0, :, 3], np.vstack([skew[:, 2, 1], skew[:, 0, 2], skew[:, 1, 0], Y[1:, :, 3].T])


def check(row, fourth=False):
    if fourth:
        A, w, rho = float(row['A']), math.sqrt(float(row['x'])), float(row['r'])
    else:
        A, w, rho = float(row['A']), float(row['nu']), float(row['rho'])
    B = math.sqrt(A*A-1)
    k = lambda s: np.sqrt(A+B*np.cos(2*w*s))
    tau = lambda s: w*(rho-1/(A+B*np.cos(2*w*s)))
    print('rho', rho)
    for cells, period in ([(1, 1)] if fourth else [(1, 1), (3, 1), (3, 3)]):
        M, d, J = independent(A, w, rho, cells, period)
        L = cells*math.pi/w
        basis = [1.]
        for m in range(1, 7):
            basis.extend([lambda s, m=m: np.cos(2*m*w*s/period),
                          lambda s, m=m: np.sin(2*m*w*s/period)])
        rep = closure(k, tau, L)
        JL = closure_jacobian(k, tau, L, basis, basis, N=768)
        diffs = [np.linalg.norm(M-rep.M), np.linalg.norm(d-rep.dX)/L,
                 np.linalg.norm(J-JL)/np.linalg.norm(J)]
        print('  cells,mode period', cells, period, 'Frob(M), norm(d)/L, J relative errors',
              ' '.join('%.3g' % f for f in diffs), 'independent sv',
              np.linalg.svd(J, compute_uv=False))
        assert max(diffs) < 2e-13
        if fourth:
            print('  fourth-order control', rep.verdict, 'pitch', rep.screw['pitch'])
            assert abs(rep.screw['pitch']) > 1 and rep.repetitions_to_close() is None
    if fourth:
        return
    # Endpoint perturbation from computing only T at 15 digits.
    with mp.workdps(65):
        nu = mp.mpf(row['nu'])
        with mp.workdps(15):
            short = 3*mp.pi/nu
        Lm = 3*mp.pi/nu
        dL = abs(short-Lm)
        print('  15-digit T predicted position and angle',
              mp.nstr(dL/Lm, 7), mp.nstr(dL*math.hypot(k(0.), tau(0.)), 7))


if __name__ == '__main__':
    data = Path('swarm/X31/runs')
    for example in json.loads((data/'closure_mp.json').read_text()):
        check(example)
    check(json.loads((data/'pressure_fourth_candidate_cert.json').read_text())['center'], True)
    print('All comparisons passed')
