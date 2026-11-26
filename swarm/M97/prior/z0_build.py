"""M97 prior-art check: (AX0)'s stage-9 jets and M63's F1..F4 at g = 0 in M40's engine, (h, s) symbolic, mod p.

Builds M40's stage-9 and stage-10 models at g = 0 with (h, s) as polynomial parameters (hh, ss), reduces the even
stage-9 system by constant pivots only (m40_red.reduce_even: no division by g, h or s), and composes M63's five
stage-10 rows functionals F1..F4 (f306189d; M63's e4_functions.py) with the stage-9 substitution (level-9 coordinates
and the remaining free coordinates kept symbolic, to check that F1..F4 do not depend on them).
Saves (pickle, git-ignored) the reduced system, F1..F4, kappa_6 (68342c39) and v = q + 4hs, for z0_ideal.py.
usage: swarm/sw run M97 swarm/M97/prior/z0_build.py P OUT.pkl
Last updated 2026-11-26 by M97's prior-art check (Claude Opus 5.5)
"""
import sys, os, time, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
from m40_engine import Model
import m40_red

p = int(sys.argv[1])
out = sys.argv[2]
t0 = time.time()
PAR = {'hh': (1, 0, 0), 'ss': (0, 0, 1)}          # (h, g, s) = hh (1,0,0) + ss (0,0,1): g = 0
M9 = Model(p, 9, verbose=True)
B9 = M9.build(0, 0, 0, params=PAR, verbose=False)
print('stage 9 built: %d names, %d invariant equations (%.1fs)' % (len(B9['names']), len(B9['inv']), time.time() - t0),
      flush=True)
assert M9.validate(B9, verbose=False)
Rd = m40_red.reduce_even(B9, verbose=True)
M10 = Model(p, 10, verbose=True)
B10 = M10.build(0, 0, 0, params=PAR, verbose=False)
assert M10.validate(B10, verbose=False)
print('stage 10 built: %d names (%.1fs)' % (len(B10['names']), time.time() - t0), flush=True)
ctx10 = B10['ctx']
n10 = list(ctx10.names())
G10 = dict(zip(n10, ctx10.gens()))
n9 = B9['names']
# the stage-9 substitution, carried into the stage-10 context (same coordinate names at levels 3-8: M63's Slice
# evaluates M9's points in M10's rows by name)
assert all(n in G10 for n in n9), 'stage-9 names missing at stage 10'


def to10(f):
    """an nmod_mpoly of B9's context -> B10's context, by names"""
    if f.is_zero():
        return ctx10.from_dict({})
    idx = [n10.index(n) for n in n9]
    d = {}
    for mon, c in f.to_dict().items():
        e = [0] * len(n10)
        for j, ej in enumerate(mon):
            if ej:
                e[idx[j]] = ej
        d[tuple(e)] = c
    return ctx10.from_dict(d)


imgs = list(ctx10.gens())
for i, n in enumerate(n9):
    if n in Rd['elim']:
        imgs[n10.index(n)] = to10(Rd['esub'][i])
rows10 = {tuple(int(x) for x in mon): f for stg, mon, f in B10['inv'] if stg == 10}
print('stage-10 invariant rows: %d (%s)' % (len(rows10), sorted(rows10)), flush=True)
b = {m: f.compose(*imgs) for m, f in rows10.items()}
hh, ss = G10['hh'], G10['ss']
R3 = b[(3, 0, 3)]
F = [b[(1, 0, 5)], b[(1, 1, 4)], 3 * R3 + b[(1, 2, 3)], b[(3, 1, 2)] + b[(1, 3, 2)] - 12 * (hh + 2 * ss) * R3]
l5o = b[(3, 2, 1)] + 2 * b[(1, 4, 1)] - 2 * (hh + 2 * ss) * (b[(3, 1, 2)] - b[(1, 3, 2)])
ev = set(Rd['ev']) | {'hh', 'ss'}
for i, f in enumerate(F + [l5o, R3]):
    used = [n10[j] for j, d in enumerate(f.degrees()) if d]
    extra = [n for n in used if n not in ev]
    print('%s: %d terms, total degree %d, variables outside the reduced stage-9 system: %s'
          % (['F1', 'F2', 'F3', 'F4', 'l5o', 'R3'][i], len(f), f.total_degree(), extra), flush=True)
# kappa_6 = -120 (3 e3_0 - e3_2 + 2 (h - s) e3_3 + h^2 (h - s)) (68342c39) and q + 4hs = -2 e3_3 (176699ef)
e3 = {n: imgs[n10.index(n)] for n in ('e3_0', 'e3_1', 'e3_2', 'e3_3')}
kap = -120 * (3 * e3['e3_0'] - e3['e3_2'] + 2 * (hh - ss) * e3['e3_3'] + hh * hh * (hh - ss))
qq = 2 * B10['extras']['u2_200'].compose(*imgs) if 'u2_200' in B10.get('extras', {}) else None
print('kappa_6: %d terms; e3 substitutions: %s' % (len(kap), {n: len(f) for n, f in e3.items()}), flush=True)
if qq is not None:
    print('q + 4hs + 2 e3_3 == 0: %s' % (qq + 4 * hh * ss + 2 * e3['e3_3']).is_zero(), flush=True)
inv10 = [to10(f) for f in Rd['inv']]
D = lambda f: f.to_dict()
pickle.dump(dict(p=p, names=n10, inv=[D(f) for f in inv10], F=[D(f) for f in F], l5o=D(l5o), R3=D(R3),
                 kappa=D(kap), e3={n: D(f) for n, f in e3.items()}, ev=Rd['ev'], free=Rd['free'], elim=Rd['elim'],
                 q=D(qq) if qq is not None else None),
            open(out, 'wb'))
print('saved %s (%.1fs)' % (out, time.time() - t0), flush=True)
