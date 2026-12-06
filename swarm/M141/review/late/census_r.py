"""M141: the stellarator-symmetric pressure census mod p (level <= 4, all symmetric constants), on M23's chart.

Coordinates (P-coordinates, see jets.py): grid G = (k0, T0, nu) in (F_p^*)^3, (P1, P3) in F_p^2,
(b20, b02, I2, pp) in F_p^4; unknowns u = (c30, c12, j2, I4, P5).
Stage 1 (grid, matrix products as in M132's census): N_0, C_0, N_2, C_2 are affine in u (C_2 = T0 P5 + ...):
batched elimination mod p gives the affine solution set of u at every grid point; N_4 (affine in lam and in P5,
with lam*P5 terms) is then evaluated on every F_p-point of that set. Every F_p-point of {N_0 = N_2 = N_4 = 0} with
k0 T0 nu != 0 appears exactly once as (grid point, u) with C_0 = C_2 = 0, P3, P5 the flow's jets.
Stage 2: the Killing test (X(y0) = 0) and, for the non-Killing survivors, the online Hurwitz series (field.py) of
Xi-hat along the flow, with progressive filtering at N_6, N_8, ..., N_K; consistency checks against stage 1
(P'''(s0) = P3, P^(5)(s0) = P5, N_0 = N_2 = N_4 = 0 from the other code path).

Usage: census.py --p 7 [--K 24] [--slice i --nslices n] [--bchunk 49] [--out file.json]
"""
import argparse
import json
import os
import pickle
import resource
import sys
import time
from collections import defaultdict, Counter
from itertools import product
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parents[2] / 'lane'   # M141 late referee: a restricted copy of lane/census.py
sys.path.insert(0, str(HERE))

ap = argparse.ArgumentParser()
ap.add_argument('--p', type=int, default=7)
ap.add_argument('--K', type=int, default=24, help='Hurwitz to order K at the non-Killing survivors')
ap.add_argument('--slice', type=int, default=0)
ap.add_argument('--nslices', type=int, default=1)
ap.add_argument('--bchunk', type=int, default=49)
ap.add_argument('--k0', type=int, default=0, help='restrict the grid to this k0 (0: all k0 in F_p^*)')
ap.add_argument('--hbatch', type=int, default=4000)
ap.add_argument('--out', default=None)
ap.add_argument('--jets', default=str(HERE / 'scratch' / 'jets_M4.pkl'))
ap.add_argument('--levels', type=int, default=4, help='symbolic filters N_6.. N_(2 levels) in stage 1 (<= M of the jets)')
ap.add_argument('--quartic', action='store_true', help='referee: only grid points with 4 nu^2 k0^2 + 1 = 0')
ap.add_argument('--tconst', action='store_true', help='referee: only T0 = -nu k0^2')
ap.add_argument('--I2', default='', help='referee: comma-separated I2 values (default all)')
ap.add_argument('--nus', default='', help='referee: comma-separated nu values (default all)')
args = ap.parse_args()
p = args.p
t0 = time.time()
INV = np.array([0] + [pow(v, -1, p) for v in range(1, p)], dtype=np.int64)

J = pickle.load(open(args.jets, 'rb'))
names = J['names']
ix = {n: i for i, n in enumerate(names)}
UNK = ['c30', 'c12', 'j2', 'I4', 'P5']
AV = ['k0', 'T0', 'nu', 'P1', 'P3']                   # grid variables (A); L, Ti, nui are inverses
BV = ['b20', 'b02', 'I2', 'pp']
INVOF = {'L': 'k0', 'Ti': 'T0', 'nui': 'nu'}
for nm in names:
    assert nm in UNK or nm in AV or nm in BV or nm in INVOF or nm in ('k1', 'T1') or nm.startswith('P'), nm


def modp(c):
    a, b = c
    return a * pow(b, -1, p) % p


def split_unknowns(poly, unk=None):
    """{u-exponent tuple: {(A-exp incl. inverses as negative, B-exp): coef mod p}}"""
    unk = UNK if unk is None else unk
    out = defaultdict(lambda: defaultdict(int))
    for m, c in poly.items():
        d = {names[i]: e for i, e in enumerate(m) if e}
        for nm in d:
            if nm.startswith('P') and nm not in ('P1', 'P3') and nm not in unk:
                raise ValueError('unexpected jet ' + nm)
            if nm in ('k1', 'T1'):
                raise ValueError(nm)
        ue = tuple(d.get(u, 0) for u in unk)
        ae = [d.get(a, 0) for a in AV]
        for inv_, base in INVOF.items():
            ae[AV.index(base)] -= d.get(inv_, 0)
        be = tuple(d.get(b, 0) for b in BV)
        out[ue][(tuple(ae), be)] = (out[ue][(tuple(ae), be)] + modp(c)) % p
    return out


