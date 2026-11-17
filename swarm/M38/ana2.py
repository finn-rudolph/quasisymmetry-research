"""M38 ana2 (SUPERSEDED for clustering by cover.py, which works modulo the full stabiliser Z2 x Z2 and scales): are local minima found repeatedly?  Clusters the converged runs of search.py by the 5-jet (X5: all
coefficients of levels <= 5, chart-independent), modulo the mirror symmetry y -> -y.  Also f versus invariants.
Usage: sw run M38 ana2.py runs/A_w*.npz [--tol 1e-3] [--fmax 1e-3]"""
import gen  # noqa: sets one BLAS thread before numpy is imported
import sys, glob
import numpy as np
from gen import Gen

files = [f for f in sys.argv[1:] if f.endswith('.npz')]
tol = float(sys.argv[sys.argv.index('--tol') + 1]) if '--tol' in sys.argv else 1e-3
G = Gen(6)
low = np.nonzero(G.lev <= 5)[0]
# mirror y -> -y on the coefficients of levels <= 5
sgn = np.ones(len(low))
for j, i in enumerate(low):
    c = G.S.cols[G.cperm[i]]
    m = c[-1]
    par = m[1] % 2
    if c[0] == 'chi' or c[1] != 1:
        sgn[j] = -1.0 if par else 1.0
    else:
        sgn[j] = 1.0 if par else -1.0
st, f, X5, a, W0, G0, H, grel, it = [], [], [], [], [], [], [], [], []
for fn in files:
    d = np.load(fn, allow_pickle=True)
    st += [str(s) for s in d['status']]; f += list(d['f']); X5 += list(d['X5']); a += list(np.abs(d['a']))
    W0 += list(np.real(d['W0'])); G0 += list(np.real(d['G0'])); H += list(d['H']); grel += list(d['grel']); it += list(d['it'])
st = np.array(st); f = np.array(f); X5 = np.real(np.array(X5)); a = np.array(a); W0 = np.array(W0); G0 = np.array(G0); H = np.array(H)
grel = np.array(grel); it = np.array(it)
print('%d runs; status %s' % (len(f), {s: int((st == s).sum()) for s in np.unique(st)}))
conv = (st == 'locmin') | (st == 'zero') | ((st == 'stall') & (grel < 1e-4))
print('converged: %d; quantiles of log10 f (5, 25, 50, 75, 95 %%): %s; min %.2e'
      % (conv.sum(), np.round(np.percentile(np.log10(f[conv]), [5, 25, 50, 75, 95]), 2), f[conv].min()))
idx = np.nonzero(conv)[0]
# canonical mirror representative: make the first y-odd coefficient that is not tiny positive
Y = X5[idx].copy()
odd = np.nonzero(sgn < 0)[0]
for k in range(len(Y)):
    j = odd[np.argmax(np.abs(Y[k, odd]) > 1e-6 * np.abs(Y[k]).max())]
    if Y[k, j] < 0:
        Y[k] *= sgn
scale = np.abs(Y).max(axis=1, keepdims=True)
Yn = Y / scale
# greedy clustering
order = np.argsort(f[idx])
reps = []; members = []
for k in order:
    for r, mem in zip(reps, members):
        if np.abs(Yn[k] - Yn[r]).max() < tol:
            mem.append(k); break
    else:
        reps.append(k); members.append([k])
sizes = np.array([len(m) for m in members])
print('clusters (5-jets equal to %.0e relative, mod mirror): %d distinct among %d converged runs; sizes: %s'
      % (tol, len(reps), len(idx), dict(zip(*np.unique(sizes, return_counts=True)))))
n1 = int((sizes == 1).sum()); n2 = int((sizes == 2).sum())
if n2:
    print('Chao1 estimate of the number of distinct local minima: %.0f' % (len(reps) + n1 * n1 / (2.0 * n2)))
for r, mem in sorted(zip(reps, members), key=lambda t: -len(t[1]))[:8]:
    i = idx[r]
    print('  cluster of %d: f %.3e (spread %.1e) | a %.3f G0 %+.3f W0 %+.3g |H| %.2f' % (len(mem), f[i], np.ptp(f[idx[mem]]), a[i], G0[i], W0[i], H[i]))
# f against invariants (converged runs): rank correlations
from scipy.stats import spearmanr
lw = np.log10(np.abs(W0[idx]) / H[idx] ** 3); lg = np.log10(np.abs(G0[idx]) / H[idx]); la = np.log10(a[idx]); lh = np.log10(H[idx]); lf = np.log10(f[idx])
for nm, v in (('log |W0|/|H|^3', lw), ('log |G0|/|H|', lg), ('log a', la), ('log |H| (= -log |S|/|H|)', lh)):
    print('  Spearman(log f, %s) = %+.2f; range of %s: %.2f .. %.2f (median %.2f)' % (nm, spearmanr(lf, v)[0], nm, v.min(), v.max(), np.median(v)))
