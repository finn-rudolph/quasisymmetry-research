"""The smallest J = 5 least-squares floor of the complex symmetric runs (seed 13, 1.76e-6 at |Da| = 0.61): restart from
the printed iterate and follow Gauss-Newton on the 9 equations of Z_5^sigma for 4 x 60 more steps. A zero would show
the residual falling to ~1e-14; a local minimum of the residual stays put."""
import numpy as np
import zsymc, lsq

y = np.array([[3.0034 + 0.1893j, -0.0568 - 0.5982j, -1.3515 + 0.4757j, -0.7013 - 0.2052j, -2.8852 - 0.5339j,
               3.3167 + 0.5395j, -2.5109 - 0.5793j, 0.3232 + 0.306j]])
for rnd in range(4):
    y, resn, ok = lsq.solve(lambda X: zsymc.residuals(X, 5), y, iters=60)
    _, _, out = zsymc.residuals(y, 5, full=True)
    y4, r4, ok4 = lsq.solve(lambda X: zsymc.residuals(X, 4), y.copy(), iters=40)
    print('after %3d: scaled residual %.3e | |Da| %.3f | D2k %s | nearest Z_4^sigma point (Newton on 8 eqs) at '
          'distance %.2e, converged %s' % (60 * (rnd + 1), resn[0], abs(out['Da'][0]), np.round(2 * out['k'][0, 2], 4),
                                           np.abs(y4[0] - y[0]).max(), ok4[0]), flush=True)
