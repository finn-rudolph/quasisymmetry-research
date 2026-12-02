import sys, glob, os
import numpy as np
sys.path.insert(0, 'code')
from r4_test import load, Phi, STATE, CONST, VARS
from r4_chain import unpack, nonkilling
polys = load()
files = sorted(glob.glob(os.path.join(os.environ['TMPDIR'], 'r4', 'pt_complex_seed*_N*.npy')))
best = {}
for f in files:
    b = os.path.basename(f); seed = int(b.split('seed')[1].split('_')[0]); N = int(b.split('_N')[1].split('.')[0])
    if seed not in best or N > best[seed][0]:
        best[seed] = (N, f)
vi = {v: k for k, v in enumerate(VARS)}
for seed, (N, f) in sorted(best.items()):
    x = np.load(f)
    st, cs = unpack(x)
    with np.errstate(all='ignore'):
        ph, S = Phi(polys, st, cs, 20)
    q = np.abs(S[vi['Q0']]); kk = np.abs(S[vi['K0']])
    rq = (q[8] / q[16]) ** (1 / 8) if q[16] > 0 else np.inf
    print("seed %d, point on I_%d: nonK %.2f; radius estimate from Q series ~ %.2f; |Phi_0|=%.2e" % (seed, N, nonkilling(x), rq, abs(ph[0])))
    print("   |Phi_k| (unscaled), k=1..18:", np.array2string(np.abs(ph[1:19]), precision=1, max_line_width=250))
    print("   |Phi_k| r^k / |Phi_0|       :", np.array2string(np.abs(ph[1:19]) * rq ** np.arange(1, 19) / abs(ph[0]), precision=1, max_line_width=250))
