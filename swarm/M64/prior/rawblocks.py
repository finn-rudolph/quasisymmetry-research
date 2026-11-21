"""M64 prior-art check, first test (U3 / I19): where do CORE10's 18 monomial pivots come from?

Builds M31's raw symbolic (AX)(i) export at L = 10 (qexp, (h0, g0, s0) symbolic, about 30 s) and, for every stage w,
looks at the coefficients of CORE10's pivot unknowns of that stage (M43's elimination list, read from
rounds/R8/cluster_out/M43_CORE10/coresym_L10_summary.json) in the raw rows:
  - are they parameter-only (functions of (h0, g0, s0) only), and what are their irreducible factors;
  - the k x k minors of the per-stage block (rows of stage w x pivot unknowns of stage w): their factor sets;
  - which raw unknowns first appear at which stage, and which cancel (free directions such as s6v);
then the exponent-difference lattice of all 55 raw conditions (diagonal weighted homogeneity / torus action, with the
parameters weighted).
usage (repository root): swarm/sw run M64 swarm/M64/prior/rawblocks.py
Written 2026-11-21 by the brief writer of M64 (Claude Opus 5.5).
"""
import sys, os, time, json, itertools
from fractions import Fraction
sys.path.insert(0, os.path.join('swarm', 'M31'))
import qexp
from flint import fmpq_mat, fmpq

t0 = time.time()
E = qexp.QEng(10, 'sym', 'sym', 'sym', verbose=False)
for w in range(5, 11):
    E.solve_stage(w)
names, ix = E.names, E.ix
PARS = ('h0', 'g0', 's0')
conds = E.conditions
print('raw conditions: %d (%.1fs); per stage %s' % (len(conds), time.time() - t0,
      {w: sum(1 for st, l, f in conds if st == w) for w in range(5, 11)}), flush=True)

summ = json.load(open('rounds/R8/cluster_out/M43_CORE10/coresym_L10_summary.json'))
elim = summ['elim']
print('CORE10 elimination list (var, stage, pivot):')
for v, st, p in elim:
    print('   %-5s stage %2d  %s' % (v, st, p))


def used(f):
    return {names[i] for i, d in enumerate(f.degrees()) if d}


def par_only(c):
    return used(c) <= set(PARS)


def fac(c):
    """factorisation as a short string: const * f1^e1 * ..."""
    if c.is_zero():
        return '0'
    co, fs = c.factor()
    parts = [str(co)] + ['(%s)^%d' % (str(b), e) if e > 1 else '(%s)' % str(b) for b, e in fs]
    return ' * '.join(parts)


def is_monomial_times_const(c):
    return (not c.is_zero()) and len(c) == 1


# first appearance of every unknown
first = {}
for st, lab, f in conds:
    for n in used(f):
        if n not in PARS:
            first.setdefault(n, st)
allunk = sorted(first, key=lambda n: (first[n], n))
print('\nunknowns by first stage:')
for w in range(5, 11):
    print('   stage %2d: %s' % (w, [n for n in allunk if first[n] == w]))
present = set(first)
declared = [n for n in names if n not in PARS and not n.startswith('c') and n != 'zg']
print('declared line unknowns absent from all 55 conditions:', [n for n in declared if n not in present])

# per stage: coefficients of the pivot unknowns of that stage in the raw rows (and in lower-stage rows)
print('\n=== coefficients of CORE10 pivot unknowns in raw rows ===')
piv_by_stage = {}
for v, st, p in elim:
    piv_by_stage.setdefault(st, []).append(v)
nonmono_factors = {}
for v, st, p in elim:
    iv = ix[v]
    lines = []
    for st2, lab, f in conds:
        d = f.degrees()[iv]
        if not d:
            continue
        cf = f.derivative(iv)
        if d == 1 and par_only(cf):
            fs = fac(cf)
            lines.append('%s(st%d): %s' % (lab, st2, fs))
            co, ff = cf.factor()
            for b, e in ff:
                if len(b) > 1:
                    nonmono_factors.setdefault(str(b), set()).add(v)
        else:
            lines.append('%s(st%d): deg %d, coef %s' % (lab, st2, d, 'involves %s' % sorted(used(cf) - set(PARS))))
    print('%s (CORE10 stage %d, pivot %s): in %d rows' % (v, st, p, len(lines)))
    for ln in lines:
        print('      ' + ln[:200])
print('\nnon-monomial irreducible factors of parameter-only pivot-unknown coefficients:',
      {k: sorted(v) for k, v in nonmono_factors.items()})

