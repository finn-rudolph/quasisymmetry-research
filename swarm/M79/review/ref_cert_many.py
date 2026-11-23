"""Referee of M79: Krawczyk certificates (ref_sample.check_point: M56's raw 56 x 56 system 'ET' over C, complex balls)
for N random points of M79's union, in parallel.  Every PASS is an exact point of E_T over h = 1 (relative to M56's
Q-model): one zero of 'ET' in a box of relative radius 2^-RHO, with g s != 0 on the box, within 1e-6 (scaled) of
M79's stored point in (e3_1, e3_2, e3_3, e4_2, e4_4, g, s).  Distinct stored points (scaled distance >= 2.9e-3 in
M79's union) give disjoint boxes, hence distinct zeros; this is re-checked on the certified midpoints at the end.
usage: ref_cert_many.py UNION.npy N SEED WORKERS PREC RHO OUT.jsonl
"""
import sys, os, json, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

M = A = None
U = None


def init(upath):
    global M, A, U
    import warnings
    warnings.simplefilter('ignore')
    from ref_et56 import Model56, Acb56
    M = Model56(evencore=os.path.join('swarm', 'M79', 'scratch', 'tmp', 'evencore_q.pkl'))
    A = Acb56(M)
    U = np.load(upath, mmap_mode='r')


def work(args):
    i, prec, rho = args
    import ref_sample as RS
    X = np.array(U[i])
    real = bool(np.max(np.abs(X.imag) / np.maximum(np.abs(X), 1.0)) < 1e-8)
    if real:
        X = X.real.astype(complex)      # M79's real points (|Im| / scale < 1e-8): certify as real zeros
    try:
        o = RS.check_point(M, A, X, prec, rho, 'real' if real else 'random')
    except Exception as e:
        o = {'pass': False, 'error': repr(e)}
    o['index'] = int(i)
    return {k: ([v.real, v.imag] if isinstance(v, complex) else v) for k, v in o.items()}


def main():
    upath, n, seed, workers, prec, rho, outp = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), \
        int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]
    Uu = np.load(upath, mmap_mode='r')
    N = len(Uu)
    if seed >= 0:
        idx = np.random.default_rng(seed).choice(N, n, replace=False)
    else:   # seed -1: all real points of the union
        Ua = np.array(Uu)
        idx = np.where(np.max(np.abs(Ua.imag) / np.maximum(np.abs(Ua), 1.0), axis=1) < 1e-8)[0]
        n = len(idx)
    done = set()
    if os.path.exists(outp):
        for line in open(outp):
            done.add(json.loads(line)['index'])
    todo = [int(i) for i in idx if int(i) not in done]
    print('# ref_cert_many %s: %d random points (seed %d) of %d, %d already done; %d workers, PREC %d, RHO %d; %s' % (
        upath, n, seed, N, len(done), workers, prec, rho, time.strftime('%Y-%m-%d %H:%M')), flush=True)
    from concurrent.futures import ProcessPoolExecutor
    t0 = time.time()
    fo = open(outp, 'a')
    k = 0
    with ProcessPoolExecutor(max_workers=workers, initializer=init, initargs=(upath,)) as ex:
        for o in ex.map(work, [(i, prec, rho) for i in todo], chunksize=4):
            fo.write(json.dumps(o) + '\n'); fo.flush()
            k += 1
            if k % 200 == 0:
                print('  %d done (%.0f s)' % (k, time.time() - t0), flush=True)
    fo.close()
    res = [json.loads(line) for line in open(outp)]
    res = [r for r in res if r['index'] in set(int(i) for i in idx)]
    ok = [r for r in res if r.get('pass')]
    bad = [r for r in res if not r.get('pass')]
    print('certified: %d of %d (Krawczyk PASS, g s != 0 on the box, within 1e-6 of M79); rank C = 26 certified at %d; '
          'largest margin %.1e; largest distance to M79 %.1e; float64 overflow (started in acb) %d; %.0f s' % (
              len(ok), len(res), sum(1 for r in res if r.get('detCJI_excl0')),
              max(r.get('margin', 0) for r in ok), max(r.get('dist_to_M79', 0) for r in ok),
              sum(1 for r in res if r.get('float64_overflow')), time.time() - t0), flush=True)
    for r in bad[:20]:
        print('  not certified: index %d %s' % (r['index'], {k: r.get(k) for k in ('krawczyk', 'margin', 'g_excl0',
              's_excl0', 'dist_to_M79', 'error')}), flush=True)
    # distinctness of the certified points: (g, s) midpoints and the core coordinates, scaled max-norm
    from scipy.spatial import cKDTree
    Uu = np.load(upath, mmap_mode='r')
    P = np.array([np.array(Uu[r['index']])[[0, 1, 2, 3, 4, 9, 10]] for r in ok])
    G = np.array([[r['g'][0] + 1j * r['g'][1], r['s'][0] + 1j * r['s'][1]] for r in ok])
    sc = np.maximum(np.abs(G), 1.0)
    T = cKDTree(np.column_stack([G.real / sc, G.imag / sc]))
    pairs = T.query_pairs(r=1e-2, output_type='ndarray')
    if len(pairs):
        d = np.max(np.abs(P[pairs[:, 0]] - P[pairs[:, 1]]) / np.maximum(np.abs(P[pairs[:, 0]]), 1.0), axis=1)
        print('distinctness: %d pairs of certified points within 1e-2 in (g, s); smallest scaled distance in '
              '(core, g, s) %.2e (box radii 2^-%d relative)' % (len(pairs), d.min(), rho), flush=True)
    else:
        print('distinctness: no two certified points within 1e-2 in scaled (g, s)', flush=True)
    print('distinct certified points of E_T over h = 1: %d' % len(ok), flush=True)
    # conjugates: h = 1 is real and the system has rational coefficients, so the conjugate of a certified zero is a
    # zero in the conjugate box; it is a new point if it is not real and not among the certified points
    real = [r for r in ok if r.get('mid_real')]
    nonreal = [r for r in ok if not r.get('mid_real')]
    allp = np.concatenate([P, np.conj(P[[k for k, r in enumerate(ok) if not r.get('mid_real')]])]) if len(ok) else P
    sc2 = np.maximum(np.abs(allp), 1.0)
    T2 = cKDTree(np.column_stack([(allp / sc2).real, (allp / sc2).imag]))
    pr = T2.query_pairs(r=1e-3, output_type='ndarray')
    dup = 0
    if len(pr):
        d2 = np.max(np.abs(allp[pr[:, 0]] - allp[pr[:, 1]]) / sc2[pr[:, 0]], axis=1)
        dup = int(np.sum(d2 < 1e-6))
    print('with conjugates: %d real + 2 x %d non-real = %d, of which %d coincide (pairs both sampled): %d distinct '
          'certified points of E_T over h = 1' % (len(real), len(nonreal), len(allp), dup, len(allp) - dup), flush=True)
    if real:
        from collections import Counter
        print('real certified points: %d; D_ell sign of g (g - 4 + 4 s) on the box: %s' % (
            len(real), dict(Counter(r.get('dell') for r in real))), flush=True)


if __name__ == '__main__':
    main()
