"""Zeros of dist (intersecting 2-fold axes) on the fourth-order locus, and the angle there (rational => closed)."""
import sympy as sp, numpy as np, pickle
from fractions import Fraction
from scipy.optimize import fsolve, brentq
from g0_level4_closure import lines
cr = pickle.load(open('swarm/M23/runs/g0_level4_curve.pkl', 'rb'))
nu, A, I2 = sp.symbols('nu A I2')
F4 = sp.lambdify((nu, A, I2), sp.sympify(cr['F4'])); D4 = sp.lambdify((nu, A, I2), sp.sympify(cr['D4']))
def pt(Av, guess):
    z, info, ier, msg = fsolve(lambda w: [F4(w[1], Av, w[0]), D4(w[1], Av, w[0])], guess, full_output=True, xtol=1e-13)
    assert np.linalg.norm(info['fvec']) < 1e-9 and np.linalg.norm(np.array(z) - np.array(guess)) < 0.2, (Av, z, guess)
    return z
def dist_on(Av, guess):
    z = pt(Av, guess)
    return lines(Av, z[0], z[1])[0]
for (a0, g0, a1, g1) in ((1.55, (0.36385126, 0.73049300), 1.60, (0.35653328, 0.70471625)),
                         (2.5, (0.28902735, 0.48173291), 3.0, (0.27021621, 0.43147687))):
    # linear interpolation of the guess between the bracket ends
    def f(Av):
        t = (Av - a0) / (a1 - a0)
        guess = (g0[0] + t * (g1[0] - g0[0]), g0[1] + t * (g1[1] - g0[1]))
        return dist_on(Av, guess)
    Az = brentq(f, a0, a1, xtol=1e-13)
    t = (Az - a0) / (a1 - a0)
    z = pt(Az, (g0[0] + t * (g1[0] - g0[0]), g0[1] + t * (g1[1] - g0[1])))
    d, ang = lines(Az, z[0], z[1])
    w = ang / np.pi
    fr = Fraction(w).limit_denominator(60)
    print('dist = 0 at A = %.10f, I2 = %.10f, nu = %.10f: dist %.1e, angle/pi = %.10f; nearest p/q (q <= 60): %s (diff %.1e)' % (
        Az, z[0], z[1], d, w, fr, w - float(fr)))
