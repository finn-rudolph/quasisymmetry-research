"""M300: the Q(0) -> 0 valleys (boundary.py), unscaled.  Along the valley of end point [0] (and [1]) of scanA_B,
print for each fixed bet: the unscaled |xi_2m| (m = 1..10) at the minimiser, their gradient norms, and the series
radius indicator |X_Q[n]|^(1/n) (the Taylor coefficients of Q(tau)).  If the unscaled conditions tend to 0 with bet
while the solution stays regular, the valley ends at an orbit through Q = 0 with Xi_4 constant (outside the chart);
if they blow up and only the ratios vanish, the valley is an artefact of the singular chart.
Usage: swarm/sw run M300 swarm/M300/code/boundary2.py
"""
import sys

import numpy as np

sys.path.insert(0, 'swarm/M300/code')
import boundary as B  # noqa: E402  (runs nothing at import beyond its own loop guard)
import eng  # noqa: E402
import lm as L  # noqa: E402

np.set_printoptions(linewidth=170, precision=2)
for ci in (0, 1):
    w = np.array(B.C[ci]['w'][:8])
    v = np.delete(w, 1)
    b0 = w[1]
    print('end point [%d]: w = %s' % (ci, np.array2string(w, precision=6)))
    for f in (8, 2, 0.5, 0.125, 1 / 32):
        bet = b0 * f
        v, res = B.minimise(v, bet)
        wf = np.insert(v, 1, bet)[None]
        z = np.concatenate([np.ones((1, 1)), wf], axis=1)
        X, xi, aux = eng.series_np(z, 20)
        r = xi[0, 2::2]
        Jm = B.J7(v[None], bet)[0]
        gn = np.sqrt(np.sum(Jm**2, axis=1))
        q = np.abs(X[4, 0, 1:])            # Q = i bp(tau); bp series
        rad = [q[n - 1]**(-1.0 / n) if q[n - 1] > 0 else np.inf for n in (5, 10, 15, 20)]
        print('   bet = %+.2e: scaled residual %.1e; max |xi_2m| %.2e, max |grad| %.2e; |xi_2|..|xi_8| = %s; radius estimates of Q %s'
              % (bet, res, np.max(np.abs(r)), np.max(gn), np.abs(r[:4]), np.array2string(np.array(rad), precision=3)), flush=True)
