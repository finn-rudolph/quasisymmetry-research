"""M104: covering weight search for weighted F4 (K70) on ANY msolve input (M88's wsearch88.py made generic): integer
weights w_j in 1..B on the unknowns (parameters weight 1, guard rows ignored) such that every unknown occurs in some
weighted top form of the other rows (M60's criterion), with a small maximal weighted degree, then a small sum of the
top degrees. Hill climbing from the all-ones vector and from random starts, one coordinate +-1 per step, objective
(uncovered unknowns, max weighted degree, sum of top degrees), lexicographic. Heuristic: the runs decide.
Last updated 2026-11-26 15:50 by lane M104 (Claude Opus 5.5)

usage: swarm/sw run <ID> swarm/M104/wsearch104.py IN.ms --par g0 --guard tg [--B 8] [--starts 20] [--seed 1]
          [--write OUT.ms]        (OUT: IN with the best vector substituted, unknowns only, by the Kummer substitution)
Prints the best vector as v=w,... (the --w syntax of prof104.py --rekummer) and its objective.
"""
import argparse, os, random, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('inp'); ap.add_argument('--par', required=True); ap.add_argument('--guard', required=True)
ap.add_argument('--B', type=int, default=8); ap.add_argument('--starts', type=int, default=20)
ap.add_argument('--seed', type=int, default=1); ap.add_argument('--write', default='')
a = ap.parse_args()
P = msolve.parse_input(open(a.inp).read(), a.inp)
assert P.report.ok, P.report.summary()
names = list(P.variables)
par = [names.index(v) for v in a.par.split(',')]
guard = [names.index(v) for v in a.guard.split(',')]
unk = [j for j in range(len(names)) if j not in par and j not in guard]
rows = []
for f in P.polys:
    E = np.array(list(f.keys()), dtype=np.int64)
    if E[:, guard].any():
        continue
    rows.append((E[:, unk], E[:, par].sum(axis=1)))
present = np.zeros(len(unk), bool)
for U, _ in rows:
    present |= (U > 0).any(axis=0)
print('%s: %d rows without guards, %d unknowns (%d occur), parameters %s'
      % (os.path.basename(a.inp), len(rows), len(unk), present.sum(), [names[j] for j in par]))


def objective(w):
    cover = np.zeros(len(unk), bool)
    maxd = sumd = 0
    for U, Pd in rows:
        d = U @ w + Pd
        top = d.max()
        maxd = max(maxd, int(top))
        sumd += int(top)
        cover |= (U[d == top] > 0).any(axis=0)
    return (int((present & ~cover).sum()), maxd, sumd)


rng = random.Random(a.seed)
best = None
for s in range(a.starts):
    w = np.ones(len(unk), np.int64) if s == 0 else np.array([rng.randint(1, a.B) for _ in unk], np.int64)
    cur = objective(w)
    improved = True
    while improved:
        improved = False
        order = list(range(len(unk)))
        rng.shuffle(order)
        for j in order:
            for dlt in (1, -1):
                if not 1 <= w[j] + dlt <= a.B:
                    continue
                w[j] += dlt
                o = objective(w)
                if o < cur:
                    cur, improved = o, True
                else:
                    w[j] -= dlt
    if best is None or cur < best[0]:
        best = (cur, w.copy())
        print('start %d: uncovered %d, max degree %d, sum %d' % (s, *cur), flush=True)
cur, w = best
vec = ','.join('%s=%d' % (names[j], int(x)) for j, x in zip(unk, w))
print('BEST uncovered %d, max weighted degree %d, sum %d (all ones: %s)' % (*cur, objective(np.ones(len(unk), np.int64))))
print('WEIGHTS ' + vec)
if a.write:
    K = {j: int(x) for j, x in zip(unk, w)}
    polys = []
    for f in P.polys:
        d = {}
        for e, c in f.items():
            e2 = tuple(x * K.get(j, 1) for j, x in enumerate(e))
            d[e2] = (d.get(e2, 0) + c) % P.char
        polys.append(d)
    msolve.write_input(a.write, polys, P.char, variables=names, keep_unused=True)
    print('wrote %s' % a.write)
