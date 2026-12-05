"""M141 referee: the p-curvature identity behind the characteristic-p leftovers.

Claim (proof in REVIEW.md): if X^[p](y0) = lam X(y0) at a point y0 (X^[p] = X^p, a derivation in characteristic p),
then the Hurwitz jets N_n = (X^n f)(y0) satisfy N_(n+p) = lam N_(n+1) for every n >= 0. So on that locus (3
conditions on Fix: both vectors lie in the 4-dim odd space) the whole system N_0 = N_2 = ... = 0 reduces to the
(p+1)/2 even conditions of order < p, and V mod p has dimension >= 12 - 3 - (p+1)/2 = (17 - p)/2 there.

Test: random F_p-points of Fix x constants; keep those with X^[p](y0) parallel to X(y0) (about 1 in p^3); check the
identity for n = 0 .. K - p; as a control, check that it fails at points where the vectors are not parallel.
Usage: pcurv_identity.py p npts K [seed]
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lane'))
import field  # noqa: E402

p, npts, K = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 7
rng = np.random.default_rng(seed)
F = field.Field(p)
keys = ['k0', 'P1', 'T0', 'nu', 'b20', 'b02', 'I2', 'pp', 'c30', 'c12', 'j2', 'I4']
b = rng.integers(0, p, size=(npts, 12))
for j in (0, 2, 3):
    b[:, j] = rng.integers(1, p, size=npts)
npar = nok = nbad = ctrl_fail = ctrl_n = 0
CH = 1000
for j in range(npts):
    if j % CH == 0:
        bb = b[j:j + CH]
        C = {k: bb[:, keys.index(k)] for k in field.CONST}
        xi, Kj, PP, TT = F.run(bb[:, 0], bb[:, 1], bb[:, 2], C, K)
    jj = j
    j = j % CH
    v1 = [int(Kj[2, j]), int(PP[1, j]), int(PP[3, j]), int(TT[2, j])]
    vp = [int(Kj[p + 1, j]), int(PP[p, j]), int(PP[p + 2, j]), int(TT[p + 1, j])]
    if not any(v1):
        continue
    i0 = next(i for i in range(4) if v1[i])
    lam = vp[i0] * pow(v1[i0], -1, p) % p
    par = all((vp[i] - lam * v1[i]) % p == 0 for i in range(4))
    ident = all((int(xi[n + p, j]) - lam * int(xi[n + 1, j])) % p == 0 for n in range(0, K - p + 1))
    if par:
        npar += 1
        nok += ident
        nbad += not ident
    elif ctrl_n < 200:
        ctrl_n += 1
        ctrl_fail += not ident
    j = jj
print('p = %d, %d random points, jets to order %d (seed %d)' % (p, npts, K, seed))
print('parallel points: %d; identity N_(n+p) = lam N_(n+1) for all n <= %d holds at %d, fails at %d'
      % (npar, K - p, nok, nbad))
print('control (non-parallel points, same lam from one component): identity fails at %d of %d' % (ctrl_fail, ctrl_n))
