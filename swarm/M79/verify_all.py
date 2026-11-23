"""M79: re-verify every point of a union file at h = 1 (bfs.verify: Newton to the float64 noise floor, residual <= 1e-14
relative to the sum of |terms| of each equation, scaled condition < 1e13, |Y| < 1e8) and check that the polished point
is within 1e-6 (scaled) of the stored one.  Prints counts, the largest residual and condition, the failures.
usage: verify_all.py TMP UNION.npy workers
"""
import sys, os, time, json
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bfs

U = None


def chunk(rng):
    a, b = rng
    out = []
    for k in range(a, b):
        X = U[k]
        ok, Yp, info = bfs.verify(np.concatenate([X, [1.0 + 0j]]))
        mv = float(np.max(np.abs(Yp[:11] - X) / np.maximum(np.abs(X), 1.0)))
        out.append((k, bool(ok and mv < 1e-6), info['res'], info.get('cond', np.inf), mv, info.get('why')))
    return out


def main():
    global U
    tmp, f, workers = sys.argv[1], sys.argv[2], int(sys.argv[3])
    U = np.load(f)
    bfs.init(tmp)
    t0 = time.time()
    rngs = [(a, min(a + 500, len(U))) for a in range(0, len(U), 500)]
    res = []
    with ProcessPoolExecutor(max_workers=workers) as ex:
        for out in ex.map(chunk, rngs):
            res.extend(out)
    ok = [r for r in res if r[1]]
    bad = [r for r in res if not r[1]]
    print('%s: %d points re-verified in %.0fs: %d pass, %d fail; largest residual %.1e, largest scaled cond %.1e, '
          'largest move %.1e' % (f, len(res), time.time() - t0, len(ok), len(bad), max(r[2] for r in res),
                                 max(r[3] for r in res if np.isfinite(r[3])), max(r[4] for r in res)))
    for r in bad[:20]:
        print('  fail: index %d residual %.1e cond %.1e move %.1e why %s' % (r[0], r[2], r[3], r[4], r[5]))


if __name__ == '__main__':
    main()
