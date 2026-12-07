# Tropical survey at transversal places (generic numeric constants; NOT a proof, a map).
# pole orders th = (t,c,d,a,u,v,e), pi = 1-k.  D x has pole order th_x+pi if th_x != 0, <= pi-1 if th_x == 0.
import sys, itertools, random
sys.path.insert(0, "../rows")
import numpy as np
import laurent
from laurent import ALL, CHART, CONST
from fractions import Fraction
L = laurent.load("../rows")
random.seed(7)
vals = {k: Fraction(random.randint(2, 97), random.randint(2, 89)) for k in CONST}
def spec(f):
    g = laurent.specialize(f, vals)
    return np.array([ex[:7] for ex in g], dtype=np.int16)
FE = {k: spec(L.field[k]) for k in CHART}
RE = [spec(L.chart[n]) for n in laurent.ROWS]
print("monomials after specialization: field", {k: len(v) for k, v in FE.items()}, "rows", [len(r) for r in RE], flush=True)
sign = int(sys.argv[1]) if len(sys.argv) > 1 else 1      # +1: poles of t, -1: zeros of t
rng = range(-3, 4)
cands = []
for tt in (1, 2, 3):
    for rest in itertools.product(rng, repeat=5):
        cands.append((sign*tt,) + rest)
cands = np.array(cands, dtype=np.int16)                    # (t,c,d,a,u,v)
print("base candidates", len(cands), flush=True)
def maxcount(W, E):
    O = W.astype(np.int32) @ E.T.astype(np.int32)
    M = O.max(axis=1)
    cnt = (O == M[:, None]).sum(axis=1)
    return M, cnt
def ok_field(W, pi, x):
    j = CHART.index(x)
    M, cnt = maxcount(W, FE[x])
    th = W[:, j].astype(np.int32)
    tgt = th + pi
    nz = th != 0
    good_nz = (M == tgt) | ((M > tgt) & (cnt >= 2))
    good_z = (M <= pi - 1) | (cnt >= 2)
    return np.where(nz, good_nz, good_z)
out = []
for pi in range(-3, 5):
    for the in range(-6, 7):
        W = np.concatenate([cands, np.full((len(cands), 1), the, dtype=np.int16)], axis=1)
        keep = np.ones(len(W), dtype=bool)
        for x in ("t", "c", "d", "a", "u", "v", "e"):
            idxs = np.nonzero(keep)[0]
            if len(idxs) == 0: break
            g = ok_field(W[idxs], pi, x)
            keep[idxs[~g]] = False
        idxs = np.nonzero(keep)[0]
        for r in RE:
            if len(idxs) == 0: break
            good = np.zeros(len(idxs), dtype=bool)
            for s in range(0, len(idxs), 4000):
                M, cnt = maxcount(W[idxs[s:s+4000]], r)
                good[s:s+4000] = cnt >= 2
            idxs = idxs[good]
        for i in idxs:
            out.append((pi,) + tuple(int(x) for x in W[i]))
    print("pi", pi, "survivors so far", len(out), flush=True)
with open(f"trop1_{'pole' if sign>0 else 'zero'}.out", "w") as fh:
    for o in out: fh.write(" ".join(map(str, o)) + "\n")
print("total survivors", len(out))
