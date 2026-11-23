"""M79: merge the known sets of several orbit runs (bfs.py output directories) and report counts and overlaps.

For each run: |K|, closed or not (queue empty, no failed task: from progress.txt), task statistics from edges.jsonl.
Union of all K (points identified at scaled distance < 1e-6 after the runs' own polishing; float64), closure of the
union under complex conjugation (h = 1 is real, so conj of a fibre point is a fibre point), pairwise overlaps
|K_a & K_b| and the Lincoln-Petersen estimate |K_a| |K_b| / |K_a & K_b| (heuristic: assumes the two sets are
independent uniform samples of the fibre; runs started at the same point and grown by local loops overlap more than
that, so the estimate is biased low).  Writes the union to OUT.npy if given.
usage: merge.py RUNDIR|POINTS.npy|prior.json [...] [--out OUT.npy] [--verify | --verify-sample=N] [--conj]
"""
import sys, os, json
import numpy as np


def main():
    args = sys.argv[1:]
    out = None
    if '--out' in args:
        k = args.index('--out'); out = args[k + 1]; args = args[:k] + args[k + 2:]
    verify = '--verify' in args
    addconj = '--conj' in args
    vsample = None
    for a in args:
        if a.startswith('--verify-sample='):
            vsample = int(a.split('=')[1]); verify = True
    args = [a for a in args if a not in ('--verify', '--conj') and not a.startswith('--verify-sample=')]
    sets = []
    for d in args:
        if not os.path.isdir(d):
            if d.endswith('.json'):
                dd = json.load(open(d)); K = np.array(dd['re']) + 1j * np.array(dd['im'])
            else:
                K = np.load(d)
            print('%s: %d points (point file)' % (d, len(K)))
            sets.append(K)
            continue
        K = np.load(os.path.join(d, 'known.npy'))
        # integrity: a row with an exactly zero complex coordinate is not a computed point (copies taken while the job
        # rewrote known.npy can hold unwritten, zero-filled blocks)
        bad = np.any(K == 0, axis=1)
        if bad.any():
            print('%s: %d rows with an exactly zero coordinate dropped (unwritten blocks of a copy)' % (d, bad.sum()))
            K = K[~bad]
        closed = None
        fp = os.path.join(d, 'progress.txt')
        if os.path.exists(fp):
            lines = [l for l in open(fp) if l.startswith('final')]
            if lines:
                closed = 'closed: True' in lines[-1]
        st = dict(stay=0, known=0, new=0, fail=0)
        fe = os.path.join(d, 'edges.jsonl')
        if os.path.exists(fe):
            for line in open(fe):
                try:
                    st[json.loads(line)['cls']] += 1
                except Exception:
                    pass
        print('%s: |K| = %d, closed %s, tasks %s' % (d, len(K), closed, json.dumps(st)))
        sets.append(K)
    # union by sorting on a key (g rounded) and checking neighbours exactly
    allX = np.concatenate(sets)
    owner = np.concatenate([np.full(len(K), a) for a, K in enumerate(sets)])
    if addconj:   # h = 1 is real: the conjugate of a fibre point is a fibre point (owner -1: not counted in overlaps)
        allX = np.concatenate([allX, np.conj(allX)])
        owner = np.concatenate([owner, np.full(len(owner), -1)])
    sc = np.maximum(np.abs(allX), 1.0)
    key = np.round(allX[:, 9].real, 4)
    order = np.argsort(key, kind='stable')
    label = -np.ones(len(allX), dtype=np.int64)
    reps = []
    korder = key[order]
    for idx in order:
        if label[idx] >= 0:
            continue
        lab = len(reps); reps.append(idx); label[idx] = lab
        # candidates: same or neighbouring key
        lo = np.searchsorted(korder, key[idx] - 2e-4, side='left')
        hi = np.searchsorted(korder, key[idx] + 2e-4, side='right')
        cand = order[lo:hi]
        cand = cand[label[cand] < 0]
        if len(cand):
            d = np.max(np.abs(allX[cand] - allX[idx][None, :]) / sc[idx][None, :], axis=1)
            label[cand[d < 1e-6]] = lab
    U = allX[reps]
    print('union: %d distinct points (from %d)' % (len(U), len(allX)))
    if verify:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import bfs
        bfs.init(os.environ.get('M79_TMP', 'swarm/M79/scratch/tmp'))
        if vsample is not None and vsample < len(U):
            idx = np.random.default_rng(0).choice(len(U), vsample, replace=False)
        else:
            idx = np.arange(len(U))
        good = np.ones(len(U), dtype=bool); worst = 0.0; nbad = 0
        for k in idx:
            X = U[k]
            ok, Yp, info = bfs.verify(np.concatenate([X, [1.0 + 0j]]))
            good[k] = ok and np.max(np.abs(Yp[:11] - X) / np.maximum(np.abs(X), 1.0)) < 1e-6
            nbad += not good[k]
            worst = max(worst, info['res'])
        print('re-verified at h = 1 (Newton, residual <= 1e-14 relative to the term scale, scaled cond < 1e13, '
              'polished point within 1e-6 of the stored one): %d of %d %s pass; largest residual %.1e' % (
                  len(idx) - nbad, len(idx), 'sampled points' if len(idx) < len(U) else 'points', worst))
        if len(idx) == len(U):
            U = U[good]
    # distinctness margin: the smallest scaled distance among pairs closer than 1e-3 (identification threshold 1e-6);
    # pairs are found by sorting on Re g with a window 1e-3 max(1, |g|)
    dmin = np.inf
    kg = U[:, 9].real
    o = np.argsort(kg); ks = kg[o]
    for r, i in enumerate(o):
        w = 1e-3 * max(1.0, abs(U[i, 9]))
        hi = np.searchsorted(ks, ks[r] + w, side='right')
        if hi > r + 1:
            cand = o[r + 1:hi]
            d = np.max(np.abs(U[cand] - U[i][None, :]) / np.maximum(np.abs(U[i]), 1.0)[None, :], axis=1)
            dmin = min(dmin, d.min())
    print('union after checks: %d points; smallest pairwise scaled distance %s' % (
        len(U), '%.2e' % dmin if np.isfinite(dmin) else '> 1e-3 (no pair within the window)'))
    print('smallest |g| %.2e, smallest |s| %.2e (E_T needs g s != 0); largest |X_i| %.2e' % (
        np.abs(U[:, 9]).min(), np.abs(U[:, 10]).min(), np.abs(U).max()))
    # conjugation closure of the union
    Uc = np.conj(U)
    key_u = np.round(U[:, 9].real, 4)
    o = np.argsort(key_u)
    kuo = key_u[o]
    missing = 0
    for x in Uc:
        lo = np.searchsorted(kuo, round(x[9].real, 4) - 2e-4, side='left')
        hi = np.searchsorted(kuo, round(x[9].real, 4) + 2e-4, side='right')
        cand = o[lo:hi]
        if not len(cand) or np.min(np.max(np.abs(U[cand] - x[None, :]) / np.maximum(np.abs(x), 1.0)[None, :], axis=1)) >= 1e-6:
            missing += 1
    nreal = int(np.sum(np.max(np.abs(U.imag) / np.maximum(np.abs(U), 1.0), axis=1) < 1e-8))
    print('union closed under conjugation: %s (%d conjugates missing); real points: %d' % (missing == 0, missing, nreal))
    # the start's label (shared by every run; removed from sizes and overlaps)
    start = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scratch', 'tmp', 'start_ET1.npy'))
    ds = np.max(np.abs(allX - start[None, :]) / np.maximum(np.abs(start), 1.0)[None, :], axis=1)
    slab = set(label[ds < 1e-6])
    labsets = [set(label[owner == a]) - slab for a in range(len(sets))]
    num = 0.0; mtot = 0
    for a in range(len(sets)):
        for b in range(a + 1, len(sets)):
            la, lb = labsets[a], labsets[b]
            m = len(la & lb)
            num += len(la) * len(lb); mtot += m
            lp = len(la) * len(lb) / m if m else float('inf')
            print('runs %d, %d: |K_a| %d, |K_b| %d (start removed), overlap %d, Lincoln-Petersen %s' % (
                a, b, len(la), len(lb), m, '%.0f' % lp if m else 'inf'))
    if mtot:
        from scipy.stats import chi2
        print('pooled over pairs: sum |A||B| = %.4g, shared %d: D_h ~ %.4g (exact Poisson 95%%: %.4g .. %.4g)' % (
            num, mtot, num / mtot, num / (chi2.ppf(0.975, 2 * mtot + 2) / 2), num / (chi2.ppf(0.025, 2 * mtot) / 2)))
    if out:
        np.save(out, U)
        print('union written to', out)


if __name__ == '__main__':
    main()
