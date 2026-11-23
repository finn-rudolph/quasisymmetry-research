# M79 copy of swarm/M70/oddcore_q.py: only change, the summary json goes to $M70_TMP/oddcore_q.json (never into M70's directory)
"""M70 item 1 (a): the odd core over Q, (h, g, s) symbolic, on M56's Q-model of M40's engine (qmodel.py).

The linearised odd matrix M = [C | c_P | c_u] (28 x 32) has polynomial entries in the 33 even kernel coordinates and
(ph, pg, ps) = (h, g, s). Each row is scaled to integer coefficients (the Q-model's denominators are products of 2, 3,
5). Forward elimination over Z[even coordinates, h, g, s] (fmpz_mpoly), fraction free:
    row_k <- piv * row_k - a * row_i,   then row_k divided by its integer content and by its monomial content in (h, g, s),
with pivots chosen greedily (as in the prior check, prior/odd_core.py) among the C entries that are an integer times a
monomial in (h, g, s): score = (terms of the row, degree of the pivot). Every pivot and every removed monomial content
is logged: the elimination is invertible exactly where they do not vanish (they are monomials, so off h g s = 0; the
log says which of h, g, s occur). At the end the 6 rows that carry no pivot form, on the C columns without a pivot, the
6 x 8 block whose zero columns are listed, and the odd core N = (these rows) x (C columns that are not zero, Pp, q11).
Outputs: $M70_TMP/oddcore_q.pkl (N, pivot rows, log; exact integers), runs/oddcore_q.json (summary), stdout log.
usage: oddcore_q.py      (comparison with the mod-p elimination: oddcore_check.py)
"""
import sys, os, time, pickle, json
from fractions import Fraction
from math import lcm, gcd
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, ROOT)
from flint import fmpz_mpoly_ctx, Ordering, fmpz

TMP = os.environ.get('M70_TMP', '/tmp')
HERE = os.path.dirname(os.path.abspath(__file__))


def load_qmodel():
    return pickle.load(open(os.path.join(TMP, 'qmodel.pkl'), 'rb'))


def int_rows(Q, ctx):
    """the odd matrix as integer polynomial rows (each row times the lcm of its denominators); also row scale factors"""
    names = Q['names']; cols = Q['onames']
    rows, scales = [], []
    for (st, mon) in Q['odd_labels']:
        ents = [Q['odd'].get((st, mon, c), {}) for c in cols]
        L = 1
        for e in ents:
            for c in e.values():
                L = lcm(L, c.denominator)
        row = []
        for e in ents:
            d = {m: int(c * L) for m, c in e.items()}
            row.append(ctx.from_dict(d) if d else ctx.from_dict({}))
        rows.append(row); scales.append(L)
    return rows, scales


def row_content(row, par_idx, ctx):
    """(integer content, monomial content exponents in the parameters) of a row; and the row divided by both"""
    nz = [f for f in row if not f.is_zero()]
    if not nz:
        return 1, None, row
    g = 0
    for f in nz:
        g = gcd(g, int(f.content()))
        if g == 1:
            break
    mins = None
    for f in nz:
        for exps in f.monoms():
            e = [int(exps[k]) for k in par_idx]
            mins = e if mins is None else [min(a, b) for a, b in zip(mins, e)]
            if not any(mins):
                break
        if not any(mins):
            break
    nv = len(ctx.names())
    ex = [0] * nv
    for k, e in zip(par_idx, mins):
        ex[k] = e
    div = ctx.from_dict({tuple(ex): g})
    if g == 1 and not any(mins):
        return 1, None, row
    out = []
    for f in row:
        if f.is_zero():
            out.append(f)
        else:
            q, r = divmod(f, div)
            assert r.is_zero()
            out.append(q)
    return g, mins, out


