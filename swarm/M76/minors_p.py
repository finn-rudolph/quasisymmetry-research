# Last updated 2026-11-23 08:52 by M76 (Claude Opus 5.5)
"""Mod-p measurement: Macaulay matrix A_K(tau) over Z[tau] (rows A2^k * row_i, integer-scaled), r = generic rank.
For several random choices (I, J) of an r x r minor nonsingular at a random tau*, det A[I, J](tau) mod p by
evaluation/interpolation (degree bound = sum of row tau-degrees); the gcd of these dets (tau removed) is a
superset of the tau0 where rank A_K(tau0) < r. At its F_p-roots: membership of every e_(0, u_m) in rowspace A_K(tau0).
usage: minors_p.py line K nminors [p=65521] [seed=1]"""
import sys, random, time
sys.path.insert(0, 'swarm/M76')
import m76lib
def LOAD(line, lmax=11):
    if line.startswith('raw:'): return m76lib.load_raw(line[4:], lmax)
    if line.startswith('chart:'): return m76lib.load_chart_line(line[6:])
    return m76lib.load_line(line, lmax)
from math import lcm
from flint import nmod_mat, nmod_poly
line = sys.argv[1]; K = int(sys.argv[2]); NM = int(sys.argv[3])
P = int(sys.argv[4]) if len(sys.argv) > 4 else 65521; seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
d, ucols, N = LOAD(line)
hk, uk = m76lib.columns(N); keys = hk + uk; kidx = {k: i for i, k in enumerate(keys)}
dA = m76lib.a2deg(N); ne = K + dA + 1; nc = ne * len(keys)
# integer rows: {col: {i_tau: int}}
rows = []; rdeg = []
for r in N:
    L = lcm(*[c.denominator for f in r.values() for c in f.values()])
    base = {}
    for k, f in r.items():
        for (i, j), c in f.items():
            base.setdefault((j, kidx[k]), {})[i] = int(c * L)
    for kk in range(K + 1):
        rows.append({(e + kk) * len(keys) + c: f for (e, c), f in base.items()})
        rdeg.append(max(i for f in base.values() for i in f))
nr = len(rows)
def evalrows(t, sel_rows=None, sel_cols=None):
    sr = sel_rows if sel_rows is not None else range(nr)
    cmap = {c: jj for jj, c in enumerate(sel_cols)} if sel_cols is not None else None
    M = nmod_mat(len(sr), len(sel_cols) if sel_cols is not None else nc, P)
    tp = [pow(t, i, P) for i in range(max(rdeg) + 1)]
    for ii, i in enumerate(sr):
        for c, f in rows[i].items():
            if cmap is not None:
                if c not in cmap: continue
                cc = cmap[c]
            else: cc = c
            M[ii, cc] = sum(v * tp[e] for e, v in f.items()) % P
    return M
rnd = random.Random(seed)
ts = rnd.randrange(2, P)
M = evalrows(ts); r = M.rank()
print('line %s K=%d: A is %d x %d, rank %d at tau*=%d; u=%s; p=%d' % (line, K, nr, nc, r, ts, ucols, P), flush=True)
def pivcols(Mx):
    R, rk = Mx.rref(); piv = []
    for i in range(rk):
        for j in range(Mx.ncols()):
            if int(R[i, j]) != 0: piv.append(j); break
    return piv
def interp(xs, ys):
    # Newton interpolation mod P
    n = len(xs); c = list(ys)
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            c[i] = (c[i] - c[i - 1]) * pow((xs[i] - xs[i - j]) % P, -1, P) % P
    poly = nmod_poly([c[-1]], P)
    for i in range(n - 2, -1, -1):
        poly = poly * nmod_poly([(-xs[i]) % P, 1], P) + c[i]
    return poly
dets = []
for s in range(NM):
    t1 = time.time()
    perm = list(range(nr)); rnd.shuffle(perm)
    MT = nmod_mat(nc, nr, P)
    Mp = evalrows(ts, perm)
    # independent rows: pivot columns of the transpose
    T = Mp.transpose(); I = [perm[j] for j in pivcols(T)]
    assert len(I) == r
    cperm = list(range(nc)); rnd.shuffle(cperm)
    MI = evalrows(ts, I, cperm); J = [cperm[j] for j in pivcols(MI)]
    assert len(J) == r
    D = sum(rdeg[i] for i in I)
    xs = list(range(1, D + 2)); ys = [int(evalrows(x, I, J).det()) for x in xs]
    f = interp(xs, ys)
    v = 0
    while v <= f.degree() and int(f[v]) == 0: v += 1
    dets.append(f)
    print('  minor %d: det degree %d (bound %d), ord_tau %d; %.1fs' % (s, f.degree(), D, v, time.time() - t1), flush=True)
g = dets[0]
for f in dets[1:]: g = g.gcd(f)
fac = [(h, e) for h, e in (g.factor()[1] if g.degree() > 0 else []) if not (h.degree() == 1 and int(h[0]) == 0)]
print('gcd of the %d dets (tau removed): degree %d, factors %s' % (NM, sum(h.degree() * e for h, e in fac), sorted((h.degree(), e) for h, e in fac)), flush=True)
for h, e in fac:
    if h.degree() != 1: continue
    t0 = (-int(h[0])) * pow(int(h[1]), -1, P) % P
    A0 = evalrows(t0); rk0 = A0.rank(); oks = []
    for u in uk:
        A1 = nmod_mat(nr + 1, nc, P)
        for i in range(nr):
            for c in range(nc): A1[i, c] = int(A0[i, c])
        A1[nr, kidx[u]] = 1
        oks.append(A1.rank() == rk0)
    print('   F_p-root tau0=%d: rank A(tau0) = %d, e_u in row space: %s' % (t0, rk0, oks), flush=True)
