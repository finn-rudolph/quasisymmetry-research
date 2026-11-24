"""Cluster-result check of M81/ARCS: the referee's certification (ref81_newpts.work, unchanged) at the crossings of
h = 1 that the cluster arcs found beyond the 1237 certified points (ref81_arcs_cl.py --args).

Differences from running ref81_newpts.py directly:
- M81_STOPDELL=0 before arcs is imported (the cluster run does not stop at the D_ell boundary; with the default the
  re-tracked arc would stop there and never reach crossings behind it);
- the crossings are grouped by half-arc: the arc is re-tracked once (arcs.track, no rows) up to the last crossing's
  step + REF81_EXTRA (default 300) and ref81_newpts.work reads the collected points from that one run (its call of
  arcs.track is answered from the cache, entries up to the step it asks for);
- the certified (g, s) is compared with the cluster's crossing (g, s): 'cl_dist' (scaled), so a re-tracked arc that
  drifted to another crossing would show;
- REF81_OLDTAN=1: arcs.tangent re-evaluates the Jacobian at the accepted point (arcs.py as of checkout 12a32a9, which
  ran the job's first segments) instead of using the corrector's last one: the only change of the path between the
  two versions.
usage: ref81_newpts_cl.py ARGS.txt OUT.jsonl WORKERS   (resumes: tags already in OUT are skipped)
"""
import os, sys, json, time
os.environ['M81_STOPDELL'] = '0'
os.environ['M81_ROWEVERY'] = '1000000'
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
EXTRA = int(os.environ.get('REF81_EXTRA', '300'))
OLDTAN = os.environ.get('REF81_OLDTAN', '0') == '1'   # the tangent re-evaluated at the accepted point, as arcs.py of
# checkout 12a32a9 (the code of the cluster job's first segments) did, instead of the corrector's last Jacobian


def init():
    import ref81_newpts as RN
    RN.init()


def task(group):
    """group: list of arg lines (same start and direction)"""
    import ref81_newpts as RN
    import ref81_check as RCK
    import arcs
    idx, dn = int(group[0][0]), group[0][1]
    t0 = time.time()
    st = RCK.G['starts'][idx]
    X0 = np.array([float(v) for v in st['X']])
    Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
    Y0 = Y0.real
    kmax = max(int(a[2]) for a in group) + EXTRA
    col = []
    real_track = arcs.track
    real_tangent = arcs.tangent
    if OLDTAN:
        arcs.tangent = lambda Y, A=None: real_tangent(Y)
    out = []
    try:
        real_track(Y0, 1 if dn == 'plus' else -1, kmax, [float(v) for v in st['x25']], collect=col)
        ttrack = time.time() - t0

        def cached(Y, direction, maxsteps, x0, keep_every=25, stop_at=None, collect=None):
            assert direction == (1 if dn == 'plus' else -1) and np.array_equal(Y, Y0), 'not the cached half-arc'
            collect.extend(e for e in col if e[0] <= max(maxsteps, int(maxsteps) - 300 + EXTRA))
            return None
        arcs.track = cached
        for a in group:
            o = RN.work(a)
            if 'g' in o:
                tg = np.array([float(a[4]), float(a[5])])
                o['cl_dist'] = float(np.max(np.abs(np.array([o['g'], o['s']]) - tg) / np.maximum(np.abs(tg), 1.0)))
            o['ttrack'] = ttrack
            o['nsteps_tracked'] = len(col)
            out.append(o)
    except Exception as ex:
        import traceback
        for a in group:
            if not any(o.get('step') == int(a[2]) for o in out):
                out.append(dict(tag='n%d%s%d' % (idx, dn[0], int(a[2])), index=idx, direction=dn, step=int(a[2]),
                                error='driver: ' + repr(ex) + traceback.format_exc()[-600:]))
    finally:
        arcs.track = real_track
        arcs.tangent = real_tangent
    return out


def main():
    A = [l.split() for l in open(sys.argv[1]) if l.strip()]
    outp, workers = sys.argv[2], int(sys.argv[3])
    done = set()
    if os.path.exists(outp):
        done = {json.loads(l)['tag'] for l in open(outp)}
    todo = [a for a in A if 'n%d%s%d' % (int(a[0]), a[1][0], int(a[2])) not in done]
    groups = {}
    for a in todo:
        groups.setdefault((int(a[0]), a[1]), []).append(a)
    G = sorted(groups.values(), key=lambda g: -max(int(a[2]) for a in g))     # longest first
    print('# ref81_newpts_cl %s: %d crossings, %d to do on %d half-arcs; %d workers; EXTRA %d; %s' % (
        sys.argv[1], len(A), len(todo), len(G), workers, EXTRA, time.strftime('%Y-%m-%d %H:%M')), flush=True)
    from concurrent.futures import ProcessPoolExecutor, as_completed
    t0 = time.time()
    with open(outp, 'a') as fo, ProcessPoolExecutor(max_workers=workers, initializer=init) as ex:
        fs = [ex.submit(task, g) for g in G]
        for f in as_completed(fs):
            for o in f.result():
                fo.write(json.dumps(o) + '\n'); fo.flush()
                print('  %s: %s cl_dist %s %.0f s' % (o['tag'], {k_: o.get(k_) for k_ in (
                    'et_pass', 'dell', 'detCJI_excl0', 'signs', 'elim', 'error')}, o.get('cl_dist'), o.get('time', 0)), flush=True)
    print('# finished in %.0f s' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