# A-grid
kk = np.arange(1, p, dtype=np.int64)
ff = np.arange(p, dtype=np.int64)
K0S = kk if args.k0 == 0 else np.array([args.k0], dtype=np.int64)
AG = np.array(list(product(K0S, kk, kk, ff, ff)), dtype=np.int64)    # (nA, 5): k0, T0, nu, P1, P3
nA = len(AG)
BG = np.array(list(product(ff, ff, ff, ff)), dtype=np.int64)        # (nB, 4)
# ---- referee restrictions (M141 late referee)
if args.quartic:
    AG = AG[(4 * AG[:, 2] ** 2 % p * AG[:, 0] ** 2 + 1) % p == 0]
if args.tconst:
    AG = AG[(AG[:, 1] + AG[:, 2] * AG[:, 0] ** 2) % p == 0]
if args.nus:
    AG = AG[np.isin(AG[:, 2], [int(v) for v in args.nus.split(',')])]
if args.I2:
    BG = BG[np.isin(BG[:, 2], [int(v) for v in args.I2.split(',')])]
nA = len(AG)
print('referee restrictions: quartic %s, tconst %s, nu %s, I2 %s: nA %d, nB %d' % (
    args.quartic, args.tconst, args.nus or 'all', args.I2 or 'all', nA, len(BG)), flush=True)
nB = len(BG)


_pcache = {}


def apow(col, e):
    if (col, e) not in _pcache:
        v = AG[:, col] if e >= 0 else INV[AG[:, col]]
        out = np.ones(nA, dtype=np.int64)
        for _ in range(abs(e)):
            out = out * v % p
        _pcache[(col, e)] = out
    return _pcache[(col, e)]


def aval(ae):
    v = np.ones(nA, dtype=np.int64)
    for j, e in enumerate(ae):
        if e:
            v = v * apow(j, e) % p
    return v


class Coef:
    """one coefficient polynomial in (A, B): A-matrix (nA x nbeta) float64 and its B-monomials."""

    def __init__(self, terms):
        groups = defaultdict(list)
        for (ae, be), c in terms.items():
            if c:
                groups[be].append((ae, c))
        self.betas = sorted(groups)
        A = np.zeros((nA, max(1, len(self.betas))), dtype=np.int64)
        for j, be in enumerate(self.betas):
            acc = np.zeros(nA, dtype=np.int64)
            for ae, c in groups[be]:
                acc = (acc + c * aval(ae)) % p
            A[:, j] = acc
        # float32 matrix products are exact while every partial sum stays below 2^24
        assert len(self.betas) * (p - 1) ** 2 < 2 ** 24
        self.A = A.astype(np.float32)

    def eval(self, bidx):
        if not self.betas:
            return np.zeros((nA, len(bidx)), dtype=np.int64)
        Bm = np.ones((len(self.betas), len(bidx)), dtype=np.int64)
        for r, be in enumerate(self.betas):
            v = np.ones(len(bidx), dtype=np.int64)
            for j, e in enumerate(be):
                for _ in range(e):
                    v = v * BG[bidx, j] % p
            Bm[r] = v
        return np.rint(self.A @ Bm.astype(np.float32)).astype(np.int64) % p


E = {}
for lab, k in (('N0', ('N', 0)), ('C0', ('C', 0)), ('N2', ('N', 2)), ('C2', ('C', 2)), ('N4', ('N', 4))):
    E[lab] = split_unknowns(J[k[0]][k[1]])
UE = {u: tuple(int(j == i) for j in range(5)) for i, u in enumerate(UNK)}
Z5 = (0, 0, 0, 0, 0)
# structure checks
for lab in ('N0', 'C0', 'N2'):
    assert set(E[lab]) <= {Z5} | {UE[u] for u in UNK[:4]}, (lab, set(E[lab]))
