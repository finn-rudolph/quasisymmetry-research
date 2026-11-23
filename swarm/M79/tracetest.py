"""M79: linear trace test for a set of points of the fibre of E_T's component over h = 1.

Witness-set test (Sommese-Verschelde-Wampler): let W be the points of a curve C on a general plane P: a h + b g + c s =
d.  Along the parallel pencil P_t: a h + b g + c s = d + t, the sum over the points of any linear function of the
coordinates (here L(Y) = sum_k r_k Y_k with random complex r, Y = (X, h)) is an affine function of t if and only if W
is the union of complete witness sets of components of C (no point missing).  Test: tr(-t1), tr(0), tr(t1) from
tracking every point; defect = |tr(t1) - 2 tr(0) + tr(-t1)| / sum |L| (zero for a complete set, O(1) relative to one
point's size otherwise).

Input: the known points over h = 1 (known.npy); they are first moved from the plane h = 1 to the general plane P (a
straight segment in the parameter space (a, b, c, d) from (1, 0, 0, 1) to P; complex generic, so no path meets the
discriminant).  If the fibre over h = 1 is complete and no point of C on P lies "at infinity" of the h-pencil
(D_T = D_h), the moved set is W.  If the test fails, either the set is incomplete or D_T > D_h.
usage: tracetest.py TMP KNOWN.npy workers seed [t1]
"""
import sys, os, time, json
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bfs
from trk import ylift, hplane

P = None


def track_one(args):
    X, verts = args
    Y = ylift(X)
    out = []
    for k in range(len(verts) - 1):
        Y, st = bfs.T.edge(Y, verts[k], verts[k + 1])
        if Y is None:
            return None
        if k >= 1:
            Yp, res, nd = bfs.T.polish(Y, verts[k + 1], its=4)
            out.append(Yp)
            Y = Yp
    return out


def main():
    tmp, kf, workers, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    t1 = float(sys.argv[5]) if len(sys.argv) > 5 else 0.05
    rng = np.random.default_rng(seed)
    K = np.load(kf)
    Pg = (rng.normal(size=4) + 1j * rng.normal(size=4)) / np.sqrt(2)
    # normalise so that the plane passes near the fibre: d such that the mean point of K is close to the plane
    H1 = hplane(1.0)
    shift = lambda t: Pg + np.array([0, 0, 0, t], dtype=complex)
    r = rng.normal(size=12) + 1j * rng.normal(size=12)
    bfs.init(tmp)
    # path for each point: H1 -> P(0) -> P(t1) -> P(0) [no: separate] ; we track H1 -> P(-t1) -> P(0) -> P(t1)
    verts = [H1, shift(-t1), shift(0.0), shift(t1)]
    t0 = time.time()
    with ProcessPoolExecutor(max_workers=workers) as ex:
        res = list(ex.map(track_one, [(X, verts) for X in K], chunksize=4))
    ok = [x for x in res if x is not None]
    print('points %d, tracked to the pencil %d, failed %d (%.0fs)' % (len(K), len(ok), len(K) - len(ok), time.time() - t0))
    if len(ok) < len(K):
        print('incomplete tracking: the trace test is not decisive')
    tr = np.zeros(3, dtype=complex); scale = 0.0
    for pts in ok:
        for k in range(3):
            v = r @ pts[k]
            tr[k] += v
        scale += abs(r @ pts[1])
    defect = abs(tr[2] - 2 * tr[1] + tr[0]) / scale
    # per point second differences, for the noise level
    sec = np.array([abs(r @ p[2] - 2 * (r @ p[1]) + r @ p[0]) for p in ok])
    print('trace second difference / sum |L|: %.2e; per-point second differences: median %.2e, max %.2e (relative to '
          'sum |L|: %.2e)' % (defect, np.median(sec), sec.max(), sec.max() / scale))
    print('plane', np.round(Pg, 4), 't1', t1)


if __name__ == '__main__':
    main()