def eliminate(rows, cols, names, ctx, verbose=True):
    par_idx = [names.index(n) for n in ('ph', 'pg', 'ps')]
    jet_idx = [i for i in range(len(names)) if i not in par_idx]
    Ccols = [j for j, c in enumerate(cols) if c not in ('Pp', 'q11')]
    A = [list(r) for r in rows]
    used_r, used_c, log = [], set(), []
    t0 = time.time()
    while True:
        best = None
        for i in range(len(A)):
            if i in used_r:
                continue
            for j in Ccols:
                if j in used_c:
                    continue
                f = A[i][j]
                if f.is_zero() or len(f) != 1 or any(f.degrees()[k] for k in jet_idx):
                    continue
                score = (sum(len(x) for x in A[i]), sum(f.degrees()))
                if best is None or score < best[0]:
                    best = (score, i, j)
        if best is None:
            break
        _, i, j = best
        piv = A[i][j]
        used_r.append(i); used_c.add(j)
        contents = []
        for k in range(len(A)):
            if k in used_r or A[k][j].is_zero():
                continue
            a = A[k][j]
            new = [piv * A[k][t] - a * A[i][t] for t in range(len(cols))]
            g, mins, new = row_content(new, par_idx, ctx)
            if g != 1 or mins:
                contents.append((k, int(g), mins))
            A[k] = new
        pexp = [int(piv.degrees()[k]) for k in par_idx]
        log.append(dict(row=i, col=cols[j], pivot_coeff=int(piv.coeffs()[0]), pivot_exp_hgs=pexp,
                        contents=[(k, g, m) for (k, g, m) in contents]))
        if verbose:
            mx = max(sum(len(x) for x in A[k]) for k in range(len(A)) if k not in used_r) if len(used_r) < len(A) else 0
            print('  pivot %2d: row %2d col %-5s %s * h^%d g^%d s^%d; monomial contents removed (h,g,s exps): %s; '
                  'largest remaining row %d terms (%.0fs)' % (len(log), i, cols[j], piv.coeffs()[0], *pexp,
                  sorted(set(tuple(m) for (_, _, m) in contents if m)), mx, time.time() - t0), flush=True)
    return A, used_r, used_c, log


if __name__ == '__main__':
    t0 = time.time()
    Q = load_qmodel()
    names = Q['names']; cols = Q['onames']
    ctx = fmpz_mpoly_ctx.get(tuple(names), Ordering.degrevlex)
    rows, scales = int_rows(Q, ctx)
    stages = [st for (st, mon) in Q['odd_labels']]
    print('odd matrix: %d rows x %d columns, %d terms; row scales (lcm of denominators) %s' % (
        len(rows), len(cols), sum(len(f) for r in rows for f in r), sorted(set(scales))), flush=True)
    A, used_r, used_c, log = eliminate(rows, cols, names, ctx)
    left = [i for i in range(len(A)) if i not in used_r]
    Ccols = [j for j, c in enumerate(cols) if c not in ('Pp', 'q11')]
    left_c = [j for j in Ccols if j not in used_c]
    zero_c = [cols[j] for j in left_c if all(A[i][j].is_zero() for i in left)]
    core_c = [j for j in left_c if cols[j] not in zero_c] + [cols.index('Pp'), cols.index('q11')]
    print('pivots: %d; rows without pivot (stage): %s; C columns without pivot: %s; of these identically zero on those rows: %s'
          % (len(log), [(i, stages[i]) for i in left], [cols[j] for j in left_c], zero_c), flush=True)
    N = [[A[i][j] for j in core_c] for i in left]
    par_idx = [names.index(n) for n in ('ph', 'pg', 'ps')]
    free = ['e7_4', 'e8_0', 'e8_2', 'e8_5', 'e8_6']
    print('odd core N: rows %s, columns %s' % (left, [cols[j] for j in core_c]))
    summ = []
    for a, i in enumerate(left):
        line = []
        for b, j in enumerate(core_c):
            f = N[a][b]
            if f.is_zero():
                line.append('0'); continue
            dg = f.degrees()
            vs = [names[k] for k in range(len(names)) if dg[k] and k not in par_idx]
            hb = max(abs(int(c)).bit_length() for c in f.coeffs())
            line.append('%d/%d/%d/%db' % (len(f), f.total_degree(), len(vs), hb))
        print('  row %2d (stage %d): %s' % (i, stages[i], '  '.join(line)), flush=True)
        summ.append(line)
    allv = sorted(set(names[k] for r in N for f in r if not f.is_zero() for k, d in enumerate(f.degrees()) if d and k not in par_idx))
    print('jet variables in N:', allv)
    print('free coordinates (K45) in N before any even substitution:', sorted(set(allv) & set(free)))
    pickle.dump(dict(names=names, cols=cols, left=left, core_cols=[cols[j] for j in core_c], zero_cols=zero_c,
                     N=[[f.to_dict() for f in r] for r in N], log=log, used_r=used_r, scales=scales),
                open(os.path.join(TMP, 'oddcore_q.pkl'), 'wb'))
    summary = dict(pivots=[(e['row'], stages[e['row']], e['col'], e['pivot_coeff'], e['pivot_exp_hgs']) for e in log],
                   monomial_contents=sorted(set(tuple(m) for e in log for (_, _, m) in e['contents'] if m)),
                   core_rows=[(i, stages[i]) for i in left], core_cols=[cols[j] for j in core_c], zero_cols=zero_c,
                   N_sizes=summ, N_jet_variables=allv, seconds=round(time.time() - t0, 1))
    json.dump(summary, open(os.path.join(TMP, 'oddcore_q.json'), 'w'), indent=1)
    print('total %.1fs' % (time.time() - t0), flush=True)
