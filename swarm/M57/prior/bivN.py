"""Prior-art measurement for M57: the fixed-support chart-B certificate of (ii-a) as a BIVARIATE object mod one prime.
Series on L vertical lines h0 = a_j (in g0) + one horizontal line g0 = b* (in h0), Pade per line, normalisation of
the per-line denominators by the horizontal line, dense interpolation in h0.  Saves D(h0, g0) mod P and statistics.
usage: biv.py STRUCT ORDERNAME L NV NH OUT.npz [prime_index]"""
import sys, os, json, time, random
from fractions import Fraction
from math import comb
import numpy as np
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M53')
import cert_line as cl
from flint import nmod_mat, nmod_poly
import scipy.sparse as sp

T0 = time.time()
def log(*a): print('[%6.1fs]' % (time.time() - T0), *a, flush=True)

structf, oname, L, NV, NH, outf = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
pidx = int(sys.argv[7]) if len(sys.argv) > 7 else 2
P = cl.PRIMES[pidx]
plane = json.load(open('/home/d92/Code/mhd/swarm/M53/runs/planeB_Q.json'))
polys = []
for r in plane['rows']:
    d = {}
    for es, c in r['terms'].items():
        e = tuple(map(int, es.split(',')))
        d[(e[0], e[1], e[2:] + (0,))] = Fraction(c)
    polys.append(d)
G = {}
for es, c in plane['guard'].items():
    e = tuple(map(int, es.split(',')))
    G[(e[0], e[1], e[2:] + (1,))] = Fraction(c)
G[(0, 0, (0,) * 6)] = Fraction(-1)
polys.append(G)
st = json.load(open(structf))
piv_unk = [(i, tuple(m)) for i, m in st['pivot_unknowns']]
rowpos = {tuple(m): a for a, m in enumerate(st['pivot_monomials'])}
n = len(piv_unk)
one = rowpos[(0,) * 6]
byx = []
for F in polys:
    d = {}
    for (a, b, e), c in F.items():
        d.setdefault(e, {})[(a, b)] = c
    byx.append(d)
ent = []
for c, (i, m) in enumerate(piv_unk):
    for e, bp in byx[i].items():
        mu = tuple(x + y for x, y in zip(m, e))
        if mu in rowpos:
            ent.append((rowpos[mu], c, bp))
amax = max(a for _, _, bp in ent for (a, b) in bp)
bmax = max(b for _, _, bp in ent for (a, b) in bp)
rows = np.array([r for r, _, _ in ent]); cols = np.array([c for _, c, _ in ent])
E = np.zeros((len(ent), amax + 1, bmax + 1), dtype=np.int64)
for j, (_, _, bp) in enumerate(ent):
    for (a, b), q in bp.items():
        E[j, a, b] = cl.mod_coef(q, P)
log('order', oname, 'n', n, 'entries', len(ent), 'entry degrees h <=', amax, 'g <=', bmax, 'P', P)


def series_C(C, N, t0):
    """C: (kmax+1, nent) coefficients of the entries in the line variable u; series of the canonical solution in
    s = u - t0.  Returns X (N x n) or None if A(t0) is singular."""
    kmax = C.shape[0] - 1
    B = []
    for j in range(kmax + 1):
        acc = np.zeros(len(ent), dtype=np.int64)
        for k in range(j, kmax + 1):
            acc = (acc + C[k] * (comb(k, j) * pow(t0, k - j, P) % P) % P) % P
        B.append(acc)
    A0 = np.zeros((n, n), dtype=np.int64)
    np.add.at(A0, (rows, cols), B[0])
    A0 %= P
    try:
        Ai = nmod_mat(A0.tolist(), P).inv()
    except ZeroDivisionError:
        return None
    Ai = np.array(Ai.tolist(), dtype=object).astype(np.int64)
    Ahi, Alo = Ai >> 16, Ai & 0xFFFF
    rr = np.concatenate([rows] * kmax)
    cc = np.concatenate([cols + n * (j - 1) for j in range(1, kmax + 1)])
    vv = np.concatenate(B[1:])
    Bc = sp.coo_matrix((vv, (rr, cc)), shape=(n, n * kmax)).tocsr()
    Bc.sum_duplicates(); Bc.data %= P
    Bhi, Blo = Bc.copy(), Bc.copy()
    Bhi.data, Blo.data = Bc.data >> 16, Bc.data & 0xFFFF
    X = np.zeros((N + kmax, n), dtype=np.int64)
    e = np.zeros(n, dtype=np.int64); e[one] = 1
    X[kmax] = cl._split_dot(Ahi, Alo, e, P)
    for j in range(1, N):
        stack = X[j:j + kmax][::-1].reshape(-1)
        rhs = cl._split_dot(Bhi, Blo, stack, P)
        X[kmax + j] = cl._split_dot(Ahi, Alo, (P - rhs) % P, P)
    return X[kmax:]


