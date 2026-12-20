"""M292 check 5: how the QS curves sit relative to the Painleve III structure.

Coordinates (A, r, y): A = cosh rho, r = alpha/omega, y = omega^2.  Isomonodromic field (isomono.py), rewritten:
    V = d/dr + 2 r y (A^2-1) d/dA - 2 y^2 (1 - r A) d/dy .
Contact form of the plane field span(d/dr, V):  eta = y (1 - r A) dA + r (A^2-1) dy.
At a meeting, dTheta is parallel to eta (because Theta_r = 0 and V Theta = 0).

Part 1 (exact, over Q): is the surface F = 0 (common to Gamma_0, Gamma_1) or F_s = 0 (Gamma_3) invariant under V?
        Test: pseudo-remainder of V(F) by F in y.  Also D0, D1.
Part 2 (float): at recorded meetings, tangent t of Gamma_j, eta(t) (Legendrian test), and dTheta/dt by finite
        differences of the frame angle; compared with the prediction dTheta(t) = (W-part) * eta(t).
"""
import sys
import re
import numpy as np
import sympy as sp

sys.path.insert(0, 'swarm/M292')
from lib import cell

A, r, y = sp.symbols('A r y')


def polys01():
    o = sp.symbols('o', positive=True)
    i = r*o
    F = (A**2-1)*(12*A*r**4*o**4+4*A*r**2*o**4-8*r**3*o**4 + 8*r**2*o**2-2*o**2)-3*A+8*r
    D0 = (72*A**5*i**6-72*A**4*i**5*o-36*A**4*i**4+48*A**4*i**2*o**2
          - 144*A**3*i**6-10*A**3*i**2-24*A**3*o**2+144*A**2*i**5*o
          - 60*A**2*i**4+144*A**2*i**3/o-6*A**2*i**2*o**2
          + 114*A**2*i*o+5*A**2+72*A*i**6-72*A*i**3*o+10*A*i**2
          - 56*A*i/o-21*A*o**2-72*i**5*o+72*i**4-72*i**3/o-18*i**2*o**2)
    D1 = D0+12*A**2*(2*A*i**2-1)*(3*A*i**2-1)
    out = []
    for e in (F, D0, D1):
        e = sp.expand(sp.expand(e).subs(o, sp.sqrt(y)))
        assert not e.has(o)
        out.append(e)
    return out


def poly3():
    W, v = sp.symbols('W v')
    Fs = (36*A**3*W**4*v**4 + 168*A**3*W**4*v**2 + 132*A**3*W**4 - 24*A**2*W**4*v**3 - 24*A**2*W**4*v
          + 20*A**2*W**2*v**2 - 88*A**2*W**2 - 36*A*W**4*v**4 - 168*A*W**4*v**2 - 132*A*W**4 - 3*A
          + 24*W**4*v**3 + 24*W**4*v - 20*W**2*v**2 + 88*W**2 + 8*v)
    return sp.expand(Fs.subs({W: sp.sqrt(y), v: r}))


def Vf(f):
    return sp.expand(sp.diff(f, r) + 2*r*y*(A**2-1)*sp.diff(f, A) - 2*y**2*(1-r*A)*sp.diff(f, y))


def main():
    F, D0, D1 = polys01()
    Fs = poly3()
    print('F   =', sp.factor(F))
    print('F_s =', sp.factor(Fs))
    for name, f in (('F', F), ('F_s', Fs), ('D0', D0), ('D1', D1)):
        g = Vf(f)
        rem = sp.prem(g, f, y)
        print(f'V({name}) mod {name} (pseudo-remainder in y): '
              + ('ZERO: the surface is invariant' if rem == 0 else
                 f'nonzero, {len(sp.Poly(rem, A, r, y).terms())} terms: the surface {name}=0 is not invariant'))
    # is V tangent to Gamma_j somewhere? tangency locus = {F = D = V F = V D = 0}: four equations in 3 unknowns
    sys.stdout.flush()

    # Part 2
    def theta(Av, rv, yv):
        w = np.sqrt(yv); D = np.sqrt(Av*Av-1)
        c, z, e, Y, M = cell(np.sqrt(Av+D)/w, np.sqrt(Av-D)/w, rv, rtol=1e-13)
        return np.arccos(np.clip(c, -1, 1)), z

    def grad(fun, pt, h=1e-6):
        g = []
        for k in range(3):
            d = np.zeros(3); d[k] = h*max(1, abs(pt[k]))
            g.append((fun(*(pt+d)) - fun(*(pt-d)))/(2*d[k]))
        return np.array(g)

    fams = {'Gamma_0': (F, D0, [(1.569499156945, 0.501193889866, 0.518498336584),
                                 (2.883001523143, 0.621473289017, 0.194466699309),
                                 (4.776297871204, 0.458677944679, 0.319340140475)]),
            'Gamma_1': (F, D1, [(4.847685846688, 0.453726151251, 0.324000588330),
                                 (9.276410539098, 0.808189973437, 0.041621323798),
                                 (24.759068965938, 1.043455429390, 0.009713218926),
                                 (1.055345432266, -0.880263907564, 2.219079820196)])}
    for fam, (f1, f2, pts) in fams.items():
        l1 = sp.lambdify((A, r, y), [sp.diff(f1, s) for s in (A, r, y)], 'numpy')
        l2 = sp.lambdify((A, r, y), [sp.diff(f2, s) for s in (A, r, y)], 'numpy')
        print(f'== {fam}: meeting, unit tangent t (A, r, y), eta(t)/|eta|, dTheta/dt, z')
        for pt in pts:
            pt = np.array(pt)
            t = np.cross(np.array(l1(*pt), float), np.array(l2(*pt), float))
            t /= np.linalg.norm(t)
            Av, rv, yv = pt
            eta = np.array([yv*(1-rv*Av), 0.0, rv*(Av*Av-1)])
            gth = grad(lambda *q: theta(*q)[0], pt)
            gz = grad(lambda *q: theta(*q)[1], pt)
            th, z = theta(*pt)
            # dTheta should be parallel to eta at a meeting
            cosang = gth @ eta/np.linalg.norm(gth)/np.linalg.norm(eta)
            print(f'   A={Av:.6f} r={rv:+.6f} y={yv:.6f}: Theta/pi={th/np.pi:.9f} z={z:+.1e} '
                  f'eta(t)/|eta|={eta @ t/np.linalg.norm(eta):+.4f}  dTheta/dt={gth @ t:+.5f}  dz/dt={gz @ t:+.4f}  '
                  f'cos(dTheta, eta)={cosang:+.8f}')


if __name__ == '__main__':
    main()