assert set(E['C2']) <= {Z5, UE['P5']} | {UE[u] for u in UNK[:4]}
p5c = E['C2'][UE['P5']]
assert dict(p5c) == {((0, 1, 0, 0, 0), (0, 0, 0, 0)): 1}, 'C_2 P5-coefficient is not T0'
lamP5 = {tuple(int(j == i or j == 4) for j in range(5)) for i in range(4)}
assert set(E['N4']) <= {Z5, UE['P5']} | {UE[u] for u in UNK[:4]} | lamP5, set(E['N4'])

ROWS = ['N0', 'C0', 'N2', 'C2']
COEF = {}
for lab in ROWS:
    for j, u in enumerate(UNK + ['1']):
        ue = UE[u] if u != '1' else Z5
        COEF[(lab, j)] = Coef(E[lab].get(ue, {}))
N4C = {}
for key in [Z5] + [UE[u] for u in UNK] + sorted(lamP5):
    N4C[key] = Coef(E['N4'].get(key, {}))
UX = UNK + ['P7', 'P9', 'P11', 'P13']


class LevelPoly:
    """a condition in the unknowns UX (lam, P5, P7, ...): {mu: Coef}; value at survivors by gathering."""

    def __init__(self, poly):
        sp = split_unknowns(poly, UX)
        self.mus = sorted(sp)
        self.coefs = [Coef(sp[mu]) for mu in self.mus]

    def value(self, bidx, g, U):
        """U: (len(g), len(UX)) unknown values; g: indices into the chunk batch (nA * len(bidx))."""
        out = np.zeros(len(g), dtype=np.int64)
        for mu, cf in zip(self.mus, self.coefs):
            if not cf.betas:
                continue
            v = cf.eval(bidx).ravel()[g]
            for j, e in enumerate(mu):
                for _ in range(e):
                    v = v * U[:, j] % p
            out = (out + v) % p
        return out


LEV = []
for m in range(3, args.levels + 1):
    cpoly, npoly = J['C'][2 * m - 2], J['N'][2 * m]
    newP = 'P%d' % (2 * m + 1)
    lc, ln = LevelPoly(cpoly), LevelPoly(npoly)
    jn = UX.index(newP)
    # C_(2m-2) = T0 * P_(2m+1) + (terms without P_(2m+1))
    for mu, cf in zip(lc.mus, lc.coefs):
        if mu[jn]:
            assert mu == tuple(int(j == jn) for j in range(len(UX))), mu
            tc = split_unknowns(cpoly, UX)[mu]
            assert dict(tc) == {((0, 1, 0, 0, 0), (0, 0, 0, 0)): 1}, 'P-coefficient is not T0'
    lc0 = LevelPoly({k: v for k, v in cpoly.items() if not k[names.index(newP)]})
    LEV.append((m, jn, lc0, ln))
    print('level N_%d: C_%d -> %s (%d mus), N_%d %d mus, %d betas' % (2 * m, 2 * m - 2, newP, len(lc0.mus), 2 * m,
          len(ln.mus), sum(len(c.betas) for c in ln.coefs)), flush=True)
print('p %d: grid nA %d x nB %d = %.3g points; coefficient matrices built %.1fs; betas N4 %s' % (
    p, nA, nB, nA * nB, time.time() - t0, sum(len(c.betas) for c in N4C.values())), flush=True)


def rref(M):
    """batched RREF mod p of M (n, 4, 6): unknown columns 0..4, constant column 5. Returns (M, rank, pivmask)."""
    n = len(M)
    M = M % p
    r = np.zeros(n, dtype=np.int64)
    pivmask = np.zeros(n, dtype=np.int64)
    pivrow = -np.ones((n, 5), dtype=np.int64)
    ar = np.arange(n)
    rows = np.arange(4)
    for c in range(5):
        cand = (M[:, :, c] != 0) & (rows[None, :] >= r[:, None])
        has = cand.any(axis=1) & (r < 4)
        if not has.any():
            continue
        piv = np.argmax(cand, axis=1)
        h = np.flatnonzero(has)
        rr, pv = r[h], piv[h]
        # swap rows rr and pv
        tmp = M[h, rr].copy()
        M[h, rr] = M[h, pv]
        M[h, pv] = tmp
        # normalize
        iv = INV[M[h, rr, c]]
        M[h, rr] = M[h, rr] * iv[:, None] % p
        # eliminate column c from all other rows
        for i in range(4):
            sel = rr != i
            hh = h[sel]
            f = M[hh, i, c]
            M[hh, i] = (M[hh, i] - f[:, None] * M[hh, rr[sel]]) % p
        pivmask[h] |= (1 << c)
        pivrow[h, c] = rr
        r[h] += 1
    return M, r, pivmask, pivrow


