"""Closed curves in the class G = 0 with current: Bishop curvature
K(s) = e^{i I2 s}(alpha cos(nu s) - (i/alpha) sin(nu s)), eta = 1, alpha^2 = A + sqrt(A^2 - 1), nu, I2 free.
For given p/q: one-parameter families (parameter I2/nu).  Usage: g0_closed_I2.py p q [rho values = I2/nu ...]
Output in eta = 1 units: A, nu, I2, length L = q pi/nu, and the third-order pressure constant
pp = nu(2(A^2-1) I2^2 nu - A nu + 4 I2)/2."""
import sys
import numpy as np
from scipy.optimize import fsolve
from g0_level4_closure import lines

def closed(p, q, rho, start):
    target = np.pi * p / q
    def F(z):
        Av = 1.0 + z[0] ** 2; n = z[1]
        d, ang = lines(Av, rho * n, n)
        return [d, ang - target]
    z, info, ier, msg = fsolve(F, start, full_output=True, xtol=1e-13)
    ok = ier == 1 and np.linalg.norm(info['fvec']) < 1e-10
    return ok, 1.0 + z[0] ** 2, z[1]

if __name__ == '__main__':
    p, q = int(sys.argv[1]), int(sys.argv[2])
    rhos = [float(x) for x in sys.argv[3:]] or [0.0, 0.1, 0.2, 0.3, 0.5, -0.1, -0.2, -0.3]
    # start from the vacuum curve: alpha, beta -> eta = 1 units
    for rho in rhos:
        best = None
        for a0 in (0.6, 1.0, 1.5, 2.5):
            for n0 in (0.5, 0.8, 1.2, 2.0):
                ok, Av, n = closed(p, q, rho, [a0, n0])
                if ok and Av > 1 + 1e-6 and n > 0:
                    if best is None or abs(Av - 2) < abs(best[0] - 2):
                        best = (Av, n)
        if best is None:
            print('rho = I2/nu = %+.2f: no solution found' % rho); continue
        Av, n = best; i2 = rho * n
        pp = n * (2 * (Av ** 2 - 1) * i2 ** 2 * n - Av * n + 4 * i2) / 2
        print('rho=%+.2f: A=%.10f nu=%.10f I2=%.10f L=%.6f pp=%.6f' % (rho, Av, n, i2, q * np.pi / n, pp))
