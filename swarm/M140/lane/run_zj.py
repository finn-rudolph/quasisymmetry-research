"""Driver: staged search for real points of Z_1, Z_2, Z_3; signs of D^2 k; symmetric vs non-symmetric points."""
import sys, time, json
import numpy as np
import zj

n = int(sys.argv[1]); seed = int(sys.argv[2]); Jmax = int(sys.argv[3]) if len(sys.argv) > 3 else 3
iters = int(sys.argv[4]) if len(sys.argv) > 4 else 60
rng = np.random.default_rng(seed)
z = zj.random_starts(rng, n)
SYM = [1, 2, 5, 6, 10, 12]          # Re g, Re Q, Im Q1, J, omG, lFG vanish on Fix x symmetric constants
rows = []
for J in range(1, Jmax + 1):
    t0 = time.time()
    z, resn, ok = zj.solve(z, J, iters=iters)
    F, dg = zj.residuals(z, J, full=True)
    sym = np.abs(z[:, SYM]).max(axis=1)
    print('=== J = %d: converged %d / %d (%.1f s)' % (J, ok.sum(), len(z), time.time() - t0), flush=True)
    npos = nneg = 0
    for i in np.nonzero(ok)[0]:
        chk = max(max(c[i] for c in ch[:3]) for ch in dg['checks'])
        print('  res %.0e D2k %+.4e D3k %+.3e k %.3f hF %+.4f |Da| %.1e det %.1e sym %.1e mixed %.0e' % (
            resn[i], dg['D2k'][i], dg['D3k'][i], dg['k'][i], dg['hF'][i], dg['Da'][i], dg['detA0'][i], sym[i], chk), flush=True)
        rows.append(dict(J=J, seed=seed, z=z[i].tolist(), D2k=float(dg['D2k'][i]), D3k=float(dg['D3k'][i]),
                         sym=float(sym[i]), res=float(resn[i]), mixed=float(chk), Da=float(dg['Da'][i])))
    s = dg['D2k'][ok]
    nsym = sym[ok] < 1e-8
    print('  D2k > 0: %d, < 0: %d (non-symmetric: +%d -%d; symmetric: +%d -%d)' % (
        (s > 0).sum(), (s < 0).sum(), ((s > 0) & ~nsym).sum(), ((s < 0) & ~nsym).sum(),
        ((s > 0) & nsym).sum(), ((s < 0) & nsym).sum()), flush=True)
    if not ok.any():
        break
    z = z[ok]
json.dump(rows, open('swarm/M140/lane/runs/zj_seed%d.json' % seed, 'w'))
