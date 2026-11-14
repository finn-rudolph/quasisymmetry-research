"""Representatives of leftker(T2) modulo Bianchi: row supports, by equation and monomial (t-power).
usage: extra_syz2.py N U [mode]"""
import sys
import numpy as np
from m12lib import build, rank, kernel, rref, jets_from, seed_background, random_background, P
from bianchi import build_Y

N = int(sys.argv[1]); U = tuple(sys.argv[2]); mode = sys.argv[3] if len(sys.argv) > 3 else 'seed'
rng = np.random.default_rng(31)
jets = jets_from(seed_background(N, 'A')) if mode == 'seed' else jets_from(random_background(N + 3, rng))
M, meta, rowmeta = build(jets, N, U)
deg = np.array([sum(m[1]) for m in meta])
Y, outs = build_Y(jets, N, rowmeta, N - 3)
cols = np.where(deg >= N - 1)[0]
T = M[:, cols]
rel = np.where(T.any(axis=1))[0]
L = kernel(T[rel].T.copy())
B = Y[:, rel] % P
# order relevant rows: put Ray rows of degree N-1 last, then reduce [B; L] to find representatives outside span(B)
r_B = rank(B)
stack = np.concatenate([B, L])
r, piv, R = rref(stack.T.copy())     # column space of stack^T = span of rows
extra = [i - B.shape[0] for i in piv if i >= B.shape[0]]
print('extra representatives:', len(extra))
# echelon form of the extra part modulo B: reduce L rows against B by eliminating on a pivot set of B
Bk = rref(B.copy())
rB, pivB, RB = Bk
Lr = L.copy() % P
for i, pc in enumerate(pivB):
    f = Lr[:, pc].copy()
    Lr = (Lr - f[:, None] * RB[i][None, :]) % P
rr, pivL, RL = rref(Lr)
print('rank of L mod B:', rr)
for i in range(rr):
    nz = np.nonzero(RL[i])[0]
    sup = {}
    for c in nz:
        m, mo = rowmeta[rel[c]]
        key = ('R' if m == 5 else f'e{m}') + f'd{sum(mo)}'
        sup.setdefault(key, set()).add(mo[2])
    print(f'  syz {i}: ' + ', '.join(f'{k}:t^{sorted(v)}' for k, v in sorted(sup.items())))
