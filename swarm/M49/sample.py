"""M49: sample the RREF of the degree-7 Macaulay matrix of the reduced system at O*(p) along a line p0 + t v.
usage: sample.py vh,vg,vs t_first t_last name [orders=Ds,dp,lex] [nproc=4] [tden=1] [base=1,-2,3/2 (integers or a/b)]
  t runs over the integers t_first..t_last divided by tden (rational points of the line, taken modulo P = 2^31 - 1).
writes runs/<name>.npz.out (not committed): t, rank, and per order: piv, free (monomial indices in m49lib.Engine.M3),
C (N x 82 x 38, uint32; see m49lib.Engine.rref).  Points where the reduction fails (pivot minor 0 mod P) or the rank
is not 82 are listed in 'bad' and left out."""
import sys, os, time
import numpy as np
from multiprocessing import Pool
import m49lib

v = tuple(int(x) for x in sys.argv[1].split(','))
t1, t2 = int(sys.argv[2]), int(sys.argv[3])
name = sys.argv[4]
orders = (sys.argv[5] if len(sys.argv) > 5 else 'Ds,dp,lex').split(',')
nproc = int(sys.argv[6]) if len(sys.argv) > 6 else 4
tden = int(sys.argv[7]) if len(sys.argv) > 7 else 1
BASE = m49lib.P0
if len(sys.argv) > 8:
    BASE = tuple((int(x.split('/')[0]), int(x.split('/')[1])) if '/' in x else int(x) for x in sys.argv[8].split(','))
E = None


def work(t):
    global E
    if E is None:
        E = m49lib.Engine()
    h, g, s = m49lib.line_point(v, (t, tden), base=BASE)
    try:
        psi, _, det = E.reduced(h, g, s)
    except (ZeroDivisionError, RuntimeError, AssertionError, ValueError) as e:
        return t, None, repr(e)
    M = E.macaulay3(psi)
    out = {}
    for o in orders:
        if o.startswith('K5'):          # the 5-variable functionals Lam_s = lam_s o rho (792 x 38), order o[2:]
            K5, free, Phi = m49lib.k5_at(E, h, g, s, order=o[2:])
            out[o] = (82, list(range(K5.shape[0])), free, K5.astype(np.uint32))
            continue
        rk, piv, free, C = E.rref(M, o)
        out[o] = (rk, piv, free, np.array(C, dtype=np.uint32))
    return t, out, ''


if __name__ == '__main__':
    t0 = time.time()
    ts = list(range(t1, t2 + 1))
    with Pool(nproc) as pool:
        res = pool.map(work, ts, chunksize=8)
    good = [(t, o) for t, o, msg in res if o is not None and all(o[k][0] == 82 for k in orders)]
    bad = [(t, msg if o is None else 'rank %s' % [o[k][0] for k in orders]) for t, o, msg in res
           if o is None or not all(o[k][0] == 82 for k in orders)]
    d = {'t': np.array([t for t, _ in good]), 'tden': tden, 'v': np.array(v)}
    for k in orders:
        d['piv_' + k] = np.array([o[k][1] for _, o in good], dtype=np.int16)
        d['free_' + k] = np.array([o[k][2] for _, o in good], dtype=np.int16)
        d['C_' + k] = np.array([o[k][3] for _, o in good], dtype=np.uint32)
    os.makedirs(m49lib.RUNS, exist_ok=True)
    with open(os.path.join(m49lib.RUNS, name + '.npz.out'), 'wb') as fh:
        np.savez(fh, **d)
    print('line %s + t*%s/%d, t = %d..%d: %d good points, %d bad %s, %.0fs' % (BASE, v, tden, t1, t2, len(good), len(bad), bad[:10], time.time() - t0))
    for k in orders:
        pv = d['piv_' + k]
        const = bool((pv == pv[0]).all())
        print('  order %s: pivot pattern constant: %s' % (k, const))
        if not const:
            diff = [int(t) for t, row in zip(d['t'], pv) if (row != pv[0]).any()]
            print('    differs from the first point at t =', diff[:20])
