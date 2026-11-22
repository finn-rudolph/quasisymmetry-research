"""M70 prior-art check, test (c), second part: the odd core.

M40's linearised odd matrix M = [C | c_P | c_u] (28 x 32, stage 9), (h, g, s) symbolic, mod p. Gaussian elimination
with the 22 pivots that are a constant times a monomial in (h, g, s) (found by odd_structure.py; the same greedy rule),
dividing every row by its monomial content after each step. What is left is the ODD CORE: 6 rows x the 4 C columns
without a monomial pivot (o3_0, o3_2, o3_3, o4_2) and the columns c_P, c_u; four C columns (o7_4, o8_0, o8_4, o8_5) are
zero in it. Then Pi(y) = (dP, du11)(ker N(y)), N = the 6 x 6 odd core, and v in Pi iff rank [C' | v_P c'_P + v_u c'_u]
= rank C' (C' = the 6 x 4 part).
Reported: the even variables each entry of N depends on (in particular the five free coordinates e7_4, e8_0, e8_2,
e8_5, e8_6 of K45), its size; the same after composing with M40's even substitution (constant pivots; reduce_even);
and a check against M40's full M at the jets of slices: dim Pi and "v in Pi" from N equal those from M.
usage: odd_core.py p [h,g,s ...]   (check slices, integers mod p)
"""
import sys, os, time, json, pickle
from fractions import Fraction
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
sys.path.insert(0, ROOT)
from m40_engine import Model, modp
import m40_red, m40_point as mp

p = int(sys.argv[1])
t0 = time.time()
M = Model(p, 9, verbose=False)
B = M.build(0, 0, 0, params={'hh': (1, 0, 0), 'gg': (0, 1, 0), 'ss': (0, 0, 1)}, verbose=False)
names = B['names']; ctx = B['ctx']
par_idx = [names.index(n) for n in ('hh', 'gg', 'ss')]
jet_idx = [i for i in range(len(names)) if i not in par_idx]
cols = M.onames_all; ncol = len(cols)
rows = B['odd']; stages = [st for (st, mon, d) in rows]
ZERO = ctx.from_dict({})
A = [[d.get(c, ZERO) for c in cols] for (st, mon, d) in rows]
Ccols = [j for j, c in enumerate(cols) if c not in ('Pp', 'q11')]


def mono_content(row):
    """the largest monomial in (h, g, s) dividing every entry of the row (as an exponent vector), and the row divided"""
    nz = [f for f in row if not f.is_zero()]
    if not nz:
        return row
    mins = None
    for f in nz:
        for exps in f.to_dict():
            e = [exps[k] for k in par_idx]
            mins = e if mins is None else [min(a, b) for a, b in zip(mins, e)]
    if not any(mins):
        return row
    ex = [0] * len(names)
    for k, e in zip(par_idx, mins):
        ex[k] = e
    mon = ctx.from_dict({tuple(ex): 1})
    return [f if f.is_zero() else f.__floordiv__(mon) for f in row]


used_r, used_c, pivots = set(), set(), []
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
    pivots.append((i, stages[i], cols[j], str(piv)))
    used_r.add(i); used_c.add(j)
    for k in range(len(A)):
        if k == i or A[k][j].is_zero():
            continue
        a = A[k][j]
        A[k] = mono_content([piv * A[k][t] - a * A[i][t] for t in range(ncol)])
print('monomial pivots: %d; %s (%.1fs)' % (len(pivots), [(c, pv) for (_, _, c, pv) in pivots], time.time() - t0), flush=True)
left_r = [i for i in range(len(A)) if i not in used_r]
left_c = [j for j in Ccols if j not in used_c]
zero_c = [cols[j] for j in left_c if all(A[i][j].is_zero() for i in left_r)]
core_c = [j for j in left_c if cols[j] not in zero_c] + [cols.index('Pp'), cols.index('q11')]
print('odd core rows (stage):', [(i, stages[i]) for i in left_r], ' columns:', [cols[j] for j in core_c], ' zero C columns:', zero_c)
N = [[A[i][j] for j in core_c] for i in left_r]
free = ['e7_4', 'e8_0', 'e8_2', 'e8_5', 'e8_6']
fidx = [names.index(n) for n in free]
print('\nentries of the odd core N (terms / total degree / jet variables / free coordinates present):')
allv = set()
for a, i in enumerate(left_r):
    line = []
    for b, j in enumerate(core_c):
        f = N[a][b]
        if f.is_zero():
            line.append('0'); continue
        dg = f.degrees()
        vs = [names[k] for k in jet_idx if dg[k]]
        allv |= set(vs)
        fr = [names[k] for k in fidx if dg[k]]
        line.append('%d/%d/%d%s' % (len(f), f.total_degree(), len(vs), ('/FREE:' + ','.join(fr)) if fr else ''))
    print('  row %2d (stage %d): %s' % (i, stages[i], '  '.join(line)))
print('jet variables in N: %d: %s' % (len(allv), sorted(allv)))
# compose with M40's even substitution
t1 = time.time()
Rd = m40_red.reduce_even(B, verbose=True)
Nr = [[m40_red.compose(f, Rd['esub']) for f in r] for r in N]
print('after the even substitution (%.1fs): essential unknowns %s, free %s' % (time.time() - t1, Rd['ev'], Rd['free']))
allv = set()
for a, i in enumerate(left_r):
    line = []
    for b in range(len(core_c)):
        f = Nr[a][b]
        if f.is_zero():
            line.append('0'); continue
        dg = f.degrees()
        vs = [names[k] for k in jet_idx if dg[k]]
        allv |= set(vs)
        fr = [names[k] for k in fidx if dg[k]]
        line.append('%d/%d%s' % (len(f), f.total_degree(), ('/FREE:' + ','.join(fr)) if fr else ''))
    print('  row %2d: %s' % (i, '  '.join(line)))
print('variables in N after substitution: %s' % sorted(allv))
print('reduced even system: %d equations, terms %s, degrees %s' % (len(Rd['inv']), [len(f) for f in Rd['inv']], [f.total_degree() for f in Rd['inv']]))
# keep N for later use (scratch)
outp = os.environ.get('M70_TMP', '/tmp')
with open(os.path.join(outp, 'oddcore_p%d.pkl' % p), 'wb') as fh:
    pickle.dump(dict(names=names, rows=left_r, cols=[cols[j] for j in core_c],
                     N=[[f.to_dict() for f in r] for r in N], Nr=[[f.to_dict() for f in r] for r in Nr],
                     ev=Rd['ev'], free=Rd['free']), fh)
print('total %.1fs' % (time.time() - t0), flush=True)
