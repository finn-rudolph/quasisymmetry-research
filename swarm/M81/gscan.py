"""M81: the five informative rows near g = 0 on CORE10's stage-9 cover (numerical, float64).
From a certified point's CORE10 stage-9 point at (1, g0, s0), continue the stage-9 point (core[0..4] = 0, all five
x free) in g towards 0 at fixed h = 1, s = s0 (g_k = g0 q^k), and print log10 |row_i| / f_abs_i and log10 N.  The
continued points are stage-9 jets (not E_T jets): the scan tests whether the rows vanish at g = 0 on the cover.
usage: gscan.py POINTS.jsonl INDEX [Q KMAX]"""
import sys, os, json, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c10f, c10

pp, idx = sys.argv[1], int(sys.argv[2])
qf = float(sys.argv[3]) if len(sys.argv) > 3 else 0.8
kmax = int(sys.argv[4]) if len(sys.argv) > 4 else 50
r = [json.loads(l) for l in open(pp) if json.loads(l)['index'] == idx][0]
CG = c10f.CoreG()
x = np.array([float(v) for v in r['x25']])
g0, s0 = r['g'], r['s']
print('# gscan from index %d: (h, g0, s0) = (1, %.6f, %.6f); certified log10 rho %s' % (
    idx, g0, s0, ' '.join('%.2f' % w['log10rel'] for w in r['rows'])))
xp = None; gp = None
lg, lg_end = math.log(abs(g0)), math.log(abs(g0)) + kmax * math.log(qf)
dl = 0.01
sg = 1.0 if g0 > 0 else -1.0
k = 0; nxt = lg
gprev = g0
while lg > lg_end and dl > 1e-7:
    lt = max(lg - dl, lg_end)
    g = sg * math.exp(lt)
    xs = x if xp is None else x + (x - xp) * (g - gprev) / (gprev - gp)
    xn, res = CG.core_newton(xs, (1.0, g, s0), fix=(), its=8, tol=1e-15)
    if not res < 1e-12 or np.max(np.abs(xn - x) / np.maximum(np.abs(x), 1.0)) > 0.05:
        dl *= 0.5
        continue
    xp, gp, x, gprev, lg = x, gprev, xn, g, lt
    dl = min(dl * 1.5, 0.05)
    if lg <= nxt:
        rows = CG.rowvals(x, (1.0, g, s0))
        L = [math.log10(abs(v) / fa) for v, fa in rows]
        print('g %.3e  log10|g| %6.2f  log10 rho %s  log10 N %6.2f  max|x| %.1e' % (
            g, math.log10(abs(g)), ' '.join('%6.2f' % v for v in L), max(L), np.max(np.abs(x))))
        nxt -= math.log(10) / 4
print('# end at g %.3e (step %.1e)' % (gprev, dl))
