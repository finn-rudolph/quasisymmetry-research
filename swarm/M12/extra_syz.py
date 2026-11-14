"""Left kernel of the top-two-block matrix T2 modulo the Bianchi syzygies: supports of the extra syzygies.
usage: extra_syz.py N U [mode]"""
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
L = kernel(T[rel].T.copy())            # left kernel on relevant rows (rows of L)
B = Y[:, rel] % P
rB = rank(B)
print(f'leftker {L.shape[0]}, Bianchi rank {rB}')
# classify relevant rows
lab = []
for r in rel:
    m, mo = rowmeta[r]
    lab.append(('R' if m == 5 else '2') + str(sum(mo)) + ('t0' if mo[2] == 0 else 't+'))
lab = np.array(lab)
# extra syzygies: complement of span(B) inside span(L); measure which row classes are needed
for cls in sorted(set(lab)):
    keep = np.where(lab != cls)[0]
    # syzygies not using rows of class cls: leftker of T restricted to the other rows
    dimL = len(keep) - rank(T[rel][keep])
    dimB = rank(B[:, keep]) if False else None
    print(f'  rows of class {cls}: {int((lab == cls).sum())};  leftker without them {dimL}')
# rank of (B + L) restricted to row classes
for cls in sorted(set(lab)):
    sel = np.where(lab == cls)[0]
    print(f'  class {cls}: rank of leftker on it {rank(L[:, sel])}, rank of Bianchi on it {rank(B[:, sel])}, '
          f'rank of [leftker; Bianchi] restricted {rank(np.concatenate([L[:, sel], B[:, sel]]))}')
