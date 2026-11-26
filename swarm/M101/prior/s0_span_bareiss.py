"""M101 prior-art check, test 5b (exact over Z[jet, h, g], M56's Q-model, python-flint fmpz_mpoly, Bareiss
elimination): at s = 0, rank of the odd columns of levels 6-8 (all 28 rows of M40's odd system) against the same
matrix with a target column appended, for the targets e_311, e_131, e_302 - 3 e_122, e_311 - e_131. Equal ranks over
the fraction field Q(jet, h, g) mean: the target lies in the span of these columns identically in the jet (off the
locus where the generic rank drops), so every kappa with kappa^T C = 0 has kappa.target = 0 there. As a control, the
same at s = 1 (a non-zero value; the span facts should fail for e_311, e_302 - 3 e_122).
The last pivot of a Bareiss elimination is a maximal minor; four pivot orders give four minors, printed factored
with their gcd: the statement holds at every jet where one of them is non-zero (the guards).
usage (repository root): swarm/sw run M101 swarm/M101/prior/s0_span_bareiss.py
Exit 0 iff at s = 0 all four targets are in the span and at s = 1 e_311 and e_302 - 3 e_122 are not.
Last updated 2026-11-26 13:36 by the prior-art checker of M101 (Claude Opus 5.5)
"""
import pickle, sys, time, hashlib
from fractions import Fraction
from math import lcm
import flint

t0 = time.time()
raw = open('swarm/M56/runs/qmodel.pkl', 'rb').read()
print('Q-model swarm/M56/runs/qmodel.pkl sha256 %s' % hashlib.sha256(raw).hexdigest()[:16], flush=True)
Q = pickle.loads(raw)
names, onames, odd_labels = Q['names'], Q['onames'], Q['odd_labels']
ix = {n: i for i, n in enumerate(names)}
row = {l: i for i, l in enumerate(odd_labels)}
n = len(odd_labels)
cols = [c for c in onames if c[0] == 'o' and int(c[1]) >= 6]
keep = [i for i, nm in enumerate(names) if nm != 'ps']
ctx = flint.fmpz_mpoly_ctx.get(tuple(names[i] for i in keep), 'degrevlex')
r9 = lambda lab: row[(9, tuple(int(c) for c in lab))]  # noqa: E731


def column_polys(sval):
    """dict (row, col) -> fmpz_mpoly after s := sval, each column scaled to integer coefficients"""
    raw_cols = {}
    for (st, mon, col), f in Q['odd'].items():
        if col not in cols:
            continue
        terms = {}
        for e, c in f.items():
            k = e[ix['ps']]
            if sval == 0 and k:
                continue
            cc = Fraction(c) * Fraction(sval) ** k if k else Fraction(c)
            ee = tuple(e[i] for i in keep)
            terms[ee] = terms.get(ee, Fraction(0)) + cc
        terms = {ee: c for ee, c in terms.items() if c}
        if terms:
            raw_cols[(row[(st, mon)], cols.index(col))] = terms
    out = {}
    for j in range(len(cols)):
        ent = {key: t for key, t in raw_cols.items() if key[1] == j}
        den = 1
        for t in ent.values():
            for c in t.values():
                den = lcm(den, c.denominator)
        for key, t in ent.items():
            out[key] = ctx.from_dict({ee: int(c * den) for ee, c in t.items()})
    return out


def bareiss_rank(mat, colrev=False, rowrev=False):
    """rank of a list-of-rows matrix of fmpz_mpoly over the fraction field; fraction-free; returns (rank, last pivot)"""
    A = [list(r) for r in mat]
    m, k = len(A), len(A[0])
    zero = ctx.from_dict({})
    prev = ctx.from_dict({tuple(0 for _ in keep): 1})
    rk, last = 0, prev
    rows_left = list(range(m))
    for c in (range(k - 1, -1, -1) if colrev else range(k)):
        cand = [(A[r][c].total_degree() if hasattr(A[r][c], 'total_degree') else 0, len(A[r][c]), r)
                for r in rows_left if A[r][c] != zero]
        if not cand:
            continue
        _, _, pr = min(cand, key=lambda x: (x[0], x[1], -x[2] if rowrev else x[2]))
        rows_left.remove(pr)
        piv = A[pr][c]
        for r in rows_left:
            if A[r][c] == zero:
                newrow = []
                for cc in range(k):
                    x = A[r][cc] * piv
                    newrow.append(x / prev if prev != 1 else x)
                A[r] = newrow
                continue
            f = A[r][c]
            newrow = []
            for cc in range(k):
                x = A[r][cc] * piv - A[pr][cc] * f
                newrow.append(x / prev if prev != 1 else x)
            A[r] = newrow
        prev, last = piv, piv
        rk += 1
    return rk, last


targets = {'e311': {r9('311'): 1}, 'e131': {r9('131'): 1}, 'e311-e131': {r9('311'): 1, r9('131'): -1},
           'e302-3e122': {r9('302'): 1, r9('122'): -3}}
res = {}
for sval in (0, 1):
    P = column_polys(sval)
    zero = ctx.from_dict({})
    base = [[P.get((i, j), zero) for j in range(len(cols))] for i in range(n)]
    used = [i for i in range(n) if any(x != zero for x in base[i])] + [r9(l) for l in ('311', '131', '302', '122')]
    used = sorted(set(used))
    base = [base[i] for i in used]
    vars_used = sorted({names[keep[v]] for i in range(len(base)) for x in base[i] if x != zero
                        for e in x.to_dict() for v, d in enumerate(e) if d})
    r0, piv0 = bareiss_rank(base)
    print('s = %d: columns of levels 6-8 on %d rows, variables %s; rank %d (%.1fs)'
          % (sval, len(used), vars_used, r0, time.time() - t0), flush=True)
    for name, tv in targets.items():
        aug = [base[a] + [ctx.from_dict({tuple(0 for _ in keep): tv[i]}) if i in tv else zero]
               for a, i in enumerate(used)]
        r1, _ = bareiss_rank(aug)
        res[(sval, name)] = (r1 == r0)
        print('   target %-11s: rank with target %d -> in the span over Q(jet, h, g): %s (%.1fs)'
              % (name, r1, r1 == r0, time.time() - t0), flush=True)
    pivs = [piv0]
    for cr, rr in ((True, False), (False, True), (True, True)):
        rb, pv = bareiss_rank(base, colrev=cr, rowrev=rr)
        assert rb == r0
        pivs.append(pv)
    gall = pivs[0]
    for pv in pivs[1:]:
        gall = gall.gcd(pv)
    print('   last Bareiss pivots of the base (maximal minors) for four pivot orders, factored:', flush=True)
    for pv in pivs:
        print('     %s' % (str(pv.factor())[:500],), flush=True)
    print('   gcd of the four: %s' % (str(gall.factor())[:300],), flush=True)
ok = all(res[(0, t)] for t in targets) and not res[(1, 'e311')] and not res[(1, 'e302-3e122')]
print('s = 0: all four targets in the span: %s; s = 1 (control): e_311 and e_302 - 3 e_122 not in the span: %s'
      % (all(res[(0, t)] for t in targets), not res[(1, 'e311')] and not res[(1, 'e302-3e122')]))
print('ALL HOLD' if ok else 'A CHECK FAILS')
print('done (%.1fs)' % (time.time() - t0))
sys.exit(0 if ok else 3)
