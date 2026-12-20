"""M292 check 8 (float64 + exact): local structure at a meeting, and the first-order ellipse.

(a) At a meeting:  dTheta = (pi/4) J_s (dU + 2 r ds),  s = log x, J_s = x dJ/dx at the zero of J.
    In (A, r, y = omega^2):  dU + 2 r ds = -[ y (1 - r A) dA + r (A^2-1) dy ] / ( y (A^2-1) ).
    Test: gradient of Theta by finite differences of the frame angle against the prediction, at recorded
    meetings of Gamma_0 and Gamma_1.  Sign rule: J_s has sign (-1)^m on the m-th sheet.
(b) Exact (sympy): in the one-harmonic frame the first-order cross-section [[1/k,0],[k sigma,k]] is the fixed
    ellipse  X = e^{-rho/2} cos(theta - phi) E1 + e^{rho/2} sin(theta - phi) E2.
"""
import sys
import numpy as np
import sympy as sp

sys.path.insert(0, 'swarm/M292')
from lib import cell
from p3 import monodromy, forward, to_xU


def theta(Av, rv, yv):
    w = np.sqrt(yv); D = np.sqrt(Av*Av-1)
    c, z, e, Y, M = cell(np.sqrt(Av+D)/w, np.sqrt(Av-D)/w, rv, rtol=1e-13)
    return np.arccos(np.clip(c, -1, 1))


def main():
    pts = [('Gamma_0', 1.569499156945, 0.501193889866, 0.518498336584),
           ('Gamma_0', 2.883001523143, 0.621473289017, 0.194466699309),
           ('Gamma_0', 4.776297871204, 0.458677944679, 0.319340140475),
           ('Gamma_1', 4.847685846688, 0.453726151251, 0.324000588330),
           ('Gamma_1', 9.276410539098, 0.808189973437, 0.041621323798),
           ('Gamma_1', 24.759068965938, 1.043455429390, 0.009713218926)]
    print('(a) family, A, sheet m, J_s, gradient of Theta (A, r, y) by differences | prediction | max abs difference')
    for fam, Av, rv, yv in pts:
        w = np.sqrt(yv); D = np.sqrt(Av*Av-1)
        a, b = np.sqrt(Av+D)/w, np.sqrt(Av-D)/w
        x, U = to_xU(a, b)
        r0, c0 = monodromy(a, b, rv)
        sol = forward(r0, c0, x)
        Js = sol.y[2]
        m = 1 + int(np.sum(Js[:-2]*Js[1:-1] < 0))
        J_s = -2*sol.y[3, -1]
        g = []
        pt = np.array([Av, rv, yv])
        for k in range(3):
            d = np.zeros(3); d[k] = 1e-6*max(1, abs(pt[k]))
            g.append((theta(*(pt+d)) - theta(*(pt-d)))/(2*d[k]))
        g = np.array(g)
        pred = (np.pi/4)*J_s*(-1/(yv*(Av*Av-1)))*np.array([yv*(1-rv*Av), 0.0, rv*(Av*Av-1)])
        print(f'   {fam} A={Av:.6f} m={m} J_s={J_s:+.6f}  grad=({g[0]:+.6f},{g[1]:+.1e},{g[2]:+.6f}) | '
              f'pred=({pred[0]:+.6f},{pred[1]:+.1e},{pred[2]:+.6f}) | {np.abs(g-pred).max():.1e}')

    # (b)
    rho, phi, th = sp.symbols('rho phi theta', real=True)
    a, b = sp.exp(rho/2), sp.exp(-rho/2)
    v, w = a*sp.cos(phi), b*sp.sin(phi)
    K = v**2 + w**2
    sig = sp.diff(K, phi)/(2*K)                 # sigma = D log k / omega, phi = omega l
    k = sp.sqrt(K)
    XN, XL = sp.cos(th)/k, k*sig*sp.cos(th) + k*sp.sin(th)
    X1 = (v*XN + w*XL)/k                        # E1 = (v N + w L)/k
    X2 = (-w*XN + v*XL)/k                       # E2 = (-w N + v L)/k
    d1 = sp.simplify(sp.expand_trig(X1 - b*sp.cos(th - phi)))
    d2 = sp.simplify(sp.expand_trig(X2 - a*sp.sin(th - phi)))
    print('(b) X.E1 - e^{-rho/2} cos(theta-phi) =', d1, ';  X.E2 - e^{rho/2} sin(theta-phi) =', d2)


if __name__ == '__main__':
    main()
