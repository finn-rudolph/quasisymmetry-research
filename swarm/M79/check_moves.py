"""M79: reliability of orbit moves (bfs.py output): reversed loops and reruns at half the step tolerances.

For a random sample of tasks (i, l) -> j of a run (classes 'new' and 'known', tracked without detours):
  - reversed: track K[j] along the reversed loop l; it must return to K[i];
  - half step: track K[i] along loop l with target, d1max halved and thmax 0.05; it must land on K[j] again.
For a sample of 'stay' tasks only the half-step rerun.  Endpoints compared after polishing at scaled distance 1e-6.
usage: check_moves.py TMP RUNDIR nmoves nstay seed
"""
import sys, os, json, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from etfast import ETFast, PlaneSys
from trk import Tracker, hplane, ylift, wnorm
import bfs


def main():
    tmp, rd, nm, ns, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    rng = np.random.default_rng(seed)
    K = np.load(os.path.join(rd, 'known.npy'))
    loops = [[complex(*v) for v in L] for L in json.load(open(os.path.join(rd, 'loops.json')))['loops']]
    R = [json.loads(l) for l in open(os.path.join(rd, 'edges.jsonl'))]
    moves = [r for r in R if r['cls'] in ('new', 'known') and r.get('det', 0) == 0 and r['j'] < len(K)]
    stays = [r for r in R if r['cls'] == 'stay' and r.get('det', 0) == 0]
    bfs.init(tmp)
    Th = Tracker(bfs.PS, target=5e-5, d1max=5e-4, thmax=0.05, maxsteps=8000)
    H1 = hplane(1.0)

    def run(tr, X, verts):
        Y = bfs.track_path(tr, ylift(X), verts)
        if Y is None:
            return None
        ok, Yp, info = bfs.verify(Y)
        return Yp[:11] if ok else None

    def same(X, Y):
        return X is not None and wnorm(X - Y, Y) < 1e-6

    out = dict(rev_ok=0, rev_bad=0, rev_fail=0, half_ok=0, half_bad=0, half_fail=0, stay_ok=0, stay_bad=0, stay_fail=0)
    t0 = time.time()
    for r in [moves[k] for k in rng.choice(len(moves), min(nm, len(moves)), replace=False)]:
        i, l, j = r['i'], r['l'], r['j']
        Xr = run(bfs.T, K[j], loops[l][::-1])
        key = 'rev_fail' if Xr is None else ('rev_ok' if same(Xr, K[i]) else 'rev_bad')
        out[key] += 1
        Xh = run(Th, K[i], loops[l])
        key2 = 'half_fail' if Xh is None else ('half_ok' if same(Xh, K[j]) else 'half_bad')
        out[key2] += 1
        print('move %d -(%d)-> %d [%s]: reversed %s, half step %s' % (i, l, j, r['cls'], key, key2), flush=True)
    for r in [stays[k] for k in rng.choice(len(stays), min(ns, len(stays)), replace=False)]:
        i, l = r['i'], r['l']
        Xh = run(Th, K[i], loops[l])
        key = 'stay_fail' if Xh is None else ('stay_ok' if same(Xh, K[i]) else 'stay_bad')
        out[key] += 1
        print('stay %d -(%d)-> %d: half step %s' % (i, l, i, key), flush=True)
    print('summary (%.0fs): %s' % (time.time() - t0, json.dumps(out)))


if __name__ == '__main__':
    main()
