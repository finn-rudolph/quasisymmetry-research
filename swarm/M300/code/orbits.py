"""M300: the two known non-Killing solutions as orbits of X (engine B, float64).

1. P* (M132), chart k = 1: integrate from Fix towards the pole of Re(g/K) at s = pi / (2 sqrt(-C)).  Printed: |K|,
   Im(K'/K) (helical axis), Re(g/K) against -sqrt(-C) tan(sqrt(-C) s) with C fitted at small s, |Q|, Xi_4, and the
   four arrival conditions.  A return to a rotated Fix needs Re(Kb g) = 0.
2. The conic: its second symmetry point (kappa minimal), reached at T; that point as a point of Fix in the chart
   k = 1, and the return from it.
Usage: swarm/sw run M300 swarm/M300/code/orbits.py
"""
import sys

import numpy as np

sys.path.insert(0, 'swarm/M300/code')
import pts  # noqa: E402
import shoot as S  # noqa: E402

np.set_printoptions(linewidth=150)


def orbit(u, nstep, ns):
    r, kn, Ys, Xi = S.run(np.array(u, float)[None], False, deflate=False, nstep=nstep, ns=ns, want_orbit=True)
    return Ys[:, :, 0], Xi[:, 0], kn[0]


def arrival(y):
    K, g, Q, Q1, J = y
    Kb = np.conj(K)
    s = abs(K)
    return np.array([(Kb*g).real / s**3, (Kb**2*Q).real / s**4, (Kb**2*Q1).imag / s**5, J.real / s**4])


# ------------------------------------------------------------------ 1. P*
zp = [float(v) for v in pts.pstar(1, 1)]
w = zp[1:]
print('1. P* in the chart k = 1: (gam, bet, rho, hF, hFF, omF, lFF, lGG) = %s' % np.array2string(np.array(w), precision=10))
Tend = 2.9
ns = 29
Ys, Xi, kn = orbit(w + [Tend], 29 * 64, ns)
ts = np.linspace(0, Tend, ns + 1)
K, g, Q, Q1, J = Ys[:, 0], Ys[:, 1], Ys[:, 2], Ys[:, 3], Ys[:, 4]
x = (g / K).real
Kp = g - 2 * np.conj(K) * Q
# C from x' = C - x^2 at s = 0: x(s) = -sqrt(-C) tan(sqrt(-C) s), x'(0) = C
C = (x[1] - x[0]) / ts[1]
C = -(np.arctan(-x[5] / np.sqrt(-C)) / ts[5])**2 if C < 0 else C          # one refinement from s = 0.5
for _ in range(20):
    C = -(np.arctan(-x[5] / np.sqrt(-C)) / ts[5])**2
print('   |KC| = %.4f (not Killing).  C fitted at s = %.1f: C = %.6f (M132: -0.28007), pole at s = %.4f' % (kn, ts[5], C, np.pi / (2 * np.sqrt(-C))))
print('      s      |K|-1      Im K\'/K     Re g/K      -sqrt(-C) tan    |Q|        Xi_4 - Xi_4(0)   arrival (Re Kb g, Re Kb^2 Q, Im Kb^2 Q\', J)')
for i in range(0, ns + 1, 4):
    print('   %5.2f  %+.1e  %.8f  %+.6f  %+.6f      %.4f     %+.1e      %s' % (ts[i], abs(K[i]) - 1, (Kp[i] / K[i]).imag, x[i], -np.sqrt(-C) * np.tan(np.sqrt(-C) * ts[i]),
          abs(Q[i]), Xi[i] - Xi[0], np.array2string(arrival(Ys[i]), precision=3)))
print('   max |Re K\'/K| = %.1e, spread of Im K\'/K = %.1e: the axis is a helix (curvature 1, torsion %.6f).' % (np.max(abs((Kp / K).real)), np.ptp((Kp / K).imag), (Kp[0] / K[0]).imag))
print('   Re(Kb g) = Re(g/K) is monotone on (0, pole) and vanishes only at s = 0: no return to a rotated Fix before Q and g leave the chart.')

# ------------------------------------------------------------------ 2. the conic's second symmetry point
uc = S.conic_u()
Ys, Xi, kn = orbit(uc, 192, 16)
y = Ys[-1]
print('\n2. conic, chart k = 1 at kappa max: u = %s' % np.array2string(uc, precision=10))
print('   at t = T: arrival residuals %s, max |Xi_4 - Xi_4(0)| = %.1e' % (np.array2string(arrival(y), precision=2), np.max(abs(Xi - Xi[0]))))
K, g, Q, Q1, J = y
th = np.angle(K)
k2 = abs(K)
g2, Q2, Q12 = g * np.exp(-1j * th), Q * np.exp(-2j * th), Q1 * np.exp(-2j * th)
print('   |K(T)| = %.10f = kappa_min/kappa_max, rotation angle of the half cell theta = %.10f rad' % (k2, th))
print('   rotated state: g = %s, Q = %s, Q\' = %s, J = %.1e' % (g2, Q2, Q12, J.real))
u2 = np.array([g2.imag / k2**2, Q2.imag / k2, Q12.real / k2**2, uc[3] / k2**2, uc[4] / k2**2, uc[5], uc[6], uc[7] * k2**2, uc[8] * k2])
print('   second symmetry point in the chart k = 1: u = %s' % np.array2string(u2, precision=10))
for nst in (192, 768):
    Ys2, Xi2, kn2 = orbit(u2, nst, 16)
    print('   from it, %d steps: arrival residuals %s, max |Xi_4 - Xi_4(0)| = %.1e, |KC| = %.3f, |K(T)| = %.8f (1/|K(T)| above: %.8f)'
          % (nst, np.array2string(arrival(Ys2[-1]), precision=2), np.max(abs(Xi2 - Xi2[0])), kn2, abs(Ys2[-1][0]), 1 / k2))
print('   minimum of |Q| along the half cell (chart at kappa max): %.5f; of |K|: %.5f' % (np.min(abs(Ys[:, 2])), np.min(abs(Ys[:, 0]))))
