"""M79: recapture probe.  A marked set M of fibre points over h = 1 (a known.npy); fresh random h-loops (random
triangles 1 -> p1 -> p2 -> 1, |p - center| log-uniform in [rmin, rmax], edges >= 0.3 from h = 0, not in any run's loop set),
each applied to a random point of M (detours as in bfs.py).  A loop that moves its start lands in M (recapture) or
outside.  Under uniform landing P(recapture | moved) = (|M| - 1) / (D_h - 1), so D_h - 1 ~ (|M| - 1) moved / recaptures
(heuristic: landings concentrate on sheets near the start, and M is a ball around the run's start, so recaptures are
more frequent than uniform and the estimate is low).  New points are written to OUT.npy (not added to M).
usage: probe.py TMP M.npy nloops workers seed OUT.npy [rmin rmax [center]] [--other O.npy]   (center 1 or 0)
With --other: landings in O (points of other runs, not in M) are counted apart: P(land in O | moved) is about
|O| / D_h with much less of the locality bias, since O is not grown around the starts drawn from M.
"""
import sys, os, json, time
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bfs
from trk import ylift


def one(args):
    X, verts = args
    t0 = time.time()
    info = {}
    Y = bfs.track_path(bfs.T, ylift(X), verts, info=info)
    if Y is None:
        return None, time.time() - t0, info.get('detours', 0)
    ok, Yp, vi = bfs.verify(Y)
    return (Yp[:11] if ok else None), time.time() - t0, info.get('detours', 0)


def main():
    tmp, mf, n, workers, seed, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    rmin = float(sys.argv[7]) if len(sys.argv) > 7 else 0.2
    rmax = float(sys.argv[8]) if len(sys.argv) > 8 else 3.0
    center = float(sys.argv[9]) if len(sys.argv) > 9 else 1.0
    M = np.load(mf)
    O = None
    if '--other' in sys.argv:
        O = np.load(sys.argv[sys.argv.index('--other') + 1])
        # points of O that are also in M are dropped from O (cross-run recaptures count only points M does not have)
        keep = [k for k, x in enumerate(O)
                if np.min(np.max(np.abs(M - x[None, :]) / np.maximum(np.abs(x), 1.0)[None, :], axis=1)) >= 1e-6]
        O = O[keep]
    rng = np.random.default_rng(seed)
    loops = bfs.make_loops(seed + 1000, n, rmin, rmax, lassos=(), center=center)
    starts = rng.integers(len(M), size=n)
    bfs.OPTS.update(maxsteps=2500, depth=1)
    bfs.init(tmp)
    st = dict(stay=0, recap=0, other=0, out=0, fail=0)
    newpts = []
    t0 = time.time()
    with ProcessPoolExecutor(max_workers=workers) as ex:
        for k, (Y, dt, det) in enumerate(ex.map(one, [(M[i], loops[k]) for k, i in enumerate(starts)])):
            i = starts[k]
            if Y is None:
                st['fail'] += 1; continue
            d = np.max(np.abs(M - Y[None, :]) / np.maximum(np.abs(Y), 1.0)[None, :], axis=1)
            j = int(np.argmin(d))
            if d[j] < 1e-6:
                st['stay' if j == i else 'recap'] += 1
            elif O is not None and len(O) and np.min(np.max(np.abs(O - Y[None, :]) / np.maximum(np.abs(Y), 1.0)[None, :], axis=1)) < 1e-6:
                st['other'] += 1
            else:
                st['out'] += 1; newpts.append(Y)
    moved = st['recap'] + st['other'] + st['out']
    est = (len(M) - 1) * moved / st['recap'] + 1 if st['recap'] else float('inf')
    from scipy.stats import chi2
    r = st['recap']
    ci = ('%.0f .. %.0f' % ((len(M) - 1) * moved / (chi2.ppf(0.975, 2 * r + 2) / 2) + 1,
                            (len(M) - 1) * moved / (chi2.ppf(0.025, 2 * r) / 2) + 1)) if r else '-'
    print('marked |M| = %d; %d fresh loops (%.0fs): %s; moved %d, recaptured %d (%.1f %%); D_h ~ %s (exact Poisson 95%%: '
          '%s)' % (len(M), n, time.time() - t0, json.dumps(st), moved, r, 100.0 * r / max(moved, 1),
                   '%.0f' % est if r else 'inf', ci))
    if O is not None:
        print('cross-run: |O \\ M| = %d other points; %d landings there (%.1f %% of moved): D_h ~ %s (Poisson 95%% '
              'for the count: %s)' % (len(O), st['other'], 100.0 * st['other'] / max(moved, 1),
                                      '%.0f' % (len(O) * moved / st['other']) if st['other'] else 'inf',
                                      '%.0f .. %.0f' % (len(O) * moved / (chi2.ppf(0.975, 2 * st['other'] + 2) / 2),
                                                        len(O) * moved / (chi2.ppf(0.025, 2 * st['other']) / 2))
                                      if st['other'] else 'D_h > %.0f' % (len(O) * moved / 3.689)))
    if st['recap'] == 0 and moved:
        print('  zero recaptures: under uniform landing D_h > %.0f at 95 %% (expected recaptures 3 at that size)' % (
            (len(M) - 1) * moved / 3.689))
    np.save(out, np.array(newpts) if newpts else np.zeros((0, 11), dtype=complex))


if __name__ == '__main__':
    main()
