"""Res_g(D1', D2') in F_P[h] by evaluation at M points + subproduct-tree interpolation (D' = D with guard monomial
removed).  usage: res2.py D1.npz D2.npz OUT.npz"""
import sys, time, random
import numpy as np
from flint import nmod_poly
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M53')
import cert_line as cl
T0 = time.time()
def log(*a): print('[%6.1fs]' % (time.time() - T0), *a, flush=True)


def load_stripped(fn):
    Z = np.load(fn); P = int(Z['P']); D = Z['D']
    nz = np.argwhere(D != 0)
    vh, vg = nz[:, 0].min(), nz[:, 1].min()
    D = D[vh:, vg:]
    nz = np.argwhere(D != 0)
    return P, D[:nz[:, 0].max() + 1, :nz[:, 1].max() + 1].copy()


P, A = load_stripped(sys.argv[1]); P2, B = load_stripped(sys.argv[2]); assert P == P2
da, db = A.shape[1] - 1, B.shape[1] - 1           # g-degrees
tdA = max(a + b for a, b in np.argwhere(A != 0)); tdB = max(a + b for a, b in np.argwhere(B != 0))
bound = tdA * tdB
M = bound + 40
log('g-degrees', da, db, 'total degrees', tdA, tdB, 'Bezout bound', bound, 'points', M)
rng = random.Random(99)
pts = []
seen = set()
lcA = nmod_poly([int(x) for x in A[:, da]], P); lcB = nmod_poly([int(x) for x in B[:, db]], P)
while len(pts) < M:
    a = rng.randrange(1, P)
    if a in seen or int(lcA(a)) == 0 or int(lcB(a)) == 0:
        continue
    seen.add(a); pts.append(a)
pa = np.array(pts, dtype=np.int64)
def evalrows(C):
    K = C.shape[0]
    V = np.ones((M, K), dtype=np.int64)
    for k in range(1, K):
        V[:, k] = V[:, k - 1] * pa % P
    Vhi, Vlo = V >> 16, V & 0xFFFF
    return ((Vhi @ C) % P * 65536 + (Vlo @ C)) % P        # sums: K * 2^47 < 2^63 for K < 2^15
EA = evalrows(A); EB = evalrows(B)
log('evaluated')
vals = []
for k in range(M):
    vals.append(int(nmod_poly(EA[k].tolist(), P).resultant(nmod_poly(EB[k].tolist(), P))))
del EA, EB
log('resultants at points done')
# subproduct tree
X = nmod_poly([0, 1], P)
level = [nmod_poly([(-a) % P, 1], P) for a in pts]
tree = [level]
while len(level) > 1:
    nxt = [level[i] * level[i + 1] if i + 1 < len(level) else level[i] for i in range(0, len(level), 2)]
    tree.append(nxt); level = nxt
Mpoly = tree[-1][0]
dM = Mpoly.derivative()
# remainder tree for dM at the points
rem = [dM % tree[-1][0]]
for lv in range(len(tree) - 2, -1, -1):
    new = []
    for i, node in enumerate(tree[lv]):
        new.append(rem[i // 2] % node)
    rem = new
w = [vals[i] * pow(int(rem[i].coeffs()[0]) if rem[i].degree() >= 0 else 0, -1, P) % P for i in range(M)]
cur = [nmod_poly([wi], P) for wi in w]
for lv in range(0, len(tree) - 1):
    nodes = tree[lv]; nxt = []
    for i in range(0, len(nodes), 2):
        if i + 1 < len(nodes):
            nxt.append(cur[i] * nodes[i + 1] + cur[i + 1] * nodes[i])
        else:
            nxt.append(cur[i])
    cur = nxt
R = cur[0]
log('interpolated: degree', R.degree(), '(bound %d)' % bound)
# check at fresh points
for _ in range(3):
    a = rng.randrange(1, P)
    ea = nmod_poly([int(sum(int(A[i, j]) * pow(a, i, P) for i in range(A.shape[0])) % P) for j in range(A.shape[1])], P)
    eb = nmod_poly([int(sum(int(B[i, j]) * pow(a, i, P) for i in range(B.shape[0])) % P) for j in range(B.shape[1])], P)
    assert int(ea.resultant(eb)) == int(R(a)), 'check failed'
log('checked at 3 fresh points')
np.savez_compressed(sys.argv[3], P=P, R=np.array([int(c) for c in R.coeffs()], dtype=np.int64))
sf = R.factor_squarefree()
log('squarefree decomposition (degree, multiplicity):', [(f.degree(), e) for f, e in sf[1]][:12], 'R(0)==0:', int(R(0)) == 0)
