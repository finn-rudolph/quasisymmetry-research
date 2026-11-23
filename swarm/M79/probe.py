"""M79: recapture probe.  A marked set M of fibre points over h = 1 (a known.npy); fresh random h-loops (random
triangles 1 -> p1 -> p2 -> 1, |p - center| log-uniform in [rmin, rmax], edges >= 0.3 from h = 0, not in any run's loop set),
each applied to a random point of M (detours as in bfs.py).  A loop that moves its start lands in M (recapture) or
outside.  Under uniform landing P(recapture | moved) = (|M| - 1) / (D_h - 1), so D_h - 1 ~ (|M| - 1) moved / recaptures
(heuristic: landings concentrate on sheets near the start, and M is a ball around the run's start, so recaptures are
more frequent than uniform and the estimate is low).  New points are written to OUT.npy (not added to M).
usage: probe.py TMP M.npy nloops workers seed OUT.npy [rmin rmax [center]]   (center 1 or 0, as bfs.py)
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
    rng = np.random.default_rng(seed)
    loops = bfs.make_loops(seed + 1000, n, rmin, rmax, lassos=(), center=center)
    starts = rng.integers(len(M), size=n)
    bfs.OPTS.update(maxsteps=2500, depth=1)
    bfs.init(tmp)
    st = dict(stay=0, recap=0, out=0, fail=0)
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
            else:
                st['out'] += 1; newpts.append(Y)
    moved = st['recap'] + st['out']
    est = (len(M) - 1) * moved / st['recap'] + 1 if st['recap'] else float('inf')
    print('marked |M| = %d; %d fresh loops (%.0fs): %s; moved %d, recaptured %d (%.1f %%); D_h ~ %s' % (
        len(M), n, time.time() - t0, json.dumps(st), moved, st['recap'], 100.0 * st['recap'] / max(moved, 1),
        '%.0f' % est if st['recap'] else 'inf'))
    if st['recap'] == 0 and moved:
        print('  zero recaptures: under uniform landing D_h > %.0f at 95 %% (expected recaptures 3 at that size)' % (
            (len(M) - 1) * moved / 3.0))
    np.save(out, np.array(newpts) if newpts else np.zeros((0, 11), dtype=complex))


if __name__ == '__main__':
    main()
