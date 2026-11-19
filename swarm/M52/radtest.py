"""M52: which chart polynomials vanish on the variety of the stage-9 chart polynomials (radical membership,
Rabinowitsch), at a point.  Last updated 2026-11-19 09:00 by M52 (Claude Opus 5.5)
usage: swarm/sw run M52 swarm/M52/radtest.py POINT.ms LABELS [BASE]  (chart.py --at file with all polynomials; LABELS = the
       chart's kept_labels in order; BASE = labels of the base system, default c0..c11)"""
import os, sys, json
sys.path.insert(0, '/home/d92/Code/mhd')
from qslib import msolve
path, labels = sys.argv[1], sys.argv[2].split(',')
P = msolve.parse_input(open(path).read())
names = list(P.variables)
zt = names.index('zt')
inv = [f for f in P.polys if any(m[zt] for m in f)][0]
F = [f for f in P.polys if not any(m[zt] for m in f)]
assert len(F) == len(labels)
base = set(sys.argv[3].split(',')) if len(sys.argv) > 3 else {'c%d' % k for k in range(12)}
s9 = [f for f, l in zip(F, labels) if l in base]
out = {}
for f, l in zip(F, labels):
    if l in base:
        continue
    names2 = names + ['zf']
    ext = lambda g: {m + (0,): c for m, c in g.items()}
    zf = {tuple([0] * len(names)) + (1,): 1}
    # f * zf - 1
    tgt = {m + (1,): c for m, c in f.items()}
    tgt[tuple([0] * len(names2))] = (tgt.get(tuple([0] * len(names2)), 0) - 1) % P.char
    q = 'swarm/M52/work/rad_%d.ms' % os.getpid()
    msolve.write_input(q, [ext(g) for g in s9] + [ext(inv), tgt], P.char, names2)
    r = msolve.run_msolve(q, timeout=120, mode='g2', threads=4)
    out[l] = 'in radical' if (r.answer.ok and r.answer.is_unit) else ('NOT in radical' if r.answer.ok else 'no answer')
    for x in (q, q + '.out'):
        if os.path.exists(x):
            os.remove(x)
print(json.dumps(out))
