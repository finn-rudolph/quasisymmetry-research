"""Generic Z_4 (17 equations, 14 unknowns, expected empty): (1) the four order-4 functions along the traced Z_3
branches (sign changes of each, the minimum over the branch of the largest scaled one); (2) Gauss-Newton least
squares for the full J = 4 system started from branch points: final scaled residual norms."""
import sys, json, glob
import numpy as np
import zj

pts = []
for f in sorted(glob.glob('swarm/M140/lane/runs/zj_seed*_trace*.json')):
    d = json.load(open(f))
    for k, v in d.items():
        pts += [p['z'] for p in v]
Z = np.array(pts)
print('branch points', len(Z), flush=True)
# (1) order-4 functions along the branches, scaled by gradient norms
names = ['D4Xi', 'Re D4M(AAA)', 'Im D4M(AAA)', 'D4L']
F4 = []
for i in range(0, len(Z), 50):
    F, Jm = zj.jacobian(Z[i:i + 50], 4)
    rn = np.linalg.norm(Jm, axis=2)
    F4.append((F / rn)[:, 13:17])
F4 = np.concatenate(F4)
for j, nm in enumerate(names):
    s = np.sign(F4[:, j])
    print('%-12s sign changes along branches %d, min |scaled| %.2e, median %.2e' % (
        nm, int(np.sum(s[1:] != s[:-1])), np.abs(F4[:, j]).min(), np.median(np.abs(F4[:, j]))), flush=True)
print('min over branch points of max_j |scaled F4_j|: %.3e' % np.abs(F4).max(axis=1).min(), flush=True)
# (2) least squares from every 20th branch point
starts = Z[::20]
z, resn, ok = zj.solve(starts, 4, iters=80)
print('least squares J = 4 from %d branch points: converged %d; scaled residual norms: min %.3e median %.3e' % (
    len(starts), ok.sum(), np.min(resn), np.median(resn)), flush=True)
print(np.array2string(np.sort(resn), precision=2), flush=True)
