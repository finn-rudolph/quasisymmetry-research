"""M292 check 10 (numerical, float64): the statements in the brief's own terms, by the Frenet equations.

Independent of lib.py and of the one-harmonic frame: integrate  T' = k N, N' = -k T + tau B, B' = -tau N,
gamma' = T  with  k = sqrt(A + sqrt(A^2-1) cos 2 omega l),  tau = alpha - omega/k^2  from the curvature maximum
l = 0 to the minimum l = pi/(2 omega).  theta = angle of the principal normals N(0), N(pi/2omega);
d = signed distance of the two normal lines = Y.(N0 x N1)/|N0 x N1|.

(a) compare with lib.cell:  Theta = theta or pi - theta,  |pitch|/omega = 2 |d|  (X151: the cell translates by
    twice the separation along the common perpendicular).
(b) the isomonodromic flow in the brief's variables,
        d rho/ds = 2 r sinh rho,   d log(omega)/ds = r cosh rho - 1,   dr/ds = omega^-2,   alpha = r omega:
    theta from the Frenet integration is constant along it, and  theta/pi = (1 + r0)/2 or (1 - r0)/2.
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp

sys.path.insert(0, 'swarm/M292')
from lib import cell, abr
from p3 import monodromy


def frenet(A, w, al):
    D = np.sqrt(A*A - 1)
    def rhs(l, y):
        T, N, B = y[0:3], y[3:6], y[6:9]
        K = A + D*np.cos(2*w*l)
        k = np.sqrt(K); tau = al - w/K
        return np.concatenate([k*N, -k*T + tau*B, -tau*N, T])
    y0 = np.concatenate([np.eye(3).ravel(), np.zeros(3)])
    sol = solve_ivp(rhs, (0, np.pi/(2*w)), y0, method='DOP853', rtol=1e-13, atol=1e-14)
    y = sol.y[:, -1]
    N0 = np.array([0., 1., 0.]); N1 = y[3:6]; Y = y[9:12]
    cr = np.cross(N0, N1)
    theta = np.arctan2(np.linalg.norm(cr), N0 @ N1)
    return theta, Y @ cr/np.linalg.norm(cr)


def main():
    print('(a) A, omega, alpha: theta/pi (Frenet), Theta/pi (lib), 2|d|, |pitch|/omega, differences')
    worst = 0
    for A, w, al in [(1.9206, 0.8136, 0.3840), (5.3, 0.2, -0.7), (1.5694991569, 0.7200682861, 0.3608938253),
                     (3.7, 0.61, -0.23), (2.2, 1.3, 0.9), (8.0, 0.35, 0.4)]:
        th, d = frenet(A, w, al)
        c, z, e, Y, M = cell(*abr(A, w, al), rtol=1e-13)
        Th = np.arccos(c)
        dth = min(abs(th - Th), abs(th - (np.pi - Th)))
        dz = abs(2*abs(d) - abs(z)/w)
        worst = max(worst, dth, dz)
        print(f'    {A:<12} {w:<12} {al:<+13}: {th/np.pi:.12f}  {Th/np.pi:.12f}  {2*abs(d):.12f}  {abs(z)/w:.12f}  '
              f'{dth:.1e} {dz:.1e}')
    print(f'    max difference: {worst:.1e}')

    print('(b) flow in (rho, omega, r): s, A, omega, alpha, theta/pi (Frenet), 2 d')
    for A0, w0, al0 in [(1.9206, 0.8136, 0.3840), (3.7, 0.61, -0.23)]:
        y0 = [np.arccosh(A0), np.log(w0), al0/w0]
        def rhs(s, y):
            rho, lw, r = y
            return [2*r*np.sinh(rho), r*np.cosh(rho) - 1, np.exp(-2*lw)]
        # the chart (rho, omega, r) ends where the orbit crosses U = 0 (A = infinity, finite s) and passes to the
        # mirror family; stay inside the chart: s from -1 to 0.2
        def leave(s, y):                       # A = cosh(rho) beyond 5e3: the chart is being left
            return y[0] - 9.2
        leave.terminal = True
        fw = solve_ivp(rhs, (0, 0.2), y0, method='DOP853', rtol=1e-13, atol=1e-14, dense_output=True, events=leave)
        bw = solve_ivp(rhs, (0, -1.0), y0, method='DOP853', rtol=1e-13, atol=1e-14, dense_output=True, events=leave)
        if bw.t[-1] > -1.0 or fw.t[-1] < 0.2:
            print(f'    chart left (A > 5000) at s = {bw.t[-1] if bw.t[-1] > -1.0 else fw.t[-1]:+.4f}: the orbit crosses '
                  f'U = 0 there and continues in the mirror family')
        r0, c0 = monodromy(*abr(A0, w0, al0))
        ths = []
        for s in (-1.0, -0.6, -0.3, -0.1, 0.0, 0.1, 0.2):
            if not (bw.t[-1] + 0.02 <= s <= fw.t[-1] - 0.0):
                continue
            rho, lw, r = (fw if s >= 0 else bw).sol(s)
            A, w = np.cosh(rho), np.exp(lw)
            th, d = frenet(A, w, r*w)
            ths.append(th)
            print(f'    s={s:+.2f}  A={A:.8f}  omega={w:.8f}  alpha={r*w:+.8f}  theta/pi={th/np.pi:.12f}  2d={2*d:+.8f}')
        print(f'    spread of theta/pi along the flow: {np.ptp(ths)/np.pi:.1e};  (1+r0)/2 = {(1+r0)/2:.12f}, '
              f'(1-r0)/2 = {(1-r0)/2:.12f}')


if __name__ == '__main__':
    main()
