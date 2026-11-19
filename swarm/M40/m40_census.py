"""M40 census: the reduced statement (R) at every F_p-point of a line or plane in (h, g, s).

usage: m40_census.py p NAME spec          spec: 'h=*;g=6;s=0' (one or more coordinates '*': all of F_p; 'a..b' a range)
Appends one JSON record per point to runs/census_<NAME>_p<p>.jsonl (points already present are skipped) and prints
every point that is not generic: a chart count different from the commonest one, a rank drop, chart B non-empty, a
failure of the prescribed-velocity test, or a solver problem.
"""
import sys, os, json, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m40_engine import Model
import m40_slice

p = int(sys.argv[1]); name = sys.argv[2]; spec = sys.argv[3]
RUNS = m40_slice.RUNS
path = os.path.join(RUNS, 'census_%s_p%d.jsonl' % (name, p))
done = set()
if os.path.exists(path):
    for line in open(path):
        r = json.loads(line)
        done.add((r['h'], r['g'], r['s']))
rng = {}
for part in spec.split(';'):
    k, v = part.split('=')
    if v == '*':
        rng[k] = list(range(p))
    elif '..' in v:
        a, b = v.split('..'); rng[k] = list(range(int(a), int(b) + 1))
    else:
        rng[k] = [v]
M = Model(p, 9)
t0 = time.time(); n = 0
with open(path, 'a') as fh:
    for h, g, s in itertools.product(rng['h'], rng['g'], rng['s']):
        key = (str(h), str(g), str(s))
        if key in done or str(g) == '0':          # g = 0 is excluded by the hypothesis W != 0 of (AX)
            continue
        try:
            rec = m40_slice.slice_test(M, h, g, s, tag='cen_%s_p%d' % (name, p), threads=int(os.environ.get('THREADS', '1')))
        except Exception as e:      # a slice on which the model or the solver fails is recorded, not hidden
            rec = dict(h=str(h), g=str(g), s=str(s), p=p, charts={}, error=repr(e)[:300])
            rec['pass'] = False
        fh.write(json.dumps(rec) + '\n'); fh.flush()
        n += 1
        flag = (not rec.get('pass')) or any(o.get('dpi', 0) != 0 for ch in rec['charts'].values() for o in ch['orbits'])
        if flag:
            print(m40_slice.brief(rec) if 'error' not in rec else '(%s,%s,%s): ERROR %s' % (h, g, s, rec['error']), flush=True)
print('census %s p=%d: %d new points in %.0fs; file %s' % (name, p, n, time.time() - t0, os.path.relpath(path)), flush=True)
