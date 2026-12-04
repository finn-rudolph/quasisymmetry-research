"""Generic real Z_4 by least squares (lsq.py, backtracking) from every 10th traced Z_3 arc point; saves results."""
import json, glob
import numpy as np
import zj, lsq

pts = []
for f in sorted(glob.glob('swarm/M140/lane/runs/zj_seed1_trace*.json')):
    for k, v in json.load(open(f)).items():
        pts += [p['z'] for p in v]
Z = np.array(pts)[::10]
print('starts', len(Z), flush=True)
z, resn, ok = lsq.solve(lambda X: zj.residuals(X, 4), Z, iters=150, log=lambda s: print(s, flush=True))
F, dg = zj.residuals(z, 4, full=True)
order = np.argsort(resn)
for i in order[:10]:
    print('res %.2e D2k %+.3e |Da| %.2e hF %+.4f |z| %.1f sym %.2e' % (resn[i], dg['D2k'][i], dg['Da'][i], dg['hF'][i],
          np.linalg.norm(z[i]), np.abs(z[i][[1, 2, 5, 6, 10, 12]]).max()), flush=True)
json.dump(dict(z=z.tolist(), res=resn.tolist(), ok=ok.tolist()), open('swarm/M140/lane/runs/z4_ls.json', 'w'))
