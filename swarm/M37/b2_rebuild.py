"""M37 b2: rebuild full stage-9 jets from M36's samples (runs/samp_A.npz stores only the levels <= 5 of each point):
levels <= 5 are set from the sample, levels 6..9 by M36's staged least squares + Gauss-Newton (no random kernel part).
Keeps the points that converge, have nullity 26 and pass the guards; option --ell keeps elliptic second jets only.
usage: b2_rebuild.py samples.npz out.npz [--ell] [--max N]"""
import sys
sys.path.insert(0, 'swarm/M36')
import numpy as np
from jetlib import Solver

src, out = sys.argv[1], sys.argv[2]
ell = '--ell' in sys.argv
nmax = int(sys.argv[sys.argv.index('--max') + 1]) if '--max' in sys.argv else 10 ** 9
dat = np.load(src)
Q = dat['Q'].real; LOW = dat['LOW'].real; keep = dat['keep']
P, T, u11, u12, u21 = Q.T
s2 = (u12 + u21) / 2
x = P + u11; y = T + u12
detQ = -y * (T + u21) - x ** 2
good = (np.abs(y) > 1e-2) & (u11 ** 2 + s2 ** 2 > 1e-4) & (np.abs(P) + np.abs(u11) > 1e-2)
if ell:
    good &= detQ > 0
idx = np.nonzero(good)[0][:nmax]
sv = Solver(9, 'k')
rng = np.random.default_rng(0)
Xs = []
for i in idx:
    X = sv.S.zero(); X[keep] = LOW[i]
    X, f, log, ok = sv.staged(rng, amp=0.0, X=X, n0=6)
    if not ok:
        print('sample %d: failed (%s)' % (i, log)); continue
    X = sv.polish(X)
    d = sv.describe(X)
    q = sv.S.second_jet(X)
    drift = np.abs(np.array(q[:5]) - Q[i]).max()
    print('sample %d: residual %.1e, nullity %d, drift of the second jet %.1e, det Q %+.4f' % (i, np.abs(sv.res(X)).max(), d['null'], drift, detQ[i]), flush=True)
    if d['null'] == 26:
        Xs.append(X)
np.savez_compressed(out, X=np.array(Xs))
print('saved %d jets to %s' % (len(Xs), out))
