"""M79: statistics of an orbit run (bfs.py output directory).

Each loop l acts on the fibre as a permutation sigma_l; the run records sigma_l(i) = j for the tasks done.
- Consistency: sigma_l must be injective (two points sent to one point by the same loop = a path jump somewhere);
  a task that needed a detour ran another loop and is kept apart.
- Every landing on an already known point (class 'known') is classified:
  'closure': j starts the sigma_l-chain through i (following the recorded sigma_l edges from j leads back to i): a
    structural return, which says nothing about the size;
  'conj': j is the complex conjugate of i;
  'cross': any other landing on a known point.
- Capture-recapture on cross hits (the brief's estimator, with structural returns removed): for each moved task with
  k points known at that time and c points on the sigma_l-chain through i, a uniform landing outside the chain hits the
  known set with probability (k - c) / (D_h - c); D_h is about sum (k - c) / (cross hits) (heuristic: assumes the
  loops act like independent random permutations; landings concentrate on nearby sheets, so the estimate is low).
usage: stats.py RUNDIR [RUNDIR2]   (with RUNDIR2: overlap of the two known sets, Lincoln-Petersen)
"""
import sys, os, json
import numpy as np


def analyse(rd):
    R = [json.loads(l) for l in open(os.path.join(rd, 'edges.jsonl'))]
    meta = json.load(open(os.path.join(rd, 'known_meta.json')))
    K = np.load(os.path.join(rd, 'known.npy'))
    sig = {}            # (l, i) -> j
    inv = {}            # (l, j) -> i
    collisions = []
    nknown = 1
    moved = 0; cls = dict(closure=0, conj=0, cross=0)
    sumk = 0.0
    fails = 0; stays = 0; new = 0
    conj_of = {}
    crosses = []
    for idx, m in enumerate(meta):
        if m.get('origin') == 'conj':
            conj_of[idx] = m['parent']; conj_of[m['parent']] = idx
    for r in R:
        if r['cls'] == 'fail':
            fails += 1; continue
        i, l, j = r['i'], r['l'], r['j']
        if r.get('det', 0):
            l = ('detour', i, l)   # a detoured task ran another loop: its own permutation
        if (l, j) in inv and inv[(l, j)] != i:
            collisions.append((l, inv[(l, j)], i, j))
        sig[(l, i)] = j; inv[(l, j)] = i
        if r['cls'] == 'stay':
            stays += 1; continue
        moved += 1
        # chain of sigma_l through i (backwards from i and forwards from j, recorded edges only)
        chain = {i}
        x = i
        while (l, x) in inv and inv[(l, x)] not in chain:
            x = inv[(l, x)]; chain.add(x)
        if r['cls'] == 'new':
            sumk += nknown - len(chain)
            new += 1
            nknown += 1
            if conj_of.get(j) is not None and conj_of[j] > j:
                nknown += 1
        else:
            # closure: j is in the backward chain of i (i.e. following sigma_l from j reaches i)
            if j in chain:
                cls['closure'] += 1
            else:
                sumk += nknown - len(chain)
                if conj_of.get(i) == j:
                    cls['conj'] += 1
                else:
                    cls['cross'] += 1
                    crosses.append((i, l, j))
    est = sumk / cls['cross'] if cls['cross'] else float('inf')
    lo = sumk / (cls['cross'] + 1.96 * np.sqrt(cls['cross']) + 1) if cls['cross'] else sumk / 3.0
    hi = sumk / max(cls['cross'] - 1.96 * np.sqrt(cls['cross']), 0.5) if cls['cross'] else float('inf')
    print('%s: |K| = %d; tasks %d: stay %d, moved %d (new %d, closure %d, conj %d, cross %d), fail %d' % (
        rd, len(K), len(R), stays, moved, new, cls['closure'], cls['conj'], cls['cross'], fails))
    print('  injectivity of sigma_l: %d collisions %s' % (len(collisions), collisions[:5]))
    # commutation squares: sigma_l(i) = j explained by sigma_a^(-e) sigma_l sigma_a^(e) (i) = j with recorded edges
    loops = sorted(set(k[0] for k in sig if not isinstance(k[0], tuple)))
    sq = 0
    for (i, l, j) in crosses:
        found = False
        for a in loops:
            if a == l:
                continue
            for e in (1, -1):
                m = sig.get((a, i)) if e == 1 else inv.get((a, i))
                if m is None or m == i:
                    continue
                m2 = sig.get((l, m))
                if m2 is None:
                    continue
                j2 = inv.get((a, m2)) if e == 1 else sig.get((a, m2))
                if j2 == j:
                    found = True; break
            if found:
                break
        sq += found
    print('  cross hits explained by a commutation square sigma_a^-e sigma_l sigma_a^e: %d of %d' % (sq, len(crosses)))
    print('  capture-recapture on cross hits: sum (k - c) = %.0f, cross hits %d: D_h ~ %s (Poisson 95%%: %.0f .. %s)' % (
        sumk, cls['cross'], '%.0f' % est if cls['cross'] else 'inf', lo, '%.0f' % hi if np.isfinite(hi) else 'inf'))
    return K


def main():
    K1 = analyse(sys.argv[1])
    if len(sys.argv) > 2:
        K2 = analyse(sys.argv[2])
        m = 0
        for x in K2:
            d = np.max(np.abs(K1 - x[None, :]) / np.maximum(np.abs(x), 1.0)[None, :], axis=1)
            m += int(d.min() < 1e-6)
        print('overlap %d of |K1| %d, |K2| %d: Lincoln-Petersen %s' % (m, len(K1), len(K2),
                                                                    '%.0f' % (len(K1) * len(K2) / m) if m else 'inf'))


if __name__ == '__main__':
    main()
