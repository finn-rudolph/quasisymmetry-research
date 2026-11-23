# Last updated 2026-11-23 08:59 by the referee of checks without a lane (Claude Opus 5.5)
# referee check: at a census sheet, does the a7 column D_a7 J v add rank to [J | D_(a2..a6) J v]? (q2ms omits beta_a7)
# usage: .venv/bin/python swarm/M77/review/ref_a7col.py TABLE.pkl p h0,g0,a2,...,a7   (TABLE from prior/q2build.py 10)
import sys, pickle
from flint import nmod_mat
tab, p = sys.argv[1], int(sys.argv[2]); y = [int(t) % p for t in sys.argv[3].split(',')]
D = pickle.load(open(tab, 'rb')); NR, NX, NY = len(D['labels']), len(D['xs']), len(D['yv'])
def J_at(y, dm=None):
    M = [[0] * NX for _ in range(NR)]
    for i, j, ye, c in D['J']:
        e = list(ye); cc = c
        if dm is not None:
            if e[dm] == 0: continue
            cc = c * e[dm]; e[dm] -= 1
        t = cc % p
        for k in range(NY): t = t * pow(y[k], e[k], p) % p
        M[i][j] = (M[i][j] + t) % p
    return M
J = J_at(y); Jm = nmod_mat(J, p); X, nul = Jm.nullspace(); v = [int(X[i, 0]) for i in range(NX)]
inv = pow(v[0], -1, p); v = [t * inv % p for t in v]
def Dv(m):
    M = J_at(y, m); return [sum(M[i][j] * v[j] for j in range(NX)) % p for i in range(NR)]
cols = lambda L: nmod_mat([[c[i] for c in L] for i in range(NR)], p).rank()
Jc = [[J[i][j] for i in range(NR)] for j in range(NX)]
D26 = [Dv(m) for m in range(2, NY - 1)]; D7 = Dv(NY - 1); Dhg = [Dv(0), Dv(1)]
print('nullity', nul, 'rank J', cols(Jc), '[J|Da2..a6 v]', cols(Jc + D26), '+a7', cols(Jc + D26 + [D7]),
      '[J|Da2..a6 v|Dhg v]', cols(Jc + D26 + Dhg), '+a7', cols(Jc + D26 + Dhg + [D7]))
