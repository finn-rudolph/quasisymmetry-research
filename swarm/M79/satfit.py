"""M79: saturation fit of an orbit run's growth (bfs.py progress.txt).

Between consecutive progress lines: dk = landings on known points, dn = new points; f = dk / (dk + dn) is the share of
moved landings that hit the known set, K the mean known-set size in the interval.  Model (heuristic): a structural
share b of moved landings returns to known points whatever the size (cycle closures, relations among the run's
loops), the rest lands uniformly on the fibre: f = b + (1 - b) K / D_h.  Weighted least squares of f = b + c K over
the intervals (weights dk + dn), D_h = (1 - b) / c.  Restarts (counters reset, |K| kept) start a new segment.
usage: satfit.py progress.txt [Kmin]   (intervals with mean K < Kmin are left out; default 2000)
"""
import sys, re
import numpy as np

pat = re.compile(r'tasks (\d+) \(stay (\d+), known (\d+), new (\d+), fail (\d+).*\|K\| = (\d+)')


def main():
    f = sys.argv[1]
    kmin = float(sys.argv[2]) if len(sys.argv) > 2 else 2000
    rows = []
    for line in open(f):
        m = pat.search(line)
        if m:
            rows.append([int(x) for x in m.groups()])
    F, K, W = [], [], []
    for a, b in zip(rows[:-1], rows[1:]):
        if b[0] < a[0]:          # restart: counters reset
            continue
        dk, dn = b[2] - a[2], b[3] - a[3]
        if dk + dn < 50:
            continue
        Km = 0.5 * (a[5] + b[5])
        if Km < kmin:
            continue
        F.append(dk / (dk + dn)); K.append(Km); W.append(dk + dn)
    F, K, W = np.array(F), np.array(K), np.array(W, dtype=float)
    A = np.stack([np.ones_like(K), K], axis=1) * np.sqrt(W)[:, None]
    coef, *_ = np.linalg.lstsq(A, F * np.sqrt(W), rcond=None)
    b, c = coef
    # residual-based standard errors
    r = F - (b + c * K)
    dof = max(len(F) - 2, 1)
    s2 = np.sum(W * r ** 2) / dof
    cov = s2 * np.linalg.inv((A.T @ A))
    sb, sc = np.sqrt(np.diag(cov))
    D = (1 - b) / c if c > 0 else float('inf')
    print('%s: %d intervals with K in [%.0f, %.0f]; f from %.3f to %.3f' % (f, len(F), K.min(), K.max(), F[np.argmin(K)], F[np.argmax(K)]))
    print('  fit f = b + c K: b = %.3f +- %.3f, c = %.3e +- %.1e  =>  D_h = (1 - b) / c ~ %.3g (c +- 2 se: %.3g .. %s)' % (
        b, sb, c, sc, D, (1 - b) / (c + 2 * sc), '%.3g' % ((1 - b) / (c - 2 * sc)) if c - 2 * sc > 0 else 'inf'))
    for q in (0.25, 0.5, 0.75, 1.0):
        k = int(q * (len(F) - 1))
        print('  K %.0f: f %.3f (model %.3f)' % (K[k], F[k], b + c * K[k]))


if __name__ == '__main__':
    main()
