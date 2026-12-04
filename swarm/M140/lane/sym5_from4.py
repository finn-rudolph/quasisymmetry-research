"""From each real Z_4^sigma point (runs/sym4_all_mp.json), least squares for Z_5^sigma and Z_6^sigma (real
symmetric, 9 and 12 equations in 8 unknowns). Prints residual floors and where the iterates go."""
import json
import numpy as np
import zsym, lsq

pts = json.load(open('swarm/M140/lane/runs/sym4_all_mp.json'))
Y = np.array([[float(v) for v in p['y']] for p in pts])
for J in (5, 6):
    y, resn, ok = lsq.solve(lambda X: zsym.residuals(X, J), Y.copy(), iters=200)
    Fm, Fa, dg = zsym.residuals(y, J, full=True)
    print('=== J = %d' % J, flush=True)
    for i in range(len(Y)):
        print('  start %d: res %.3e conv %s |dy| %.2e D2k %+.4f hF %+.4f |Da| %.2f y %s' % (
            i, resn[i], ok[i], np.abs(y[i] - Y[i]).max(), dg['D2k'][i], dg['hF'][i], dg['Da'][i],
            np.array2string(y[i], precision=4)), flush=True)
    json.dump(dict(J=J, y=y.tolist(), res=resn.tolist(), ok=ok.tolist()),
              open('swarm/M140/lane/runs/sym5_from4_J%d.json' % J, 'w'))