def n4_value(N4v, idx, u):
    """N_4 at points idx (into the chunk batch) for unknowns u (len(idx), 5)."""
    lam, P5 = u[:, :4], u[:, 4]
    v = N4v[Z5][idx].copy()
    for i in range(4):
        v += N4v[UE[UNK[i]]][idx] * lam[:, i] % p
        v += N4v[tuple(int(j == i or j == 4) for j in range(5))][idx] * lam[:, i] % p * P5 % p
    v += N4v[UE['P5']][idx] * P5 % p
    return v % p


# ---- stage 1 over the B-chunks of this slice
blo, bhi = args.slice * nB // args.nslices, (args.slice + 1) * nB // args.nslices
S_a, S_b, S_u, S_x = [], [], [], []
stat = Counter()
t1 = time.time()
for b0 in range(blo, bhi, args.bchunk):
    bidx = np.arange(b0, min(bhi, b0 + args.bchunk))
    nb = len(bidx)
    M = np.zeros((nA * nb, 4, 6), dtype=np.int64)
    for i, lab in enumerate(ROWS):
        for j in range(6):
            M[:, i, j] = COEF[(lab, j)].eval(bidx).ravel()
    N4v = {k: c.eval(bidx).ravel() for k, c in N4C.items()}
    M, rank, pm, prow = rref(M)
    # consistency: rows >= rank have zero constant
    incons = np.zeros(len(M), dtype=bool)
    for i in range(4):
        incons |= (i >= rank) & (M[:, i, 5] != 0)
    ok = ~incons
    stat['grid'] += len(M)
    for rk in range(5):
        stat['rank%d' % rk] += int((rank == rk).sum())
        stat['rank%d_consistent' % rk] += int(((rank == rk) & ok).sum())
    CH_g, CH_u = [], []
    for pat in np.unique(pm[ok]):
        sel = np.flatnonzero(ok & (pm == pat))
        piv = [c for c in range(5) if pat >> c & 1]
        free = [c for c in range(5) if not pat >> c & 1]
        d = len(free)
        for t in product(range(p), repeat=d):
            u = np.zeros((len(sel), 5), dtype=np.int64)
            for f, tv in zip(free, t):
                u[:, f] = tv
            for c in piv:
                rr = prow[sel, c]
                val = -M[sel, rr, 5]
                for f, tv in zip(free, t):
                    if tv:
                        val = val - M[sel, rr, f] * tv
                u[:, c] = val % p
            z = n4_value(N4v, sel, u) == 0
            if z.any():
                CH_g.append(sel[z])
                CH_u.append(u[z])
                stat['surv_d%d' % d] += int(z.sum())
    if CH_g:
        g = np.concatenate(CH_g)
        U = np.zeros((len(g), len(UX)), dtype=np.int64)
        U[:, :5] = np.concatenate(CH_u)
        T0g = AG[g // nb, 1]
        for m, jn, lc0, ln in LEV:
            # P_(2m+1) = -C_(2m-2)|_(P_(2m+1) = 0) / T0
            U[:, jn] = (-lc0.value(bidx, g, U)) % p * INV[T0g] % p
            z = ln.value(bidx, g, U) == 0
            g, U, T0g = g[z], U[z], T0g[z]
            stat['surv_N%d' % (2 * m)] += int(len(g))
        S_a.append(g // nb)
        S_b.append(bidx[g % nb])
        S_u.append(U[:, :5])
        S_x.append(U[:, 5:])
S_a = np.concatenate(S_a) if S_a else np.zeros(0, np.int64)
S_x = np.concatenate(S_x) if S_x else np.zeros((0, len(UX) - 5), np.int64)
S_b = np.concatenate(S_b) if S_b else np.zeros(0, np.int64)
S_u = np.concatenate(S_u) if S_u else np.zeros((0, 5), np.int64)
print('stage 1 (%.1fs): %s; survivors of N_0, N_2, N_4: %d' % (time.time() - t1, dict(stat), len(S_a)), flush=True)

# ---- stage 2: Killing test and Hurwitz filter
import field  # noqa: E402
F = field.Field(p)


def consts(a_, b_, u_):
    C = {'nu': AG[a_, 2], 'b20': BG[b_, 0], 'b02': BG[b_, 1], 'I2': BG[b_, 2], 'pp': BG[b_, 3],
         'c30': u_[:, 0], 'c12': u_[:, 1], 'j2': u_[:, 2], 'I4': u_[:, 3]}
    return C


L0 = 2 * max(2, args.levels)        # orders <= L0 were imposed in stage 1


def run_filtered(a_, b_, u_, x_, K):
    """Hurwitz to order K with filtering at every even order; returns first failing order (K+2 = survives)."""
    n = len(a_)
    first = np.full(n, K + 2, dtype=np.int64)
    for s in range(0, n, args.hbatch):
        sl = slice(s, min(n, s + args.hbatch))
        aa, bb, uu, xx = a_[sl], b_[sl], u_[sl], x_[sl]
        alive = np.arange(len(aa))
        for Kstep in sorted(set([L0 + 2, L0 + 6, L0 + 10, K])):
            if Kstep > K or len(alive) == 0:
                continue
            C = consts(aa[alive], bb[alive], uu[alive])
            xi, Kj, PP, TT = F.run(AG[aa[alive], 0], AG[aa[alive], 3], AG[aa[alive], 1], C, Kstep)
            # consistency with stage 1 (the other code path: jets.py + census stage 1)
            assert (PP[3] == AG[aa[alive], 4] % p).all(), 'P3 mismatch'
            assert (PP[5] == uu[alive, 4] % p).all(), 'P5 mismatch'
            for m in range(3, args.levels + 1):
                assert (PP[2 * m + 1] == xx[alive, m - 3] % p).all(), 'P%d mismatch' % (2 * m + 1)
            assert all((xi[m] == 0).all() for m in range(0, L0 + 1, 2)), 'N_0..N_L0 mismatch'
            assert (xi[1::2] == 0).all(), 'odd order nonzero on Fix'
            fail = np.full(len(alive), Kstep + 2, dtype=np.int64)
            for m in range(Kstep, L0, -2):
                fail[xi[m] != 0] = m
            done = fail <= Kstep
            first[s + alive[done]] = fail[done]
            alive = alive[~done]
        if len(alive):
            first[s + alive] = K + 2
    return first


t2 = time.time()
C = consts(S_a, S_b, S_u)
# Killing: X(y0) = 0 <=> P1 = 0, P3 = 0, KPP = 0, T2 = 0 at s0
kill = np.zeros(len(S_a), dtype=bool)
kcand = np.flatnonzero((AG[S_a, 3] == 0) & (AG[S_a, 4] == 0))
for s in range(0, len(kcand), 5000):
    sl = kcand[s:s + 5000]
    Cs = {k: v[sl] for k, v in C.items()}
    xi0, Kj, PP, TT = F.run(AG[S_a[sl], 0], AG[S_a[sl], 3], AG[S_a[sl], 1], Cs, 0)
    assert (xi0[0] == 0).all()
    assert (PP[3] == AG[S_a[sl], 4]).all()
    kill[sl] = (Kj[2] == 0) & (TT[2] == 0)
print('Killing survivors: %d; non-Killing: %d (%.1fs)' % (kill.sum(), (~kill).sum(), time.time() - t2), flush=True)

# positive control: the complete Killing set on this slice, counted directly
# Killing points of the slice, counted by the Hurwitz code alone: grid points with P1 = P3 = 0, KPP = T2 = 0 at s0,
# and lam with Cb = Xh = 0 at s0 (then P5 = P7 = ... = 0); count p^(4 - rank) per consistent grid point.
ka = np.flatnonzero((AG[:, 3] == 0) & (AG[:, 4] == 0))
kb = np.arange(blo, bhi)
KA = np.repeat(ka, len(kb))
KB = np.tile(kb, len(ka))
kexp = 0
kgrid = 0
for s in range(0, len(KA), 5000):
    a_, b_ = KA[s:s + 5000], KB[s:s + 5000]
    vals = []
    for e in range(5):
        u_ = np.zeros((len(a_), 5), dtype=np.int64)
        if e < 4:
            u_[:, e] = 1
        xi0, Kj, PP, TT = F.run(AG[a_, 0], AG[a_, 3], AG[a_, 1], consts(a_, b_, u_), 0)
        if e == 4:
            isk = (Kj[2] == 0) & (TT[2] == 0)
        vals.append((PP[3].copy(), xi0[0].copy()))
    # affine: f(lam) = f0 + sum lam_i (f(e_i) - f0)
    for i in np.flatnonzero(isk):
        M2 = np.array([[(vals[e][r][i] - vals[4][r][i]) % p for e in range(4)] + [vals[4][r][i]] for r in range(2)],
                      dtype=np.int64)
        # rank / consistency of the 2 x 4 system by brute force over small cases
        Mr, rk, _, _ = rref(np.vstack([M2, np.zeros((2, 5), dtype=np.int64)])[None, :, :].repeat(1, 0)
                             [:, :, [0, 1, 2, 3, 3, 4]] * np.array([1, 1, 1, 1, 0, 1]))
        rk = int(rk[0])
        cons = all(Mr[0, r, 5] == 0 for r in range(rk, 4))
        kgrid += 1
        if cons:
            kexp += p ** (4 - rk)
print('positive control: Killing grid points %d, Killing points expected %d, found by the census %d: %s; '
      'P5 = P7 = .. = 0 at all of them: %s' % (kgrid, kexp, kill.sum(), kexp == kill.sum(),
                                              bool((S_u[kill, 4] == 0).all() and (S_x[kill] == 0).all())), flush=True)
nk_a, nk_b, nk_u, nk_x = S_a[~kill], S_b[~kill], S_u[~kill], S_x[~kill]
# Hurwitz on a sample of Killing survivors (control: all orders vanish)
ks = np.flatnonzero(kill)[:200]
if len(ks):
    Ck = consts(S_a[ks], S_b[ks], S_u[ks])
    xk, _, _, _ = F.run(AG[S_a[ks], 0], AG[S_a[ks], 3], AG[S_a[ks], 1], Ck, 12)
    print('control: %d Killing survivors, Xi-hat jets to order 12 all zero: %s' % (len(ks), bool((xk == 0).all())),
          flush=True)
t2 = time.time()
first = run_filtered(nk_a, nk_b, nk_u, nk_x, args.K)
cnt = Counter(first.tolist())
print('Hurwitz (%.1fs): first failing order -> count: %s' % (time.time() - t2, dict(sorted(cnt.items()))), flush=True)
surv = np.flatnonzero(first == args.K + 2)
OUT = {'p': p, 'K': args.K, 'k0': args.k0, 'killing_expected': int(kexp), 'killing_found': int(kill.sum()), 'slice': args.slice, 'nslices': args.nslices, 'stage1': dict(stat),
       'n_stage1': int(len(S_a)), 'n_killing': int(kill.sum()), 'n_nonkilling': int((~kill).sum()),
       'first_fail': {str(k): v for k, v in sorted(cnt.items())},
       'survivors': [{'k0': int(AG[nk_a[i], 0]), 'T0': int(AG[nk_a[i], 1]), 'nu': int(AG[nk_a[i], 2]),
                      'P1': int(AG[nk_a[i], 3]), 'P3': int(AG[nk_a[i], 4]),
                      'b20': int(BG[nk_b[i], 0]), 'b02': int(BG[nk_b[i], 1]), 'I2': int(BG[nk_b[i], 2]),
                      'pp': int(BG[nk_b[i], 3]), 'c30': int(nk_u[i, 0]), 'c12': int(nk_u[i, 1]),
                      'j2': int(nk_u[i, 2]), 'I4': int(nk_u[i, 3]), 'P5': int(nk_u[i, 4])} for i in surv]}
# survivors by last surviving order (for the random model)
for m in range(L0 + 2, args.K + 3, 2):
    OUT.setdefault('alive_after', {})['N%d' % (m - 2)] = int((first >= m).sum())
print('non-Killing alive after N_k:', OUT['alive_after'])
print('non-Killing survivors of all orders <= %d: %d' % (args.K, len(surv)))
if args.out:
    tmp = Path(args.out + '.tmp')                      # atomic: a killed (preempted) slice leaves no partial JSON
    tmp.write_text(json.dumps(OUT, indent=1))
    os.replace(tmp, args.out)
print('total %.1fs, max RSS %.0f MB' % (time.time() - t0, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024))
