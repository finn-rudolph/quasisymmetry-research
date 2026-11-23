"""M74 prior-art check, step 2: M70's monomial-pivot staircase (swarm/M70/oddcore_q.py, same greedy rule) on the
linearised odd matrix of stages 4-10 of M40's engine (44 rows x 37 C columns + Pp, q11), mod one prime.

Modes:
  slice h g s : (h, g, s) numeric (random slice); a pivot is an entry free of jet variables (a non-zero constant at the
                slice: monomials in (h, g, s) and also non-monomial parameter polynomials). This is the permissive form
                of "jet-independent": if it finds no row isolating (Pp, q11), the symbolic staircase (fewer pivots)
                cannot either.
  sym         : (h, g, s) symbolic (ph, pg, ps); a pivot is a constant times a monomial in (h, g, s) (M70's rule); the
                monomial content in (h, g, s) of each changed row is removed.
Phase 1 pivots only among the rows of stages <= 9 (this reproduces M70's 22 pivots and core rows 12, 16, 18, 21, 22, 27
in sym mode); phase 2 then pivots among all remaining rows (stage-10 rows and the stage-9 core rows). Eliminations act
on all rows in both phases. Greedy score as in M70: (terms of the row, degree of the pivot).
Reported: pivots, rows without pivot, C columns without pivot and which of them vanish on the remaining rows, the
support of every remaining row; then the decisive test: constant vectors lam with lam * (core C block) = 0 identically
(the jet-independent combinations; in slice mode constants = rational functions of (h, g, s) evaluated at the slice) and
what they give on (Pp, q11); and at random jet points the rank of the core C block and of the core.
usage: odd10_staircase.py p slice h g s | p sym     [--maxterms N]
"""
import sys, os, time, random
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
sys.path.insert(0, ROOT)
from fractions import Fraction
import numpy as np
from m40_engine import Model, rref

args = sys.argv[1:]
p = int(args[0]); mode = args[1]
maxterms = None
if '--maxterms' in args:
    maxterms = int(args[args.index('--maxterms') + 1])
t0 = time.time()
M = Model(p, 10, verbose=False)
if mode == 'slice':
    h, g, s = [Fraction(a) for a in args[2:5]]
    B = M.build(h, g, s, verbose=False)
    par_names = ()
else:
    B = M.build(0, 0, 0, params={'ph': (1, 0, 0), 'pg': (0, 1, 0), 'ps': (0, 0, 1)}, verbose=False)
    par_names = ('ph', 'pg', 'ps')
assert M.validate(B, verbose=False)
names = B['names']; ctx = B['ctx']; cols = M.onames_all; ncol = len(cols)
par_idx = [names.index(n) for n in par_names]
jet_idx = [i for i in range(len(names)) if i not in par_idx]
ZERO = ctx.from_dict({})
rows = B['odd']; stages = [st for st, mon, d in rows]; labels = [tuple(int(x) for x in mon) for st, mon, d in rows]
A = [[d.get(c, ZERO) for c in cols] for (st, mon, d) in rows]
Ccols = [j for j, c in enumerate(cols) if c not in ('Pp', 'q11')]
print('mode %s %s p=%d: odd matrix %d x %d (C %d + Pp, q11), %d terms; built and validated in %.1fs' % (
    mode, args[2:5] if mode == 'slice' else '', p, len(A), ncol, len(Ccols), sum(len(f) for r in A for f in r),
    time.time() - t0), flush=True)


