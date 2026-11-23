"""M79: merge the known sets of several orbit runs (bfs.py output directories) and report counts and overlaps.

For each run: |K|, closed or not (queue empty, no failed task: from progress.txt), task statistics from edges.jsonl.
Union of all K (points identified at scaled distance < 1e-6 after the runs' own polishing; float64), closure of the
union under complex conjugation (h = 1 is real, so conj of a fibre point is a fibre point), pairwise overlaps
|K_a & K_b| and the Lincoln-Petersen estimate |K_a| |K_b| / |K_a & K_b| (heuristic: assumes the two sets are
independent uniform samples of the fibre; runs started at the same point and grown by local loops overlap more than
that, so the estimate is biased low).  Writes the union to OUT.npy if given.
usage: merge.py RUNDIR [RUNDIR ...] [--out OUT.npy]
"""
import sys, os, json
import numpy as np


def main():
    args = sys.argv[1:]
    out = None
    if '--out' in args:
        k = args.index('--out'); out = args[k + 1]; args = args[:k] + args[k + 2:]
    sets = []
    for d in args:
        K = np.load(os.path.join(d, 'known.npy'))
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
    sc = np.maximum(np.abs(allX), 1.0)
    key = np.round(allX[:, 9].real, 4)
    order = np.argsort(key, kind='stable')
    label = -np.ones(len(allX), dtype=np.int64)
    reps = []
    for idx in order:
        if label[idx] >= 0:
            continue
        lab = len(reps); reps.append(idx); label[idx] = lab
        # candidates: same or neighbouring key
        lo = np.searchsorted(key[order], key[idx] - 2e-4, side='left')
        hi = np.searchsorted(key[order], key[idx] + 2e-4, side='right')
        cand = order[lo:hi]
        cand = cand[label[cand] < 0]
        if len(cand):
            d = np.max(np.abs(allX[cand] - allX[idx][None, :]) / sc[idx][None, :], axis=1)
            label[cand[d < 1e-6]] = lab
    U = allX[reps]
    print('union: %d distinct points (from %d)' % (len(U), len(allX)))
    # conjugation closure of the union
    Uc = np.conj(U)
    key_u = np.round(U[:, 9].real, 4)
    o = np.argsort(key_u)
    missing = 0
    for x in Uc:
        lo = np.searchsorted(key_u[o], round(x[9].real, 4) - 2e-4, side='left')
        hi = np.searchsorted(key_u[o], round(x[9].real, 4) + 2e-4, side='right')
        cand = o[lo:hi]
        if not len(cand) or np.min(np.max(np.abs(U[cand] - x[None, :]) / np.maximum(np.abs(x), 1.0)[None, :], axis=1)) >= 1e-6:
            missing += 1
    nreal = int(np.sum(np.max(np.abs(U.imag) / np.maximum(np.abs(U), 1.0), axis=1) < 1e-8))
    print('union closed under conjugation: %s (%d conjugates missing); real points: %d' % (missing == 0, missing, nreal))
    for a in range(len(sets)):
        for b in range(a + 1, len(sets)):
            la = set(label[owner == a]); lb = set(label[owner == b])
            m = len(la & lb)
            lp = len(la) * len(lb) / m if m else float('inf')
            print('runs %d, %d: |K_a| %d, |K_b| %d, overlap %d, Lincoln-Petersen %s' % (
                a, b, len(la), len(lb), m, '%.0f' % lp if m else 'inf'))
    if out:
        np.save(out, U)
        print('union written to', out)


if __name__ == '__main__':
    main()
