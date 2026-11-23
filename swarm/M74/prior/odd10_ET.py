"""M74 prior-art check, step 4: M40's criterion one stage up, (R_A^(10)): v(y) not in Pi10(y), at a known E_T jet.

Pi10 is contained in Pi9 (the stage <= 9 rows do not see the level-9 odd columns), so the stage-10 analogue of E_T lies
over E_T. At an E_T jet y (rank C' = 4, v in Pi9; M70) the six stage-8/9 core rows fix w uniquely; the nine stage-10
core rows are then affine in the coordinates the stage-9 jet leaves free (the five free even coordinates e7_4, e8_0,
e8_2, e8_5, e8_6 and the level-9 even coordinates e9_*). Question: is there a value of these free coordinates with
v(y) in Pi10(y)? (A linear system; affinity is checked at a random point.)
Uses M63's Slice (swarm/M63/m63lib.py) for the invariant stage-9 jets; RUN FROM THE ROOT OF A SCRATCH COPY of the
repository (m63lib writes temporary files into swarm/M63/work), as M73 did. Reads $M74_TMP/core10_slice_p<p>.pkl written
by odd10_staircase.py p slice h g s at the same slice.
usage: odd10_ET.py p h g s nr2 ni2
"""
import sys, os, time, pickle, random
ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M63'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
import numpy as np
import m63lib as L
from m63lib import mp, modp
from m40_engine import rref

TMP = os.environ.get('M74_TMP', '/tmp')
p = int(sys.argv[1]); h, g, s = sys.argv[2:5]; nr2_t, ni2_t = int(sys.argv[5]), int(sys.argv[6])
t0 = time.time()
sl = L.Slice(p, h, g, s)
hh, gg, ss = [modp(a, p) for a in sl.hgs]
d = pickle.load(open(os.path.join(TMP, 'core10_slice_p%d.pkl' % p), 'rb'))
assert d['names'] == sl.names10, 'core pickle from another build'
core = d['core']; names = d['names']; nv = len(names)
st = d['stages']
r9 = [i for i in range(len(core)) if st[i] <= 9]; r10 = [i for i in range(len(core)) if st[i] == 10]
print('core rows: stage<=9 %s, stage 10 %s' % ([d['left'][i] for i in r9], [d['left'][i] for i in r10]), flush=True)
rk = lambda X: len(rref(np.array(X, dtype=np.int64) % p, p)[1])


def kint(x):
    return int(str(x)) % p


ob = None
for o in sl.orbits:
    if o.deg != 1:
        continue
    v0 = sl.point(o)
    q = kint(mp.eval_poly(sl.q, sl.B['names'], {**v0, 'zz': o.K(0)}, o.K))
    r = kint(mp.eval_poly(sl.r, sl.B['names'], {**v0, 'zz': o.K(0)}, o.K))
    if (q * pow(2, -1, p) % p, (-r) * pow(2, -1, p) % p) == (nr2_t, ni2_t):
        ob, qv = o, q
assert ob is not None, 'E_T jet not found'
a = (qv + 4 * hh * ss) % p; b = (-qv + (gg - 4 * hh) * ss) % p
print('E_T jet found (degree-1 orbit, nr2 = %d, ni2 = %d); v = (%d, %d), v1 + v2 = g s: %s' % (
    nr2_t, ni2_t, a, b, (a + b - gg * ss) % p == 0), flush=True)
free = list(sl.free); e9 = [n for n in names if n.startswith('e9_')]
dirs = free + e9


def core_at(fv, e9v):
    vals = sl.point(ob, fv)
    vv = [0] * nv
    for k, n in enumerate(names):
        vv[k] = kint(vals[n]) if n in vals else e9v.get(n, 0) % p
    X = np.zeros((len(core), 6), dtype=np.int64)
    for i, row in enumerate(core):
        for j, ent in enumerate(row):
            acc = 0
            for m, c in ent.items():
                t = c
                for k, e in enumerate(m):
                    if e:
                        t = t * pow(vv[k], e, p) % p
                acc += t
            X[i, j] = acc % p
    return X


rng = random.Random(43)
f0 = {n: rng.randrange(p) for n in free}; g0 = {n: rng.randrange(p) for n in e9}
X0 = core_at(f0, g0)
D = []
for n in dirs:
    f1 = dict(f0); g1 = dict(g0)
    (f1 if n in free else g1)[n] = ((f1 if n in free else g1)[n] + 1) % p
    D.append((core_at(f1, g1) - X0) % p)
lam = {n: rng.randrange(p) for n in dirs}
f2 = {n: (f0[n] + lam[n]) % p for n in free}; g2 = {n: (g0[n] + lam[n]) % p for n in e9}
pred = (X0 + sum(lam[n] * D[k] for k, n in enumerate(dirs))) % p
print('core affine in the free coordinates and e9 (random check): %s; directions that change the core: %s; '
      'stage<=9 core rows independent of them: %s' % (
          bool(np.all(pred == core_at(f2, g2) % p)), [n for k, n in enumerate(dirs) if D[k].any()],
          all(not D[k][r9].any() for k in range(len(dirs)))), flush=True)
C9 = X0[r9][:, :4]; c9v = (a * X0[r9][:, 4] + b * X0[r9][:, 5]) % p
print('stage<=9 core at the jet: rank C\' %d, rank [C\' | c_v] %d (v in Pi9: %s); rank of the 6 x 6 core %d' % (
    rk(C9), rk(np.hstack([C9, c9v[:, None]])), rk(C9) == rk(np.hstack([C9, c9v[:, None]])), rk(X0[r9])), flush=True)
aug = np.hstack([C9, ((-c9v) % p)[:, None]]) % p
R, piv = rref(aug.copy(), p)
assert piv == [0, 1, 2, 3], piv
w = [int(R[i, 4]) for i in range(4)]
x = np.array(w + [a, b], dtype=np.int64)
assert not ((X0[r9] @ x) % p).any()
res0 = (X0[r10] @ x) % p
A = np.array([[(D[k][i] @ x) % p for k in range(len(dirs))] for i in r10], dtype=np.int64) % p
rA = rk(A); rAb = rk(np.hstack([A, ((-res0) % p)[:, None]]))
print('stage-10 core rows at (w, v), affine in the %d free directions: residual at the base %s; rank A %d, rank [A | -r0] '
      '%d -> some free value puts v in Pi10: %s' % (len(dirs), [int(t) for t in res0], rA, rAb, rA == rAb), flush=True)
for t in range(2):
    fr = {n: rng.randrange(p) for n in free}; gr = {n: rng.randrange(p) for n in e9}
    Xr = core_at(fr, gr)
    rC = rk(Xr[:, :4]); rM = rk(Xr)
    print('random free values %d: rank core C %d, rank core %d, dim Pi10 %d' % (t, rC, rM, 2 - (rM - rC)), flush=True)
print('done (%.1fs)' % (time.time() - t0), flush=True)
