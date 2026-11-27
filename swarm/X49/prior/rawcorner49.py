"""X49 prior-art check: is the RAW model-J system (before M48's parameter-pivot elimination) empty at a guard corner?
Last updated 2026-11-27 11:54 by the prior-art check of X49 (Claude Opus 5.5)

usage: swarm/sw run X49 swarm/X49/prior/rawcorner49.py --h 0|sym --s 0|sym --g1 0|sym [--timeout 600]
j48.build_raw(10, h, s, 65521) gives model J's raw stage-10 (AX0) conditions after constant-pivot elimination only
(no h, s, s g1, h s g1 pivots). With the named parameters set to 0 (the corner face) and the others ring variables inverted by one guard,
msolve decides whether the raw system has a zero mod p on that face with every raw unknown free (integral raw jets).
UNIT: integral raw zeros never reduce to this face (the core's fatness there is an elimination artefact).
Non-unit: genuine raw residues at the corner (dimension printed). CLAIM level (one prime, one engine).
"""
import argparse, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M48'))
import j48
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('--h', default='0'); ap.add_argument('--s', default='0'); ap.add_argument('--g1', default='sym')
ap.add_argument('--timeout', type=float, default=600); ap.add_argument('--mem', type=float, default=2.5)
ap.add_argument('--out', default='swarm/X49/scratch/raw')
A = ap.parse_args()
p = 65521
t0 = time.time()
C, names, eqs, par_idx, info = j48.build_raw(10, A.h, A.s, p, quiet=True)
ig = names.index('g1')
used = sorted({j for e in eqs for m in e.monoms() for j, v in enumerate(m) if v})
unk = [j for j in used if j not in par_idx]
print('raw: %d eqs, %d terms, unknowns %d %s, params used %s, %.0f s' % (
    len(eqs), sum(len(e) for e in eqs), len(unk), [names[j] for j in unk],
    [names[j] for j in par_idx if j in used], time.time() - t0), flush=True)
symp = [j for j, v in zip(par_idx, (A.h, A.s, A.g1)) if v == 'sym']
zero = [j for j, v in zip(par_idx, (A.h, A.s, A.g1)) if v == '0']
V = [names[j] for j in unk] + [names[j] for j in symp] + ['zg']
pos = unk + symp
polys = []
for e in eqs:
    d = {}
    for m, c in zip(e.monoms(), e.coeffs()):
        if any(m[j] for j in zero):
            continue                                       # that parameter is 0 on the face
        assert all(m[j] == 0 for j in range(len(names)) if j not in pos), 'stray variable'
        key = tuple(m[j] for j in pos) + (0,)
        d[key] = (d.get(key, 0) + int(c)) % p
    d = {k: v for k, v in d.items() if v}
    if d:
        polys.append(d)
z = (0,) * len(unk)
polys.append({z + (1,) * len(symp) + (1,): 1, z + (0,) * len(symp) + (0,): p - 1})   # zg * (symbolic params) - 1
os.makedirs(A.out, exist_ok=True)
path = os.path.join(A.out, 'raw_h%s_s%s_g%s.ms' % (A.h, A.s, A.g1))
inf = msolve.write_input(path, polys, p, V, keep_unused=True)
print('input %s sha256 %s, %d polys in %d variables' % (path, inf.sha256, len(polys), len(V)), flush=True)
run = msolve.run_msolve(path, timeout=A.timeout, mode='g2', threads=4, cores='4-7', max_rss_gb=A.mem, linalg=44)
print('msolve: %s' % run.summary(), flush=True)
try:
    unit = run.answer.is_unit
except msolve.NoAnswerError as e:
    print('NO ANSWER (%s): unfinished, not a result' % e); sys.exit(3)
print('UNIT (no integral raw zero on this face)' if unit else 'NOT UNIT: %d basis elements' % len(run.answer.basis))
