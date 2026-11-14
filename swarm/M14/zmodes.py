"""z-structure of the first-order deformations at the translation-invariant point (M14; uses symtest2's cached kernel).
Prints dim{delta in T : d_z^k dn = 0 on (L-k)-jets} for k = 1, 2, 3."""
import sys
import numpy as np
from tj import Cols, kernel, rank, rref, P, Jet
SC = '/tmp/claude-1000/-home-d92-Code-mhd/0e6a3276-44be-4af9-8274-8821eef5b649/scratchpad'
M, L = int(sys.argv[1]), int(sys.argv[2])
N = M + 3
K = np.load(f'{SC}/kerz_M{M}_P{P}.npy')
colsL = Cols([-1] + list(range(0, L + 1)))
r, piv, R = rref(K[:colsL.n, :].T.copy())
Tb = R[:r, :].T % P
for k in (1, 2, 3):
    ck = Cols([-1] + list(range(0, L + 1 - k)))
    isn = np.array([w == 'n' for (w, c, m) in ck.items])
    D = []
    for j in range(r):
        Jd = Jet(N)
        colsL.write(Jd, Tb[:, j])
        Jz = Jet(N)
        Jz.n = list(Jd.n)
        for _ in range(k):
            Jz.n = [c.d(2) for c in Jz.n]
        D.append(ck.read(Jz)[isn])
    D = np.array(D).T % P
    print(f'k={k}: rank of d_z^{k} dn over T: {rank(D.copy())}  -> dim{{d_z^{k} dn = 0}} = {r - rank(D.copy())} of {r}')
