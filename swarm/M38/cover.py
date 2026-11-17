"""M38 cover: coverage analysis of the local minima found by search.py, scalable to ~1e6 runs.

Converged runs are clustered by their 5-jets (X5: all coefficients of levels <= 5, chart-independent) modulo the
stabiliser Z2 x Z2 of the normal form (theorem.md, after Lemma 1):
    m   = mirror y -> -y                                   (W0 -> -W0),
    tau = half-turn about e_y with (chi, u) -> (-chi, -u)  (G0 -> -G0).
Canonical representative on U: G0 > 0 and W0 > 0 (apply tau if G0 < 0, then m if W0 < 0).
Each canonical 5-jet is normalised level by level (every level block to Euclidean norm 1/sqrt(5)), so the vector has
norm 1; two runs are "the same minimum" if these vectors differ by less than tol (Euclidean; default 1e-3).
Candidate pairs: cKDTree on an orthonormal projection to k dimensions (a projection is a contraction, so no true pair is
lost), then the full distance is checked; clusters = connected components (union-find).  Cost ~ n log n.

Printed: n_runs, status counts, n_converged, number of distinct minima, f1 (singletons), f2 (doubletons), the
Good-Turing estimate f1/n of the basin mass of the minima not yet seen, and Chao1 = S_obs + f1^2 / (2 f2).
Options:  --tol 1e-3   --k 12   --all (cluster all finite runs, not only converged ones)
          --match plants.json  (for each planted point: the number of converged runs in its cluster = an estimate of the
                                basin mass of that minimum, to compare with the hit rate of the calibration job CAL)
          --selftest N         (timing / correctness on N synthetic rows with planted duplicates)
Usage: sw run M38 cover.py runs/A3_w*.npz [more chunks ...] [options]      (plain python on the cluster)
"""
import os, sys
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ.setdefault(_v, '1')
import json, time
import numpy as np
from scipy.spatial import cKDTree

NLOW = 160          # 55 chi + 105 u coefficients of levels <= 5


def layout():
    """(kind, component, monomial, level) of the 160 entries of X5, in the order used by gen.Gen (columns sorted by
    level, stable w.r.t. M36's JetSys order: chi by degree, then u_x, u_y, u_z by degree)"""
    def mons(d):
        return [(i, j, d - i - j) for i in range(d, -1, -1) for j in range(d - i, -1, -1)]
    out = []
    for n in range(1, 6):
        out += [('chi', -1, m, n) for m in mons(n)]
        for c in range(3):
            out += [('u', c, m, n) for m in mons(n - 1)]
    assert len(out) == NLOW
    return out


LAY = layout()
LEV = np.array([e[3] for e in LAY])
# sign vectors of the two generators on X5
SM = np.array([(-1.0) ** (e[2][1] + (1 if (e[0] == 'u' and e[1] == 1) else 0)) for e in LAY])
ST = np.array([(-1.0) ** (e[2][0] + e[2][2] + (1 if (e[0] == 'chi' or e[1] == 1) else 0)) for e in LAY])
IDX = {(e[0], e[1], e[2]): k for k, e in enumerate(LAY)}
I_C = {m: IDX[('chi', -1, m)] for m in [(2, 0, 0), (0, 2, 0), (0, 0, 2), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 0, 2), (0, 1, 2)]}


def g0w0(X5):
    """G0 = 2 H33 and W0 = F_x G_y - F_y G_x at the point, vectorised over rows of X5"""
    H11, H22, H33 = 2 * X5[:, I_C[(2, 0, 0)]], 2 * X5[:, I_C[(0, 2, 0)]], 2 * X5[:, I_C[(0, 0, 2)]]
    H12, H13, H23 = X5[:, I_C[(1, 1, 0)]], X5[:, I_C[(1, 0, 1)]], X5[:, I_C[(0, 1, 1)]]
    Gx = 4 * (H11 * H13 + H12 * H23 + H13 * H33) + 4 * X5[:, I_C[(1, 0, 2)]]
    Gy = 4 * (H12 * H13 + H22 * H23 + H23 * H33) + 4 * X5[:, I_C[(0, 1, 2)]]
    return H33 * 2, 2 * H13 * Gy - 2 * H23 * Gx


def canonical(X5):
    """representative modulo Z2 x Z2 with G0 > 0, W0 > 0 (rows with G0 = 0 or W0 = 0 are left as they are)"""
    Y = np.array(X5, dtype=float, copy=True)
    G0, W0 = g0w0(Y)
    Y[G0 < 0] *= ST                       # tau: G0 -> -G0, W0 unchanged
    Y[W0 < 0] *= SM                       # m:   W0 -> -W0, G0 unchanged
    return Y


def normalise(Y):
    Z = np.empty(Y.shape, dtype=np.float32)
    for n in range(1, 6):
        b = LEV == n
        nb = np.linalg.norm(Y[:, b], axis=1, keepdims=True)
        Z[:, b] = Y[:, b] / np.maximum(nb, 1e-300) / np.sqrt(5.0)
    return Z


def clusters(Z, tol=1e-3, k=12, seed=0):
    """labels of the connected components of the graph 'distance < tol'"""
    n = len(Z)
    rng = np.random.default_rng(seed)
    Q, _ = np.linalg.qr(rng.normal(size=(Z.shape[1], k)))
    P = Z.astype(np.float64) @ Q
    pairs = cKDTree(P).query_pairs(tol, output_type='ndarray')
    if len(pairs):
        d = np.linalg.norm(Z[pairs[:, 0]].astype(np.float64) - Z[pairs[:, 1]].astype(np.float64), axis=1)
        pairs = pairs[d < tol]
    parent = np.arange(n)

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for i, j in pairs:
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[max(ri, rj)] = min(ri, rj)
    lab = np.array([find(i) for i in range(n)])
    return lab, len(pairs)


