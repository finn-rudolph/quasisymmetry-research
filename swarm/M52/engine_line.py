"""M52: chart B of the (ii-a) first target on a LINE through M35's pcross (qslib.engines.axis): an independent
exporter and linear elimination; only the chart polynomial L is taken from this lane (over Q, from core row c4).

Last updated 2026-11-19 10:27 by M52 (Claude Opus 5.5)
usage: swarm/sw run M52 swarm/M52/engine_line.py --h0 1 [--p 65521] [--timeout 900]
pcross at stage 10 with h0 fixed, g0 symbolic, mode iia, parameter pivots allowed (its guards are recorded); pcross
eliminates s1 (s1 = num / piv) and keeps ni2; L = 64h0^3 nr2 - 36h0^2 g0 nr2 - 3h0 g0^2 nr2 - h0 g0 s1 - 96h0 nr2^2
- 8g0 nr2^2 - 4h0 nr2 is translated by s1 -> num/piv (multiplied by piv).  That s1 is the same coordinate in both
engines was checked at a point (engine.py --s1coef: identical minimal polynomials).  The chart B system: pcross's
conditions + piv*L = 0, inverse zt * nr2 * g0 * (8h0 + g0) * (pcross guards) - 1; msolve -g 2.  A [1] says: on the
line, no stage-10 jet with nr2 != 0 and L = 0 off the listed guards (mod p).
"""
import argparse, json, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from qslib import msolve
from qslib.engines import axis

ap = argparse.ArgumentParser()
ap.add_argument('--h0', default='1')
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--timeout', type=float, default=900)
ap.add_argument('--threads', type=int, default=4)
A = ap.parse_args()
p = A.p
t0 = time.time()
S = axis.axis_system(L=10, par=dict(h0=A.h0, g0='sym'), p=p, vac=True, mode='iia', parameter_pivots=True)
names = list(S.names)
ctx = S.polys[0].context()
gen = dict(zip(names, ctx.gens()))
rec = [e for e in S.eliminated if e[0] == 's1']
assert rec, 's1 not eliminated'
_, num, piv = rec[0]
h0 = int(A.h0) % p
g0 = gen['g0']
nr2 = gen['nr2']
# L with s1 -> num/piv, times piv
Lp = (64 * h0**3 * nr2 - 36 * h0**2 * g0 * nr2 - 3 * h0 * g0**2 * nr2 - 96 * h0 * nr2**2 - 8 * g0 * nr2**2 - 4 * h0 * nr2) * piv \
     - h0 * g0 * num
guard = nr2 * g0 * (8 * h0 + g0)
for g in S.guards:
    guard = guard * g
used = [n for i, n in enumerate(names) if any(f.degrees()[i] for f in S.polys + [Lp, guard])]
path = os.path.join(ROOT, 'swarm', 'M52', 'work', 'engB_h%s_p%d.ms' % (A.h0, p))
info = msolve.write_input(path, S.polys + [Lp], p, used, target=guard, aux_last=True)
res = dict(h0=A.h0, p=p, n_raw=S.n_raw, n=len(S.polys) + 1, variables=info.variables, guards=[str(g) for g in S.guards],
           s1_pivot=str(piv)[:80], gen_seconds=round(time.time() - t0, 1), max_terms=max(len(f) for f in S.polys + [Lp]),
           degrees=sorted(int(f.total_degree()) for f in S.polys + [Lp]))
print('ENGINE_LINE_INPUT', json.dumps(res), flush=True)
r = msolve.run_msolve(path, timeout=A.timeout, mode='g2', threads=A.threads, max_pairs=300, linalg=44 if p > 2**15 else None)
res.update(answer=('unit' if r.answer.is_unit else 'NON-UNIT (not sound with -l 44)') if r.answer.ok else
           'NO ANSWER: ' + r.answer.reason[:80], seconds=round(r.seconds, 1), rss_mb=(r.max_rss_kb or 0) // 1024)
print('ENGINE_LINE', json.dumps(res), flush=True)