# per-stage block minors
print('\n=== per-stage blocks: rows of stage w x CORE10 pivot unknowns of stage w ===')
for w in range(5, 11):
    U = piv_by_stage.get(w, [])
    if not U:
        continue
    rows = [(lab, f) for st, lab, f in conds if st == w and any(f.degrees()[ix[v]] for v in U)]
    # matrix of coefficients; only parameter-only linear entries are allowed
    M = []
    ok = True
    for lab, f in rows:
        r = []
        for v in U:
            iv = ix[v]
            d = f.degrees()[iv]
            if d == 0:
                r.append(None)
            else:
                cf = f.derivative(iv)
                if d != 1 or not par_only(cf):
                    ok = False
                r.append(cf)
        M.append((lab, r))
    k = len(U)
    print('stage %d: unknowns %s, %d rows contain them, all entries linear & parameter-only: %s' % (w, U, len(rows), ok))
    pattern = ['%-10s %s' % (lab, ''.join('X' if c is not None else '.' for c in r)) for lab, r in M]
    for p_ in pattern:
        print('      ' + p_)
    if not ok:
        continue
    # all k x k minors
    zero = E.zero
    factor_sets = {}
    nmin = 0
    nmono = 0
    for sub in itertools.combinations(range(len(M)), k):
        A = [[(M[i][1][j] if M[i][1][j] is not None else zero) for j in range(k)] for i in sub]
        # Laplace / permutation expansion (k <= 4)
        det = zero
        for perm in itertools.permutations(range(k)):
            sgn = 1
            for a in range(k):
                for b in range(a + 1, k):
                    if perm[a] > perm[b]:
                        sgn = -sgn
            t = E.one
            for a in range(k):
                t = t * A[a][perm[a]]
                if t.is_zero():
                    break
            if not t.is_zero():
                det = det + t if sgn > 0 else det - t
        if det.is_zero():
            continue
        nmin += 1
        co, fs = det.factor()
        key = tuple(sorted((str(b), e) for b, e in fs))
        factor_sets[key] = factor_sets.get(key, 0) + 1
        if len(det) == 1:
            nmono += 1
    print('   non-zero %dx%d minors: %d, of which constant*monomial: %d' % (k, k, nmin, nmono))
    for key, cnt in sorted(factor_sets.items(), key=lambda kv: -kv[1])[:8]:
        print('      %3d x  %s' % (cnt, ' * '.join('(%s)^%d' % (b, e) for b, e in key)))

# exponent-difference lattice (diagonal torus actions), parameters included
print('\n=== exponent-difference lattice of the 55 raw conditions ===')
vars_used = sorted({n for st, lab, f in conds for n in used(f)}, key=lambda n: ix[n])
pos = {n: i for i, n in enumerate(vars_used)}
diffs = []
for st, lab, f in conds:
    ex = list(f.to_dict().keys())
    e0 = [ex[0][ix[n]] for n in vars_used]
    for e in ex[1:]:
        diffs.append([e[ix[n]] - e0[j] for j, n in enumerate(vars_used)])
nv = len(vars_used)
# rank via fmpq_mat on a subsample-free stacking (rows may be many: reduce incrementally)
basis = fmpq_mat(0, nv)
rows_acc = []
rk = 0
for dvec in diffs:
    rows_acc.append(dvec)
    if len(rows_acc) >= 400:
        Mx = fmpq_mat(len(rows_acc), nv, [fmpq(a) for r in rows_acc for a in r])
        R, rk = Mx.rref()
        rows_acc = [[int(R[i, j]) if R[i, j].q == 1 else R[i, j] for j in range(nv)] for i in range(rk)]
if rows_acc:
    Mx = fmpq_mat(len(rows_acc), nv, [fmpq(a) if not isinstance(a, fmpq) else a for r in rows_acc for a in r])
    R, rk = Mx.rref()
print('variables (%d): %s' % (nv, vars_used))
print('rank of exponent differences: %d of %d -> %d-dimensional space of diagonal weightings' % (rk, nv, nv - rk))
# kernel
Mx = fmpq_mat(rk, nv, [R[i, j] for i in range(rk) for j in range(nv)])
pivc = []
for i in range(rk):
    j = next(j for j in range(nv) if Mx[i, j] != 0)
    pivc.append(j)
freec = [j for j in range(nv) if j not in pivc]
for j in freec:
    wv = [fmpq(0)] * nv
    wv[j] = fmpq(1)
    for i, pj in enumerate(pivc):
        wv[pj] = -Mx[i, j]
    print('   weight vector:', {vars_used[a]: str(wv[a]) for a in range(nv) if wv[a] != 0})
print('done %.1fs' % (time.time() - t0))