def mono_content(row):
    if not par_idx:
        return row
    nz = [f for f in row if not f.is_zero()]
    if not nz:
        return row
    mins = None
    for f in nz:
        for exps in f.monoms():
            e = [int(exps[k]) for k in par_idx]
            mins = e if mins is None else [min(a, b) for a, b in zip(mins, e)]
            if not any(mins):
                return row
    ex = [0] * len(names)
    for k, e in zip(par_idx, mins):
        ex[k] = e
    mon = ctx.from_dict({tuple(ex): 1})
    return [f if f.is_zero() else f // mon for f in row]


def is_pivot(f):
    if f.is_zero() or len(f) != 1:
        return False
    dg = f.degrees()
    return not any(dg[k] for k in jet_idx)


used_r, used_c, log = [], set(), []


def run_phase(allowed_rows, tag):
    while True:
        best = None
        for i in allowed_rows:
            if i in used_r:
                continue
            for j in Ccols:
                if j in used_c:
                    continue
                f = A[i][j]
                if not is_pivot(f):
                    continue
                score = (sum(len(x) for x in A[i]), f.total_degree())
                if best is None or score < best[0]:
                    best = (score, i, j)
        if best is None:
            return
        _, i, j = best
        piv = A[i][j]
        used_r.append(i); used_c.add(j)
        for k in range(len(A)):
            if k in used_r or A[k][j].is_zero():
                continue
            a = A[k][j]
            A[k] = mono_content([piv * A[k][t] - a * A[i][t] for t in range(ncol)])
        rem = [k for k in range(len(A)) if k not in used_r]
        mx = max(sum(len(x) for x in A[k]) for k in rem) if rem else 0
        log.append((tag, i, stages[i], cols[j], str(piv)))
        print('  %s pivot %2d: row %2d (stage %d) col %-5s = %s; largest remaining row %d terms (%.0fs)' % (
            tag, len(log), i, stages[i], cols[j], piv, mx, time.time() - t0), flush=True)
        if maxterms and mx > maxterms:
            print('STOP: row size above --maxterms', flush=True)
            sys.exit(2)


run_phase([i for i in range(len(A)) if stages[i] <= 9], 'phase1')
left1 = [i for i in range(len(A)) if i not in used_r and stages[i] <= 9]
print('after phase 1: %d pivots; stage<=9 rows without pivot %s; C columns without pivot %s' % (
    len(log), left1, [cols[j] for j in Ccols if j not in used_c]), flush=True)
run_phase(list(range(len(A))), 'phase2')
left = [i for i in range(len(A)) if i not in used_r]
left_c = [j for j in Ccols if j not in used_c]
zero_c = [j for j in left_c if all(A[i][j].is_zero() for i in left)]
core_c = [j for j in left_c if j not in zero_c]
jP, jq = cols.index('Pp'), cols.index('q11')
print('\npivots: %d (phase 1: %d, phase 2: %d)' % (len(log), sum(1 for l in log if l[0] == 'phase1'),
                                                 sum(1 for l in log if l[0] == 'phase2')))
print('rows without pivot (row, stage, monomial): %s' % [(i, stages[i], labels[i]) for i in left])
print('C columns without pivot: %s; identically zero on the rows without pivot: %s' % (
    [cols[j] for j in left_c], [cols[j] for j in zero_c]))
print('core C columns: %s' % [cols[j] for j in core_c])
iso = []
for i in left:
    seen = [cols[j] for j in core_c if not A[i][j].is_zero()]
    pq = [c for c, j in (('Pp', jP), ('q11', jq)) if not A[i][j].is_zero()]
    sz = ['%s:%d' % (cols[j], len(A[i][j])) for j in core_c + [jP, jq] if not A[i][j].is_zero()]
    if not seen and pq:
        iso.append(i)
    print('  row %2d (stage %d, %s): sees C %s, sees %s; terms %s' % (i, stages[i], labels[i], seen, pq, ' '.join(sz)),
          flush=True)
print('rows supported on (Pp, q11) alone: %s' % iso)

import pickle
with open(os.path.join(os.environ.get('M74_TMP', '/tmp'), 'core10_%s_p%d.pkl' % (mode, p)), 'wb') as fh:
    pickle.dump(dict(names=names, cols=cols, left=left, core_c=[cols[j] for j in core_c], labels=[labels[i] for i in left],
                     stages=[stages[i] for i in left],
                     core=[[{tuple(int(x) for x in m): int(c) for m, c in A[i][j].to_dict().items()} for j in core_c + [jP, jq]]
                           for i in left],
                     u2_200={tuple(int(x) for x in m): int(c) for m, c in B['extras']['u2_200'].to_dict().items()}), fh)
for i in iso:
    print('  row %d: Pp entry %s ; q11 entry %s' % (i, str(A[i][jP])[:300], str(A[i][jq])[:300]))

# decisive: constant combinations of the remaining rows that kill the core C block identically
mons = {}
for i in left:
    for j in core_c:
        for m in A[i][j].monoms():
            mons.setdefault((j, tuple(int(x) for x in m)), len(mons))
Cf = np.zeros((len(left), len(mons)), dtype=np.int64)
for a, i in enumerate(left):
    for j in core_c:
        for m, c in A[i][j].to_dict().items():
            Cf[a, mons[(j, tuple(int(x) for x in m))]] = int(c) % p
rk = lambda X: len(rref(X % p, p)[1]) if X.size else 0
rCf = rk(Cf)
print('\nconstant (jet-independent) combinations lam of the %d remaining rows with lam * core C = 0 identically: '
      'dimension %d (coefficient matrix %d x %d, rank %d)' % (len(left), len(left) - rCf, Cf.shape[0], Cf.shape[1], rCf),
      flush=True)
if len(left) - rCf > 0:
    from m40_engine import nullspace
    Lk = nullspace(Cf.T.copy() % p, p)
    for t in range(Lk.shape[1]):
        lam = [int(x) for x in Lk[:, t]]
        fP = ZERO; fq = ZERO
        for c, i in zip(lam, left):
            if c:
                fP = fP + c * A[i][jP]; fq = fq + c * A[i][jq]
        print('  lam %d: support rows %s; lam*Pp %d terms, lam*q11 %d terms; equal: %s; lam*Pp = %s; lam*q11 = %s' % (
            t, [i for c, i in zip(lam, left) if c], len(fP), len(fq), fP == fq, str(fP)[:200], str(fq)[:200]),
            flush=True)

# ranks at random jet points
rng = random.Random(11)
for t in range(3):
    pt = {n: rng.randrange(1, p) for n in names}
    ev = lambda f: 0 if f.is_zero() else (lambda v: 0 if v.is_zero() else int(v.leading_coefficient()))(f.subs(pt))
    X = np.array([[ev(A[i][j]) for j in core_c + [jP, jq]] for i in left], dtype=np.int64)
    rC = rk(X[:, :len(core_c)]); rM = rk(X)
    print('random jet point %d: core %d x (%d + 2): rank core C %d, rank core %d, dim Pi %d' % (
        t, len(left), len(core_c), rC, rM, 2 - (rM - rC)), flush=True)
print('total %.1fs' % (time.time() - t0), flush=True)
