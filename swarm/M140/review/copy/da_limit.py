"""The J = 6 least-squares iterates of zsymc seeds 11, 12 that reach small gradient-scaled residuals with |Da| -> 0:
pole artefact or genuine approach to a degenerate locus? Restart from the printed iterates, follow Gauss-Newton on the
J = 6 symmetric system, and print the scaled residual, the unscaled residual, the largest row-gradient norm, |Da|,
|det A0|, D^2 k along the way."""
import numpy as np
import zsymc, lsq

Y0 = np.array([
    [1.7487 - 0.7811j, 0.1492 + 0.4718j, -0.5952 + 0.2147j, -0.3935 + 0.5306j, -1.9252 + 2.4288j, 3.9758 - 0.1087j,
     -3.7673 + 0.3082j, -1.0747 + 0.4362j],
    [2.6558 + 1.7138j, 0.3773 - 0.284j, 0.2795 - 0.7193j, -0.0439 - 0.2607j, -0.105 - 0.8602j, 3.5588 - 0.0747j,
     -3.1238 + 0.2117j, 1.9905 + 0.2242j]])
J = 6


def report(y, tag):
    n = 8
    h = 1e-7 * np.maximum(1.0, np.abs(y))
    Z = np.repeat(y[:, None, :], n + 1, axis=1)
    for i in range(n):
        Z[:, i + 1, i] += h[:, i]
    Fall = zsymc.residuals(Z.reshape(-1, n), J).reshape(len(y), n + 1, -1)
    F = Fall[:, 0]
    Jm = np.transpose((Fall[:, 1:] - F[:, None, :]) / h[:, :, None], (0, 2, 1))
    rn = np.linalg.norm(Jm, axis=2)
    _, _, out = zsymc.residuals(y, J, full=True)
    for i in range(len(y)):
        print('%s pt %d: scaled %.2e | unscaled max |F| %.2e | row-gradient norms %.1e .. %.1e | |Da| %.2e |Db| %.2e '
              '|det A0| %.2e | D2k %.2e | k %.2e' % (
                  tag, i, np.linalg.norm(F[i] / rn[i]), np.abs(F[i]).max(), rn[i].min(), rn[i].max(),
                  abs(out['Da'][i]), abs(out['Db'][i]), abs(out['detA0'][i]), abs(2 * out['k'][i, 2]),
                  abs(out['k'][i, 0])), flush=True)


y = Y0.copy()
report(y, 'start')
for rnd in range(4):
    y, resn, ok = lsq.solve(lambda X: zsymc.residuals(X, J), y, iters=40)
    report(y, 'after %d' % (40 * (rnd + 1)))
