"""M70 item 1 (h = 0 chart) and the container's row h0 = 0: the invariant stage-9 system and the odd matrix at h = 0,
(g, s) symbolic, exact over Z on the Q-model (qmodel.py), with the monomial-pivot reductions of evencore_q.py and
oddcore_q.py (pivots: integers times monomials in (g, s); the h-pivots of the generic chart vanish here).
Reports: the even reduction at h = 0 (what is left: equations, unknowns, free coordinates), the odd elimination at
h = 0 (pivots, rows and columns left, zero columns), and saves both to $M70_TMP/h0_chart.pkl.
usage: h0_chart.py
"""
import sys, os, time, pickle
from math import lcm
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M70')); sys.path.insert(0, ROOT)
from flint import fmpz_mpoly_ctx, Ordering
import evencore_q as EC
import oddcore_q as OC

TMP = os.environ.get('M70_TMP', '/tmp')

if __name__ == '__main__':
    t0 = time.time()
    Q = pickle.load(open(os.path.join(TMP, 'qmodel.pkl'), 'rb'))
    names = Q['names']; cols = Q['onames']
    ih = names.index('ph')
    ctx = fmpz_mpoly_ctx.get(tuple(names), Ordering.degrevlex)
    pidx = [names.index(n) for n in ('ph', 'pg', 'ps')]

    def at_h0(d):
        return {m: c for m, c in d.items() if m[ih] == 0}
    polys = []
    for lab in Q['inv_labels']:
        d = at_h0(Q['inv'][lab])
        if not d:
            continue
        L = 1
        for c in d.values():
            L = lcm(L, c.denominator)
        polys.append(ctx.from_dict({m: int(c * L) for m, c in d.items()}))
    print('h = 0: %d non-zero even conditions (%d terms)' % (len(polys), sum(len(f) for f in polys)), flush=True)
    core, elim, log = EC.reduce_monomial(polys, ctx, set(), pidx)
    used = sorted(set(names[i] for f in core for i, d in enumerate(f.degrees()) if d and i not in pidx))
    eliminated = [e[0] for e in elim]
    free = [n for i, n in enumerate(names) if i not in pidx and n not in eliminated and n not in used]
    print('even reduction at h = 0: %d equations in %d unknowns %s; terms %s; jet degrees %s; (g,s)-degrees %s' % (
        len(core), len(used), used, [len(f) for f in core],
        [max(sum(int(m[i]) for i in range(len(names)) if i not in pidx) for m in f.monoms()) for f in core],
        [[int(f.degrees()[k]) for k in pidx[1:]] for f in core]), flush=True)
    print('   pivots %s' % [(e['var'], e['pivot'], e['pivot_exp_hgs'][1:]) for e in log])
    print('   free (in no equation): %s' % free)
    print('   equations free of jets (conditions on (g, s) alone): %d' % sum(1 for f in core if not any(int(f.degrees()[i]) for i in range(len(names)) if i not in pidx)))
    # odd matrix at h = 0
    rows = []
    for (st, mon) in Q['odd_labels']:
        ents = [at_h0(Q['odd'].get((st, mon, c), {})) for c in cols]
        L = 1
        for e in ents:
            for c in e.values():
                L = lcm(L, c.denominator)
        rows.append([ctx.from_dict({m: int(c * L) for m, c in e.items()}) if e else ctx.from_dict({}) for e in ents])
    A, used_r, used_c, olog = OC.eliminate(rows, cols, names, ctx, verbose=False)
    stages = [st for (st, mon) in Q['odd_labels']]
    left = [i for i in range(len(A)) if i not in used_r]
    Ccols = [j for j, c in enumerate(cols) if c not in ('Pp', 'q11')]
    left_c = [j for j in Ccols if j not in used_c]
    zero_c = [cols[j] for j in left_c if all(A[i][j].is_zero() for i in left)]
    zero_r = [i for i in left if all(A[i][j].is_zero() for j in range(len(cols)))]
    print('odd elimination at h = 0: %d monomial pivots %s' % (len(olog), [(e['col'], e['pivot_coeff'], e['pivot_exp_hgs'][1:]) for e in olog]))
    print('   rows left (stage): %s; zero rows: %s' % ([(i, stages[i]) for i in left], zero_r))
    print('   C columns left: %s; identically zero on the rows left: %s' % ([cols[j] for j in left_c], zero_c))
    core_c = [j for j in left_c if cols[j] not in zero_c] + [cols.index('Pp'), cols.index('q11')]
    Nh0 = [[A[i][j] for j in core_c] for i in left if i not in zero_r]
    print('   odd core at h = 0: %d x %d, columns %s; entry terms %s' % (len(Nh0), len(core_c), [cols[j] for j in core_c],
          [[len(f) for f in r] for r in Nh0]), flush=True)
    pickle.dump(dict(names=names, core=[f.to_dict() for f in core], core_vars=used, free=free,
                     elim=[(v, num.to_dict(), cf.to_dict()) for (v, num, cf) in elim], log=log,
                     odd_rows=[i for i in left if i not in zero_r], odd_cols=[cols[j] for j in core_c],
                     N=[[f.to_dict() for f in r] for r in Nh0], olog=olog), open(os.path.join(TMP, 'h0_chart.pkl'), 'wb'))
    print('saved (%.1fs)' % (time.time() - t0))
