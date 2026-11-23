"""Referee of M79: the edges where my re-tracking (ref_track.py edges) did not land on M79's child.
For each such edge (run, parent, loop, child): (1) M79's own tracker (bfs.track_path, kernel form) on the straight
polygon: does it land on my endpoint or fail too?  (2) Which of M79's detour variants (one edge, or one sub-edge of
it, replaced by the detour through the displaced midpoint; ref_track.detour_variants) takes the parent to the child
under M79's tracker?  The cluster runs kept no edges.jsonl, so a task's detours are not recorded.  (3) My tracker on
that variant: does it land on the child?
usage: ref_track_diag.py EDGES.jsonl > log
"""
import sys, os, json, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ref_track as RT


def main():
    lines = [json.loads(l) for l in open(sys.argv[1])]
    RT.init()
    U = np.load(os.path.join(RT.SCR, 'union_final.npy'))
    print('# ref_track_diag %s: %d edges, %d not "same"; %s' % (sys.argv[1], len(lines),
          sum(1 for o in lines if o['cls'] != 'same'), time.strftime('%Y-%m-%d %H:%M')), flush=True)
    for o in lines:
        if o['cls'] == 'same':
            continue
        run, par, lp, ch = o['run'], o['parent'], o['loop'], o['child']
        K = np.load(os.path.join(RT.SCR, run, 'known.npy'), mmap_mode='r')
        Xp, Xc = np.array(K[par]), np.array(K[ch])
        verts = RT.loops_of(run)[lp]
        print('%s parent %d -(loop %d: %s)-> child %d; mine: %s' % (run, par, lp, [complex(np.round(v, 3)) for v in verts],
                                                                    ch, o['cls']), flush=True)
        # (1) M79's tracker on the straight polygon
        RT.explain_with_m79(Xp, Xc, verts[:2])     # loads M79's bfs module
        from trk import ylift
        t0 = time.time()
        Y = RT.BFS.track_path(RT.BFS.T, ylift(Xp), verts, depth=2)
        if Y is None:
            print('  (1) M79 tracker, straight polygon: fails (%.0fs)' % (time.time() - t0), flush=True)
        else:
            ok, Yp, _ = RT.BFS.verify(Y)
            X7 = Yp[:11][RT.CORE_IDX]
            dc = float(np.max(np.abs(X7 - Xc[RT.CORE_IDX]) / np.maximum(np.abs(Xc[RT.CORE_IDX]), 1)))
            msg = '  (1) M79 tracker, straight polygon: distance to the child %.1e' % dc
            if 'end' in o:
                e7 = np.array([a + 1j * b for a, b in o['end']])
                msg += ', to my endpoint %.1e' % float(np.max(np.abs(X7 - e7) / np.maximum(np.abs(e7), 1)))
            dd = np.max(np.abs(U[:, RT.CORE_IDX] - X7[None, :]) / np.maximum(np.abs(X7), 1)[None, :], axis=1)
            msg += '; nearest union point at %.1e (%.0fs)' % (dd.min(), time.time() - t0)
            print(msg, flush=True)
        # (2) the detour variant that reaches the child
        t0 = time.time()
        name, vv = RT.explain_with_m79(Xp, Xc, verts)
        if name is None:
            print('  (2) no detour variant of M79\'s tracker reaches the child (%.0fs): UNEXPLAINED' % (time.time() - t0),
                  flush=True)
            continue
        print('  (2) M79\'s tracker reaches the child by "%s" (%.0fs)' % (name, time.time() - t0), flush=True)
        # (3) my tracker on that variant
        t0 = time.time()
        z, I, _ = RT.to56(Xp, 1.0)
        T = RT.Tracker(); log = []
        zf = T.path(z, vv, I, 2, log)
        if zf is None:
            print('  (3) my tracker on that variant: fails (%.0fs)' % (time.time() - t0), flush=True)
            continue
        I1, _, _ = RT.M.choose_I(zf[:28], 1.0, zf[54], zf[55])
        w1 = RT.M.init_w(zf[:28], 1.0, zf[54], zf[55], I1)
        zf = np.concatenate([zf[:28], w1, zf[54:]])
        zf, res, _, _ = RT.M.newton64(zf, 1.0, I1, its=6)
        dc = float(np.max(np.abs(RT.to7(zf) - Xc[RT.CORE_IDX]) / np.maximum(np.abs(Xc[RT.CORE_IDX]), 1)))
        print('  (3) my tracker on that variant: distance to the child %.1e (%d steps, %.0fs)%s' % (
            dc, T.steps, time.time() - t0, ': EXPLAINED' if dc < 1e-6 else ''), flush=True)


if __name__ == '__main__':
    main()
