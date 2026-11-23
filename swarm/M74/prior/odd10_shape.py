"""M74 prior-art check, step 1: the shape of the odd stage-10 block of M40's engine (never built before).

Model(p, LTOP=10) of swarm/M40/m40_engine.py (unchanged, imported by path), (h, g, s) symbolic as (ph, pg, ps), as in
M56/M70's Q-model but one prime. Checks: M40's validate() at a random point (it now covers the stage-10 odd rows: J(X0) X1
against Ccal x residual), and that the stage <= 9 part equals Model(p, 9) row by row. Reports per stage the odd rows,
per level the odd columns, which columns every stage-10 row sees (with entry sizes and whether the entry is free of jet
variables), and ranks at random points of the whole coordinate space: rank C9, rank M9 (M70: 26, 28), rank C10,
rank M10 (C10 = stages 4-10 against o3..o9; M10 = [C10 | c_P | c_u]); dim Pi10 = 2 - (rank M10 - rank C10).
Saves the build (polynomials as dicts) to $M74_TMP/odd10_p<p>.pkl for the staircase (odd10_staircase.py).
usage: odd10_shape.py [p] [npoints]
"""
import sys, os, time, pickle, random
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
sys.path.insert(0, ROOT)
import numpy as np
from m40_engine import Model, rref

TMP = os.environ.get('M74_TMP', '/tmp')
p = int(sys.argv[1]) if len(sys.argv) > 1 else 67108859
npts = int(sys.argv[2]) if len(sys.argv) > 2 else 3
PARAMS = {'ph': (1, 0, 0), 'pg': (0, 1, 0), 'ps': (0, 0, 1)}

t0 = time.time()
M10 = Model(p, 10, verbose=False)
B = M10.build(0, 0, 0, params=PARAMS, verbose=False)
print('Model(p=%d, LTOP=10) built in %.1fs: %d even names (+ params), odd columns %d' % (
    p, time.time() - t0, len(B['names']), len(M10.onames_all)), flush=True)
print('validate (random point, incl. stage-10 odd rows):', M10.validate(B, verbose=False), flush=True)
M9 = Model(p, 9, verbose=False)
B9 = M9.build(0, 0, 0, params=PARAMS, verbose=False)
odd9 = [(st, tuple(mon), {n: str(f) for n, f in d.items()}) for st, mon, d in B9['odd']]
odd10_low = [(st, tuple(mon), {n: str(f) for n, f in d.items()}) for st, mon, d in B['odd'] if st <= 9]
# names in B (LTOP=10) contain e9_* in addition; polynomials print with names, so string comparison is meaningful
print('stage <= 9 odd rows of LTOP=10 equal to LTOP=9 (labels and entries):', odd9 == odd10_low, flush=True)
inv9 = sorted(str(f) for st, mon, f in B9['inv'])
inv10_low = sorted(str(f) for st, mon, f in B['inv'] if st <= 9)
print('stage <= 9 even conditions equal:', inv9 == inv10_low, flush=True)

names = B['names']; cols = M10.onames_all
par = ('ph', 'pg', 'ps')
par_idx = [names.index(n) for n in par]
jet_idx = [i for i in range(len(names)) if i not in par_idx]
rows = B['odd']
stages = [st for st, mon, d in rows]
print('odd rows per stage:', {s: stages.count(s) for s in sorted(set(stages))})
levs = {}
for c in cols:
    k = c.split('_')[0]
    levs[k] = levs.get(k, 0) + 1
print('odd columns per level:', levs)
print('even names per level:', {L: sum(1 for n in names if n.startswith('e%d_' % L)) for L in range(3, 10)})


def desc(f):
    dg = f.degrees()
    jv = [names[k] for k in jet_idx if dg[k]]
    pe = [int(dg[k]) for k in par_idx]
    if not jv:
        if len(f) == 1:
            return 'MONO'
        return 'PAR%d' % len(f)
    return '%d/%dv' % (len(f), len(jv))


print('\nstage-10 odd rows: monomial, columns seen (MONO = const*monomial in (h,g,s); PARk = parameter-only, k terms; '
      'n/kv = n terms, k jet variables):')
for i, (st, mon, d) in enumerate(rows):
    if st != 10:
        continue
    seen = ['%s:%s' % (c, desc(d[c])) for c in cols if c in d]
    print('  row %2d %s: %s' % (i, tuple(int(x) for x in mon), ', '.join(seen)), flush=True)
e9 = [n for n in names if n.startswith('e9_')]
used9 = sorted(set(names[k] for st, mon, d in rows if st == 10 for f in d.values() for k, x in enumerate(f.degrees()) if x and names[k] in e9))
print('even level-9 coordinates in the stage-10 odd rows:', used9)
usedPq = sorted(set(names[k] for st, mon, d in rows if st == 10 for c in ('Pp', 'q11') if c in d
                    for k, x in enumerate(d[c].degrees()) if x and names[k] in e9))
print('  of these in the Pp/q11 columns:', usedPq)

# random points: ranks
rng = random.Random(7)
nC = len(cols) - 2
for t in range(npts):
    pt = {n: rng.randrange(1, p) for n in names}
    A = np.zeros((len(rows), len(cols)), dtype=np.int64)
    for i, (st, mon, d) in enumerate(rows):
        for j, c in enumerate(cols):
            if c in d:
                v = d[c].subs(pt)
                A[i, j] = 0 if v.is_zero() else int(v.leading_coefficient())
    r9 = [i for i in range(len(rows)) if stages[i] <= 9]
    c9 = [j for j, c in enumerate(cols) if c not in ('Pp', 'q11') and int(c[1]) <= 8]
    cPq = [cols.index('Pp'), cols.index('q11')]
    rk = lambda X: len(rref(X % p, p)[1]) if X.size else 0
    rC9 = rk(A[np.ix_(r9, c9)]); rM9 = rk(A[np.ix_(r9, c9 + cPq)])
    allC = list(range(nC))
    rC10 = rk(A[:, allC]); rM10 = rk(A)
    r10 = [i for i in range(len(rows)) if stages[i] == 10]
    c9new = [j for j, c in enumerate(cols) if c.startswith('o9_')]
    print('random point %d: rank C9 %d, rank M9 %d | rank C10 %d, rank M10 %d, dim Pi10 %d | stage-10 rows on o9 cols: rank %d; '
          'stage-10 rows on all C: rank %d' % (t, rC9, rM9, rC10, rM10, 2 - (rM10 - rC10),
                                                rk(A[np.ix_(r10, c9new)]), rk(A[np.ix_(r10, allC)])), flush=True)

with open(os.path.join(TMP, 'odd10_p%d.pkl' % p), 'wb') as fh:
    pickle.dump(dict(p=p, names=names, cols=cols, labels=[(st, tuple(int(x) for x in mon)) for st, mon, d in rows],
                     rows=[{c: {tuple(int(x) for x in m): int(v) for m, v in f.to_dict().items()} for c, f in d.items()}
                           for st, mon, d in rows],
                     u2_200={tuple(int(x) for x in m): int(v) for m, v in B['extras']['u2_200'].to_dict().items()}), fh)
print('saved %s; total %.1fs' % (os.path.join(TMP, 'odd10_p%d.pkl' % p), time.time() - t0), flush=True)
