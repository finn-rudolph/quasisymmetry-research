"""M79: checks of trk.py against the prior tracker's results (prior/sanity.txt, sanity2.txt) and timing on random
triangles of the prior's distribution.  usage: test_trk.py TMP [ntri] [seed] [target d1max thmax]"""
import sys, os, time, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from etfast import ETFast, PlaneSys
from trk import Tracker, hplane, ylift, wnorm

tmp = sys.argv[1]
ntri = int(sys.argv[2]) if len(sys.argv) > 2 else 6
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
kw = {}
if len(sys.argv) > 6:
    kw = dict(target=float(sys.argv[4]), d1max=float(sys.argv[5]), thmax=float(sys.argv[6]))
S = ETFast(tmp); PS = PlaneSys(S); T = Tracker(PS, **kw)
print('options', T.o)
Y0 = ylift(np.load(os.path.join(tmp, 'start_ET1.npy')))
H1 = hplane(1.0)


def run(verts, Y=Y0):
    t0 = time.time(); e0 = T.stats['evals']
    Y1, st = T.path(Y, [hplane(v) for v in verts])
    dtm = time.time() - t0
    if Y1 is None:
        return None, st, dtm, T.stats['evals'] - e0
    return Y1, st, dtm, T.stats['evals'] - e0


# 1. real arc: h 1 -> 1.49926, M65's walk (g, s) = (5.06900, 1.47253); prior tracker (5.06898, 1.47252)
Y, st, dtm, ev = run([1.0, 1.49926])
print('real arc to h = 1.49926: (g, s) = (%.5f%+.1ej, %.5f%+.1ej), %d steps, %d evals, %.2fs' % (
    Y[9].real, Y[9].imag, Y[10].real, Y[10].imag, st, ev, dtm))
# 2. loop around the turning point; prior: new point (g, s) = (1.812 + 4.447i, 2.014 + 0.548i)
Y, st, dtm, ev = run([1.0, 0.405 + 0.1j, 0.3, 0.405 - 0.1j, 1.0])
Yp, res, nd = T.polish(Y, H1)
print('turning-point loop: (g, s) = (%.4f%+.4fj, %.4f%+.4fj), residual %.1e, %d steps, %d evals, %.2fs' % (
    Yp[9].real, Yp[9].imag, Yp[10].real, Yp[10].imag, res, st, ev, dtm))
# reversed loop must come back to the start
Yr, st, dtm, ev = run([1.0, 0.405 + 0.1j, 0.3, 0.405 - 0.1j, 1.0][::-1], Y=Yp)
Yr, res, nd = T.polish(Yr, H1)
print('  reversed: back at start: %s (distance %.1e), %d steps, %.2fs' % (wnorm(Yr - Y0, Y0) < 1e-6, wnorm(Yr - Y0, Y0), st, dtm))
# 3. random triangles as in prior/monodromy.py
rng = np.random.default_rng(seed)
times = []; steps = []
for k in range(ntri):
    verts = [1.0]
    for _ in range(2):
        r = np.exp(rng.uniform(np.log(0.2), np.log(2.0)))
        verts.append(1.0 + r * np.exp(2j * np.pi * rng.uniform()))
    verts.append(1.0)
    Y, st, dtm, ev = run(verts)
    if Y is None:
        print('triangle %d: FAIL after %d steps, %.2fs' % (k, st, dtm)); continue
    Yp, res, nd = T.polish(Y, H1)
    moved = wnorm(Yp - Y0, Y0) > 1e-6
    times.append(dtm); steps.append(st)
    print('triangle %d: %s, residual %.1e, %d steps (%d evals), %.2fs, (g, s) = (%.3f%+.3fj, %.3f%+.3fj)' % (
        k, 'moved' if moved else 'stay', res, st, ev, dtm, Yp[9].real, Yp[9].imag, Yp[10].real, Yp[10].imag))
print('median steps %d, median time %.2fs, mean time %.2fs; rejects %d of %d steps' % (
    np.median(steps), np.median(times), np.mean(times), T.stats['rejects'], T.stats['steps']))