def report(lab, f=None, label='converged runs'):
    n = len(lab)
    u, cnt = np.unique(lab, return_counts=True)
    S = len(u); f1 = int((cnt == 1).sum()); f2 = int((cnt == 2).sum()); f3 = int((cnt >= 3).sum())
    chao = S + (f1 * f1 / (2.0 * f2) if f2 > 0 else f1 * (f1 - 1) / 2.0)
    print('%s: n = %d; distinct minima S_obs = %d; f1 (seen once) = %d, f2 (seen twice) = %d, seen >= 3 times: %d (largest cluster %d)'
          % (label, n, S, f1, f2, f3, cnt.max() if n else 0))
    print('  Good-Turing: basin mass of the minima not yet seen ~ f1/n = %.4f (coverage %.4f)' % (f1 / max(n, 1), 1 - f1 / max(n, 1)))
    print('  Chao1 estimate of the number of local minima: %.3g%s' % (chao, '' if f2 >= 10 else '   (f2 = %d: hardly determined)' % f2))
    if f is not None and n:
        big = u[np.argsort(-cnt)[:5]]
        for b in big:
            mem = np.nonzero(lab == b)[0]
            if len(mem) > 1:
                print('    cluster of %d: f = %.3e (spread %.1e)' % (len(mem), np.min(f[mem]), np.ptp(f[mem])))
    return S, f1, f2


def load(files, allruns=False):
    X5, f, st, grel = [], [], [], []
    for fn in files:
        d = np.load(fn, allow_pickle=True)
        if 'X5' not in d.files or len(d['f']) == 0:
            continue
        X5.append(np.real(d['X5'])); f.append(np.real(d['f'])); st.append(d['status'].astype(str)); grel.append(np.real(d['grel']))
    X5 = np.concatenate(X5); f = np.concatenate(f); st = np.concatenate(st); grel = np.concatenate(grel)
    conv = (st == 'locmin') | (st == 'zero') | ((st == 'stall') & (grel < 1e-4))
    fin = np.all(np.isfinite(X5), axis=1) & np.isfinite(f)
    return X5, f, st, (fin if allruns else conv & fin)


def main():
    a = sys.argv[1:]
    tol = float(a[a.index('--tol') + 1]) if '--tol' in a else 1e-3
    k = int(a[a.index('--k') + 1]) if '--k' in a else 12
    if '--selftest' in a:
        n = int(a[a.index('--selftest') + 1])
        rng = np.random.default_rng(1)
        X = rng.normal(size=(n, NLOW)) * (3.0 ** (LEV - 1))
        ndup = n // 100                               # 1 % of the rows are copies (with noise 1e-5, random group element)
        src = rng.integers(0, n - ndup, size=ndup)
        X[n - ndup:] = X[src] * (1 + 1e-5 * rng.normal(size=(ndup, NLOW)))
        g = rng.integers(0, 4, size=ndup)
        X[n - ndup:][g % 2 == 1] *= SM
        X[n - ndup:][g >= 2] *= ST
        t0 = time.time()
        lab, npairs = clusters(normalise(canonical(X)), tol, k)
        S = len(np.unique(lab))
        print('selftest: %d rows with %d planted copies (random elements of Z2 x Z2, noise 1e-5): %d clusters (expected %d), %d pairs, %.1f s'
              % (n, ndup, S, n - ndup, npairs, time.time() - t0))
        return
    files = [x for x in a if x.endswith('.npz')]
    t0 = time.time()
    X5, f, st, sel = load(files, '--all' in a)
    print('%d runs from %d files; status: %s' % (len(f), len(files), {s: int((st == s).sum()) for s in np.unique(st)}))
    Y = canonical(X5[sel])
    Z = normalise(Y)
    lab, npairs = clusters(Z, tol, k)
    report(lab, f[sel], 'converged runs, modulo Z2 x Z2, tol %.0e' % tol)
    # for comparison: without the group (raw 5-jets) and modulo the mirror only (the rule of ana2.py)
    lab0, _ = clusters(normalise(X5[sel].astype(float)), tol, k)
    Ym = np.array(X5[sel], dtype=float, copy=True); W0 = g0w0(Ym)[1]; Ym[W0 < 0] *= SM
    labm, _ = clusters(normalise(Ym), tol, k)
    print('  for comparison: distinct minima without the group: %d; modulo the mirror only: %d; modulo Z2 x Z2: %d'
          % (len(np.unique(lab0)), len(np.unique(labm)), len(np.unique(lab))))
    print('  (%.1f s)' % (time.time() - t0))
    if '--match' in a:
        P = json.load(open(a[a.index('--match') + 1]))
        Xp = np.array([p['X5'] for p in P['plants']])
        Zp = normalise(canonical(Xp))
        tree = cKDTree(Z.astype(np.float64))
        n = int(sel.sum())
        print('planted points: converged runs in the cluster of each (basin mass estimate, all four images together):')
        for i, z in enumerate(Zp.astype(np.float64)):
            near = tree.query_ball_point(z, tol)
            mult = int((lab == lab[near[0]]).sum()) if near else 0
            print('  plant %2d: %d of %d  (%.2e)' % (i, mult, n, mult / max(n, 1)))


if __name__ == '__main__':
    main()
