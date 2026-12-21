"""M300: the float end points near Q = 0 at the symmetry point (bet -> 0).  For two scan end points, fix bet at a
sequence of values tending to 0 and minimise the scaled residual of xi_2..xi_20 over the other 7 unknowns
(Levenberg-Marquardt, complex-step Jacobians, float64; continuation from the previous minimiser).  If the minimum
behaves like |bet|^a with a > 0 and the other unknowns converge, the valley ends on the boundary Q(0) = 0 of the
chart: a candidate solution through Q = 0 (outside M126's chart), not a solution inside it.
Usage: swarm/sw run M300 swarm/M300/code/boundary.py
"""
import json
import sys

import numpy as np

sys.path.insert(0, 'swarm/M300/code')
import lm as L  # noqa: E402

np.set_printoptions(linewidth=170)
C = [json.loads(line) for line in open('swarm/M300/scanA_B.jsonl')]
C = [x for x in C if not (abs(x['w'][0]) < 1e-3 and abs(x['w'][3]) < 1e-3)]
C.sort(key=lambda x: x['res'])


def F7(v, bet):
    w = np.insert(v, 1, bet, axis=1)
    return L.F(w, deflate=False)[0]


def J7(v, bet, h=1e-25):
    B, n = v.shape
    V = np.repeat(v, n, axis=0).astype(complex)
    idx = np.arange(B * n)
    V[idx, idx % n] += 1j * h
    r = F7(V, bet)
    return (r.imag / h).reshape(B, n, -1).transpose(0, 2, 1)


def minimise(v, bet, iters=80):
    v = np.array(v, float)[None]
    lam = 1e-3
    r = F7(v, bet)
    J = J7(v, bet)
    D = 1 / np.sqrt(np.sum(J**2, axis=2))
    cost = np.sum((r * D)**2)
    for it in range(iters):
        Cc = np.abs(v) + 0.02
        A = J[0] * D[0][:, None] * Cc[0][None, :]
        U, s, Vt = np.linalg.svd(A, full_matrices=False)
        c = U.T @ (r[0] * D[0])
        a = -c * s / (s**2 + lam * s[0]**2)
        vt = v + (Vt.T @ a) * Cc
        rt = F7(vt, bet)
        ct = np.sum((rt * D)**2)
        if np.isfinite(ct) and ct < cost:
            v, r = vt, rt
            J = J7(v, bet)
            D = 1 / np.sqrt(np.sum(J**2, axis=2))
            cost = np.sum((r * D)**2)
            lam = max(lam / 10, 1e-20)
        else:
            lam *= 8
            if lam > 1e8:
                break
    return v[0], np.sqrt(cost)


if __name__ == '__main__':
    for ci in (0, 1, 3):
        w = np.array(C[ci]['w'][:8])
        print('end point [%d] of scanA_B (float residual %.2e): w = %s' % (ci, C[ci]['res'], np.array2string(w, precision=6)))
        v = np.delete(w, 1)
        b0 = w[1]
        for f in (8, 4, 2, 1, 0.5, 0.25, 0.125, 0.0625):
            bet = b0 * f
            v, res = minimise(v, bet)
            print('   bet = %+.3e: min scaled residual %.2e;  (gam, rho, hF, hFF, omF, lFF, lGG) = %s' % (bet, res, np.array2string(v, precision=6)), flush=True)
