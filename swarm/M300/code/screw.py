"""M300: the screw motion of one cell of the conic, from the orbit of X in M126's chart.

K is the complex curvature in a rotation-minimising (Bishop) frame: T' = k1 M1 + k2 M2, M1' = -k1 T, M2' = -k2 T,
r' = T, K = k1 + i k2.  Integrate the level-<=4 flow X (X64's export, complex field as in brief/conic_shoot.py)
together with the frame over one whole cell [0, 2T] from the symmetry point at maximal curvature, in M277's
units (kappa_max kappa_min = 1).  The data return rotated: K(2T) = exp(i phi) K(0).  The cell map is the rigid motion
x -> R x + c with R T(0) = T(2T), R N(0) = exp(-i phi) N(2T), N = M1 + i M2, c = r(2T) - R r(0).
Printed: rotation angle psi of R, cos(psi/2), translation along the axis (pitch).
M277 (certified, REVIEW 1c): pitch 0.099015990046601127854, cos(psi/2) = 0.273065546333.
float64, DOP853 rtol 1e-13.  Usage: swarm/sw run M300 swarm/M300/code/screw.py
"""
import json
import sys

import numpy as np
from scipy.integrate import solve_ivp

sys.path.insert(0, 'swarm/M300/code')
import pts  # noqa: E402

d = json.load(open('swarm/X64/lane/r4_exact.json'))


def compile_poly(terms):
    parts = []
    for num, den, mons in terms:
        f = ['(%d/%d)' % (num, den)]
        for v, e in mons:
            f.append(('1j' if v == 'I' else v) + ('' if e == 1 else '**%d' % e))
        parts.append('*'.join(f))
    return eval('lambda K0,Kb0,g0,gb0,Q0,Qb0,Q1,Qb1,J,u0,ub0,q0,qb0,hF,hFF,omF,omG,lFF,lFG,lGG: ' + '+'.join(parts))


P = {k: compile_poly(v) for k, v in d.items()}


def rhs(t, y, c):
    K, g, Q, Q1, J = y[0]+1j*y[1], y[2]+1j*y[3], y[4]+1j*y[5], y[6]+1j*y[7], y[8]
    Kb, gb, Qb, Qb1 = np.conj(K), np.conj(g), np.conj(Q), np.conj(Q1)
    e = dict(K0=K, Kb0=Kb, g0=g, gb0=gb, Q0=Q, Qb0=Qb, Q1=Q1, Qb1=Qb1, J=J, u0=1/K, ub0=1/Kb, q0=1/Q, qb0=1/Qb, **c)
    Q2 = P['Q2'](**e)
    Jd = (Qb1 * Q2).imag + P['ImQQ3'](**e).real
    dK, dg = g - 2*Kb*Q, c['hF']*K - 2*gb*Q
    T, M1, M2 = y[9:12], y[12:15], y[15:18]
    return np.concatenate([[dK.real, dK.imag, dg.real, dg.imag, Q1.real, Q1.imag, Q2.real, Q2.imag, Jd],
                           K.real*M1 + K.imag*M2, -K.real*T, -K.imag*T, T])


z, info = pts.conic()
zf = [float(v) for v in z]
c = dict(hF=zf[4], hFF=zf[5], omF=zf[6], omG=0.0, lFF=zf[7], lFG=0.0, lGG=zf[8])
Th = float(info['T'])
y0 = np.concatenate([[zf[0], 0, 0, zf[1], 0, zf[2], zf[3], 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1], [0, 0, 0]])
print('conic, M277 units: k = %.10f, T (half cell) = %.10f' % (zf[0], Th))
for ncell in (1, 2):
    sol = solve_ivp(rhs, (0, 2*ncell*Th), y0, args=(c,), method='DOP853', rtol=1e-13, atol=1e-15)
    y = sol.y[:, -1]
    K = y[0] + 1j*y[1]
    phi = np.angle(K / zf[0])
    T, M1, M2, r = y[9:12], y[12:15], y[15:18], y[18:21]
    N = (M1 + 1j*M2) * np.exp(-1j*phi)
    R = np.stack([T, N.real, N.imag], axis=1)
    psi = np.arccos((np.trace(R) - 1) / 2)
    ax = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]]) / (2*np.sin(psi))
    print('%d cell(s): |K(end)| - k = %.1e, phi = arg K(end)/K(0) = %.10f rad, |R^T R - 1| = %.1e, det R = %.12f'
          % (ncell, abs(K) - zf[0], phi, np.max(abs(R.T @ R - np.eye(3))), np.linalg.det(R)))
    print('   rotation angle psi = %.12f rad = %.10f pi, cos(psi/2) = %.12f' % (psi, psi/np.pi, np.cos(psi/2)))
    print('   translation along the axis (pitch) = %.12f, |c| = %.12f, distance of the axis from r(0) = %.6f'
          % (r @ ax, np.linalg.norm(r), np.linalg.norm(np.linalg.lstsq(np.eye(3) - R, r - (r @ ax)*ax, rcond=None)[0] - 0) if True else 0))
print('M277: pitch 0.099015990047 (sign = handedness), cos(psi/2) = 0.273065546333 for one cell')
