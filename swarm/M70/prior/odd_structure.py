"""M70 prior-art check, test (c): the structure of M40's linearised odd matrix M = [C | c_P | c_u] (28 x 32, stage 9).

With (h, g, s) SYMBOLIC (M40's engine with params hh, gg, ss; base point 0), mod p:
  1. the (stage, level) block pattern of C and which entries are constants, polynomials in (h, g, s) only, or depend on
     the even kernel coordinates (the jet);
  2. a pivot search like CORE10's for the even sector: fraction-free Gaussian elimination of C using only pivots that
     are a constant times a monomial in (h, g, s) (single-term polynomials in the parameters, no jet coordinate);
     every pivot used is logged. If 26 such pivots exist, det C_I is a monomial in (h, g, s) (for the pivot rows and
     columns I), the four leftover C columns must vanish identically on the two leftover rows (rank C = 26 as a
     polynomial identity mod p), and the 2 x 2 Schur complement S = N [c_P | c_u] is a polynomial matrix in the jet
     (up to the monomial factors), printed with its size.
usage: odd_structure.py p
"""
import sys, os, time, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
sys.path.insert(0, ROOT)
from m40_engine import Model
import m40_red

p = int(sys.argv[1]) if len(sys.argv) > 1 else 65521
t0 = time.time()
M = Model(p, 9, verbose=False)
B = M.build(0, 0, 0, params={'hh': (1, 0, 0), 'gg': (0, 1, 0), 'ss': (0, 0, 1)}, verbose=False)
names = B['names']
ctx = B['ctx']
par_idx = [names.index(n) for n in ('hh', 'gg', 'ss')]
jet_idx = [i for i in range(len(names)) if i not in par_idx]
cols = M.onames_all
ncol = len(cols)
rows = B['odd']
print('p = %d; %d odd rows, %d odd columns (%s ... %s); build %.1fs' % (p, len(rows), ncol, cols[0], cols[-1], time.time() - t0), flush=True)


def lev(c):
    return 2 if c in ('Pp', 'q11') else int(c[1:].split('_')[0])


def kind(f):
    if f.is_zero():
        return '.'
    degs = f.degrees()
    if any(degs[i] for i in jet_idx):
        return 'J'          # depends on the jet
    if f.is_constant():
        return 'c'
    return 'm' if len(f) == 1 else 'p'      # monomial / polynomial in (h, g, s) only


ZERO = ctx.from_dict({})
mat = [[d.get(c, ZERO) for c in cols] for (st, mon, d) in rows]
stages = [st for (st, mon, d) in rows]
print('\n1. pattern (rows: stage; columns grouped by level). c const, m monomial in (h,g,s), p polynomial in (h,g,s), J jet-dependent')
levs = sorted(set(lev(c) for c in cols))
hdr = ' '.join('L%d:%s' % (L, ''.join(c.split('_')[-1][-1] for c in cols if lev(c) == L)) for L in levs)
for i, r in enumerate(mat):
    s = ''
    for L in levs:
        s += ' ' + ''.join(kind(r[j]) for j, c in enumerate(cols) if lev(c) == L)
    print('row %2d stage %d:%s' % (i, stages[i], s))
cnt = {}
for r in mat:
    for f in r:
        k = kind(f); cnt[k] = cnt.get(k, 0) + 1
print('entry kinds:', cnt)
print('columns by level:', {L: [c for c in cols if lev(c) == L] for L in levs})

# 2. pivot search with monomial pivots on C (columns other than Pp, q11)
Ccols = [j for j, c in enumerate(cols) if c not in ('Pp', 'q11')]
A = [list(r) for r in mat]
used_r, used_c, pivots = set(), set(), []
t1 = time.time()
while True:
    best = None
    for i in range(len(A)):
        if i in used_r:
            continue
        for j in Ccols:
            if j in used_c:
                continue
            f = A[i][j]
            if f.is_zero() or len(f) != 1:
                continue
            if any(f.degrees()[k] for k in jet_idx):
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
        A[k] = [piv * A[k][t] - a * A[i][t] for t in range(ncol)]
    # strip common monomial content of rows would be cosmetic; keep fraction-free
print('\n2. monomial pivots found: %d (%.1fs)' % (len(pivots), time.time() - t1))
for pv in pivots:
    print('   row %2d (stage %d), column %-6s pivot %s' % pv)
left_r = [i for i in range(len(A)) if i not in used_r]
left_c = [j for j in Ccols if j not in used_c]
print('rows left:', left_r, ' C columns left:', [cols[j] for j in left_c])
for i in left_r:
    print('  row %d: C entries left: %s; c_P terms %d, c_u terms %d' % (
        i, [len(A[i][j]) for j in left_c], len(A[i][cols.index('Pp')]), len(A[i][cols.index('q11')])))
res = dict(p=p, pivots=pivots, left_rows=left_r, left_cols=[cols[j] for j in left_c])
if len(pivots) == 26 and all(A[i][j].is_zero() for i in left_r for j in left_c):
    iP, iu = cols.index('Pp'), cols.index('q11')
    S = [[A[i][iP], A[i][iu]] for i in left_r]
    print('\nrank C = 26 identically (mod p, symbolic jet and (h,g,s)); S (fraction-free Schur complement):')
    for a in range(2):
        for b in range(2):
            f = S[a][b]
            print('  S[%d][%d]: %d terms, total degree %d, degrees %s' % (a, b, len(f), f.total_degree(),
                  dict((names[k], f.degrees()[k]) for k in range(len(names)) if f.degrees()[k])))
    res['S_terms'] = [[len(S[a][b]) for b in range(2)] for a in range(2)]
    # on the invariant locus: compose with the even substitution of M40's reduce_even (constant pivots only)
    t2 = time.time()
    Rd = m40_red.reduce_even(B, verbose=True)
    Sr = [[m40_red.compose(S[a][b], Rd['esub']) for b in range(2)] for a in range(2)]
    print('after the even substitution (%.1fs): essential even unknowns %s' % (time.time() - t2, Rd['ev']))
    for a in range(2):
        for b in range(2):
            f = Sr[a][b]
            print('  S[%d][%d]: %d terms, total degree %d, degrees %s' % (a, b, len(f), f.total_degree(),
                  dict((names[k], f.degrees()[k]) for k in range(len(names)) if f.degrees()[k])))
    res['Sr_terms'] = [[len(Sr[a][b]) for b in range(2)] for a in range(2)]
    res['ev'] = Rd['ev']; res['free'] = Rd['free']
    res['inv_terms'] = [len(f) for f in Rd['inv']]
    print('reduced even system: %d equations, terms %s, degrees %s' % (len(Rd['inv']), [len(f) for f in Rd['inv']], [f.total_degree() for f in Rd['inv']]))
print(json.dumps(res))
print('total %.1fs' % (time.time() - t0))
