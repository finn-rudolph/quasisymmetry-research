"""Task lists for the uniform measurement (swarm/M273/cluster/measure.py).

Every module of lean-pressure (QS.lean and QS/**.lean) with its path, the sha256 of its source and a prior cost
used only to order the run (longest first): the largest recorded time (scratch/M273/coverage_plus.json, from
swarm/M273/brief/coverage.py and register_extra.py), else source bytes / 1e5 s. Modules with a recorded time of
at least GIANT seconds go to tasks_giants.txt, the rest to tasks_main.txt. Also writes tasks_smoke.txt.
Usage: python swarm/M273/make_tasks.py [GIANT=2000]
"""
import hashlib, json, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
LP = os.path.join(ROOT, 'lean-pressure')
OUT = os.path.join(ROOT, 'swarm', 'M273', 'cluster')
giant = float(sys.argv[1]) if len(sys.argv) > 1 else 2000.0
best = {}
cp = os.path.join(ROOT, 'scratch', 'M273', 'coverage_plus.json')
if os.path.exists(cp):
    best = json.load(open(cp))['best']
rows = []
paths = [os.path.join(LP, 'QS.lean')]
for dp, _, fs in os.walk(os.path.join(LP, 'QS')):
    paths += [os.path.join(dp, f) for f in fs if f.endswith('.lean')]
for p in paths:
    rel = os.path.relpath(p, LP)
    m = rel[:-5].replace('/', '.')
    data = open(p, 'rb').read()
    prior = best.get(m, len(data) / 1e5)
    rows.append((prior, m, rel, hashlib.sha256(data).hexdigest()))
rows.sort(key=lambda r: (-r[0], r[1]))
main = [r for r in rows if not (r[1] in best and best[r[1]] >= giant)]
big = [r for r in rows if r[1] in best and best[r[1]] >= giant]
smoke = ['QS.Defs.Space','QS.Statements.PressureRigidity', 'QS.Proofs.PressureRigidity']
smoke = [r for r in rows if r[1] in smoke]
for name, rs in (('tasks_main.txt', main), ('tasks_giants.txt', big), ('tasks_smoke.txt', smoke)):
    with open(os.path.join(OUT, name), 'w') as f:
        f.write('# module path sha256 prior_seconds (lean-pressure at the checkout; make_tasks.py)\n')
        for prior, m, rel, sha in rs:
            f.write('%s %s %s %.1f\n' % (m, rel, sha, prior))
    print(name, len(rs), 'modules, prior sum %.0f s' % sum(r[0] for r in rs))
