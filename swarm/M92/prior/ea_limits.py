"""M92 prior-art check, first test: where do points of E_T go when the slicing plane moves from h = 1 to s = 0?

E_A (invariant stage-9 jets over (h, g, 0), q != 0, (1, -1) in Pi) is, at its isolated points, contained in the
closure of E_T (PRIOR_ART.md, Sec. "What is new"): every isolated point of E_A is the s -> 0 end of a branch of E_T.
This script takes random points of M79's union (E_T over h = 1, M70's kernel form, float64) and tracks each along the
plane family a h + b g + c s = d (M79's etfast.PlaneSys and trk.Tracker, unchanged) on the straight segment
p(t) = (1 - t) (1, 0, 0, 1) + t (0, 0, gamma, 0), gamma a random complex number, recording Y at t = 1 - 10^-k.
At t = 1 the plane is s = 0. Classification of the limit (numerical, float64, uncertified):
  EA     q = -2 e3_3 - 4 h s tends to a non-zero value while s -> 0 (a point of E_A, possibly complex)
  Q0     q / s stays bounded while s -> 0 (the branch meets s = 0 on the locus q = 0: not E_A)
  INF    |Y| grows without bound, or the tracker fails with |Y| large
  G0     g -> 0
  FAIL   tracker failure at moderate |Y|
usage: ea_limits.py N SEED [kmax]     (env M81_TMP / default swarm/M79/scratch/tmp: M70's cores)
"""
import sys, os, json, time
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79'))
from etfast import ETFast, PlaneSys
from trk import Tracker, ylift

N = int(sys.argv[1]); SEED = int(sys.argv[2]); KMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 9
OUT = os.environ.get('EA_OUT', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ea_limits_s%d.jsonl' % SEED))
tmp = os.environ.get('M81_TMP', os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp'))
S = ETFast(tmp); PS = PlaneSys(S); T = Tracker(PS, maxsteps=6000)
U = np.load(os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'union_final.npy'))
rng = np.random.default_rng(SEED)
idx = rng.choice(len(U), size=N, replace=False)
gamma = np.exp(2j * np.pi * rng.uniform()) * rng.uniform(0.5, 2.0)
p0 = np.array([1, 0, 0, 1], dtype=complex)
p1 = np.array([0, 0, gamma, 0], dtype=complex)
ts = [0.0] + [1.0 - 10.0 ** (-k / 2.0) for k in range(2, 2 * KMAX + 1)]   # t = 1 - 10^-1, 10^-1.5, ..., 10^-KMAX
verts = [(1 - t) * p0 + t * p1 for t in ts]


def summary(Y):
    h = Y[11]; g = Y[9]; s = Y[10]; q = -2 * Y[2] - 4 * h * s
    return dict(h=[h.real, h.imag], g=[g.real, g.imag], s=abs(s), q=abs(q), qs=abs(q) / max(abs(s), 1e-300),
                maxabs=float(np.max(np.abs(Y))), qc=[q.real, q.imag])


done = set()
if os.path.exists(OUT):
    for line in open(OUT):
        done.add(json.loads(line)['index'])
print('gamma', gamma, 'N', N, 'seed', SEED, 'out', OUT, flush=True)
with open(OUT, 'a') as fh:
    for i in idx:
        i = int(i)
        if i in done:
            continue
        t0 = time.time()
        Y = ylift(U[i], 1.0)
        Y, res0, nd0 = T.polish(Y, p0)
        rec = dict(index=i, gamma=[gamma.real, gamma.imag], res0=res0, stages=[])
        for k, (pa, pb) in enumerate(zip(verts[:-1], verts[1:])):
            Y1, st = T.edge(Y, pa, pb)
            if Y1 is None:
                rec['fail_at'] = k + 1
                rec['last'] = summary(Y)
                break
            Y = Y1
            rec['stages'].append(dict(k=k + 1, t=ts[k + 1], steps=st, **summary(Y)))
        rec['seconds'] = time.time() - t0
        st = rec['stages']
        # classification from the last two stages reached
        cls = 'FAIL'
        if st:
            a = st[-1]; b = st[-2] if len(st) > 1 else st[-1]
            gabs = abs(complex(*a['g']))
            qstab = abs(a['q'] - b['q']) < 0.05 * a['q']
            qsstab = abs(a['qs'] - b['qs']) < 0.05 * max(a['qs'], 1e-12)
            full = 'fail_at' not in rec
            if a['maxabs'] > 1e7 and a['maxabs'] > 3 * b['maxabs']:
                cls = 'INF'
            elif gabs < 1e-3 and a['s'] < 1e-3:
                cls = 'G0'
            elif a['s'] < 1e-3 and a['q'] > 1e-4 and qstab and a['qs'] > 2 * b['qs']:
                cls = 'EA' if (full and a['s'] < 1e-6) else 'EA?'
            elif a['s'] < 1e-3 and qsstab:
                cls = 'Q0' if (full and a['s'] < 1e-6) else 'Q0?'
            elif not full and rec['last']['maxabs'] > 1e6:
                cls = 'INF'
            else:
                cls = 'OTHER'
        rec['class'] = cls
        fh.write(json.dumps(rec) + '\n'); fh.flush()
        a = st[-1] if st else rec.get('last', {})
        print('%6d %-5s stages %d  h=%s g=%s s=%.1e q=%.3e q/s=%.3e maxabs %.1e  %.1fs' % (
            i, cls, len(st), np.round(complex(*a.get('h', [0, 0])), 4), np.round(complex(*a.get('g', [0, 0])), 4),
            a.get('s', np.nan), a.get('q', np.nan), a.get('qs', np.nan), a.get('maxabs', np.nan), rec['seconds']),
            flush=True)