def line(C, N, rng):
    while True:
        t0 = rng.randrange(1, P)
        X = series_C(C, N, t0)
        if X is not None:
            break
    Pp, Dc, Cm, degs = cl.per_prime_series(dict(P=P, t0=t0, ser=X), 12)
    return Dc, Cm, degs


rng = random.Random(4242 + pidx)
# horizontal line g0 = bs (variable h0)
bs = rng.randrange(1, P)
bpw = np.array([pow(bs, k, P) for k in range(bmax + 1)], dtype=np.int64)
Ch = np.zeros((amax + 1, len(ent)), dtype=np.int64)
for k in range(bmax + 1):
    Ch = (Ch + (E[:, :, k].T * bpw[k]) % P) % P
Dh, Cmh, degh = line(Ch, NH, rng)
Dh_poly = nmod_poly(Dh, P)
log('horizontal line g0 = b*: deg D', len(Dh) - 1, 'deg num <=', Cmh.shape[0] - 1, 'pade degs', degh)
# vertical lines
avals, Dl, Cl = [], [], []
tl = time.time()
for j in range(L):
    a = rng.randrange(1, P)
    apw = np.array([pow(a, k, P) for k in range(amax + 1)], dtype=np.int64)
    Cv = np.zeros((bmax + 1, len(ent)), dtype=np.int64)
    for k in range(amax + 1):
        Cv = (Cv + (E[:, k, :].T * apw[k]) % P) % P
    Dc, Cm, degs = line(Cv, NV, rng)
    lam = int(Dh_poly(a)) * pow(int(nmod_poly(Dc, P)(bs)), -1, P) % P
    avals.append(a); Dl.append([c * lam % P for c in Dc]); Cl.append((Cm * lam) % P)
    if j == 0:
        log('first vertical line: deg_g D', len(Dc) - 1, 'deg_g num <=', Cm.shape[0] - 1, 'pade degs', degs,
            'time per line %.2f s' % (time.time() - tl))
log('vertical lines done: %d lines, %.1f s (%.2f s per line); deg_g D on lines: %s' % (
    L, time.time() - tl, (time.time() - tl) / L, sorted(set(len(d) - 1 for d in Dl))))
Kg = max(max(len(d) for d in Dl), max(c.shape[0] for c in Cl))
DV = np.zeros((L, Kg), dtype=np.int64)
for j, d in enumerate(Dl):
    DV[j, :len(d)] = d
NVv = np.zeros((L, Kg, n), dtype=np.int64)
for j, c in enumerate(Cl):
    NVv[j, :c.shape[0], :] = c
Vm = np.ones((L, L), dtype=np.int64)
av = np.array(avals, dtype=np.int64)
for k in range(1, L):
    Vm[:, k] = Vm[:, k - 1] * av % P
Vi = np.array(nmod_mat(Vm.tolist(), P).inv().tolist(), dtype=object).astype(np.int64)
Vhi, Vlo = Vi >> 16, Vi & 0xFFFF
Dco = cl._split_dot(Vhi, Vlo, DV, P)                     # (L [h-degree], Kg [g-degree])
Nco = cl._split_dot(Vhi, Vlo, NVv.reshape(L, -1), P).reshape(L, Kg, n)
def stats(A):
    nz = np.argwhere(A != 0)
    if len(nz) == 0:
        return dict(nnz=0)
    return dict(nnz=int(len(nz)), degh=int(nz[:, 0].max()), degg=int(nz[:, 1].max()), tot=int((nz[:, 0] + nz[:, 1]).max()),
                low=int((nz[:, 0] + nz[:, 1]).min()), vh=int(nz[:, 0].min()), vg=int(nz[:, 1].min()))
sd = stats(Dco)
log('D(h0,g0) mod P:', sd)
nzu = [i for i in range(n) if Nco[:, :, i].any()]
sn = [stats(Nco[:, :, i]) for i in nzu]
tot = sum(s['nnz'] for s in sn)
log('numerators: %d non-zero unknowns, %d non-zero coefficients (plus D: %d); max degh %d, degg %d, total %d' % (
    len(nzu), tot, sd['nnz'], max(s['degh'] for s in sn), max(s['degg'] for s in sn), max(s['tot'] for s in sn)))
dense = sum(1 for a in range(sd['degh'] + 1) for b in range(sd['degg'] + 1) if a + b <= sd['tot'])
log('dense count for D box (degh, degg, tot): %d monomials; actual nnz of D: %d' % (dense, sd['nnz']))
np.savez_compressed(outf, P=P, D=Dco, nzu=np.array(nzu), N=Nco[:, :, nzu], piv=np.array([[i] + list(m) for i, m in piv_unk]))
log('saved', outf)
