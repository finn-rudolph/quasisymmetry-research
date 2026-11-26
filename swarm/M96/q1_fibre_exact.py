"""M96 q1: exact structure of M40's odd matrix M (28 x 32) in its top levels, on M56's Q-model (h, g, s and all 33
even kernel coordinates symbolic, coefficients in Q).

(T1) the level-8 odd columns o8_*: rows where they are non-zero; the block on those rows (entries, rank at a point).
(T3) for every even coordinate e of levels 7, 8: the rows and columns of dM/de, its degree in the level-7/8
     coordinates, and the sum of its rows 9:311 and 9:131.
(F)  the fibre directions: the Jacobian of the even conditions of stages 8, 9 with respect to the 13 even coordinates
     of levels 7, 8 (stage-8 rows: level 7 only, constants; stage-9 rows: level 8 constants, level 7 jet-dependent);
     for a kernel vector d (computed at random rational points), D_d M = sum_e d_e dM/de: its rows, and rows 311 + 131.
usage (repository root): swarm/sw run M96 swarm/M96/q1_fibre_exact.py
Last updated 2026-11-26 08:59 by M96 (Claude Fable 5.2)
"""
import pickle, random, sys, time
from fractions import Fraction

t0 = time.time()
Q = pickle.load(open('swarm/M56/runs/qmodel.pkl', 'rb'))
names, onames = Q['names'], Q['onames']
ix = {n: i for i, n in enumerate(names)}
odd_labels = Q['odd_labels']
inv_labels = Q['inv_labels']
lev = lambda n: int(n[1])
top = [n for n in names if n[0] == 'e' and lev(n) >= 7]


def lab(l):
    return '%d:%s' % (l[0], ''.join(str(t) for t in l[1]))


def pder(f, n):
    """d f / d names[n]; f: dict exps -> Fraction"""
    out = {}
    for e, c in f.items():
        if e[n]:
            e2 = list(e); k = e2[n]; e2[n] -= 1
            out[tuple(e2)] = out.get(tuple(e2), 0) + c * k
    return {e: c for e, c in out.items() if c}


def padd(f, g, cg=1):
    out = dict(f)
    for e, c in g.items():
        out[e] = out.get(e, 0) + cg * c
    return {e: c for e, c in out.items() if c}


def pev(f, pt):
    tot = Fraction(0)
    for e, c in f.items():
        t = c
        for i, k in enumerate(e):
            if k:
                t *= pt[i] ** k
        tot += t
    return tot


def pstr(f):
    if not f:
        return '0'
    out = []
    for e, c in sorted(f.items()):
        mon = '*'.join('%s%s' % (names[i], '' if k == 1 else '^%d' % k) for i, k in enumerate(e) if k)
        out.append('%s%s' % (c, '*' + mon if mon else ''))
    return ' + '.join(out)


M = {}
for (st, mon, col), f in Q['odd'].items():
    M[(odd_labels.index((st, mon)), onames.index(col))] = f
nr, nc = len(odd_labels), len(onames)
print('odd matrix %d x %d, %d non-zero entries, %d terms' % (nr, nc, len(M), sum(len(f) for f in M.values())))

# ---------------------------------------------------------------- (T1)
print('\n(T1) level-8 odd columns')
o8 = [j for j, n in enumerate(onames) if n.startswith('o8_')]
rows8 = sorted({i for (i, j) in M if j in o8})
print('   rows with a non-zero entry in a column o8_*: %s' % [lab(odd_labels[i]) for i in rows8])
for i in rows8:
    print('   row %s: %s' % (lab(odd_labels[i]), '; '.join('%s: %s' % (onames[j], pstr(M.get((i, j), {}))) for j in o8)))

# ---------------------------------------------------------------- (T3)
print('\n(T3) dM/de for the even coordinates e of levels 7, 8')
i311 = odd_labels.index((9, (3, 1, 1)))
i131 = odd_labels.index((9, (1, 3, 1)))
zfree9 = {odd_labels.index((9, m)) for m in ((5, 0, 0), (3, 2, 0), (1, 4, 0))}
D = {}
for n in top:
    Dn = {}
    for (i, j), f in M.items():
        d = pder(f, ix[n])
        if d:
            Dn[(i, j)] = d
    D[n] = Dn
    rows = sorted({i for (i, j) in Dn})
    cols = sorted({j for (i, j) in Dn})
    deg_top = max([sum(e[ix[m]] for m in top) for d in Dn.values() for e in d] + [0])
    jetdep = sorted({names[k] for d in Dn.values() for e in d for k, x in enumerate(e) if x and names[k][0] == 'e'})
    s_ok = all(not padd(Dn.get((i311, j), {}), Dn.get((i131, j), {})) for j in range(nc))
    other = [lab(odd_labels[i]) for i in rows if i not in zfree9 and i not in (i311, i131)]
    print('   %s: rows %s; columns %s; degree in levels 7, 8 after d/de: %d; jet coordinates in it: %s; '
          'rows other than 9:500, 9:320, 9:140, 9:311, 9:131: %s; rows 311 + 131 sum to zero: %s'
          % (n, [lab(odd_labels[i]) for i in rows], [onames[j] for j in cols], deg_top, jetdep, other or 'none',
             s_ok if (any(i in (i311, i131) for i in rows)) else 'n/a (both zero)'))

# ---------------------------------------------------------------- (F) fibre directions at random rational points
print('\n(F) fibre directions (kernel of the even Jacobian of stages 8, 9 in the levels 7, 8) and D_d M')
E = {}
for (st, mon), f in Q['inv'].items() if isinstance(Q['inv'], dict) else []:
    E[(st, mon)] = f
rows_e = [l for l in inv_labels if l[0] >= 8]
J = {}
for l in rows_e:
    for n in top:
        d = pder(E[l], ix[n])
        if d:
            J[(l, n)] = d
print('   even rows of stages 8, 9: %d; columns: %d' % (len(rows_e), len(top)))
st8dep = sorted({n for (l, n) in J if l[0] == 8})
print('   stage-8 even rows depend on: %s' % st8dep)
const = all(all(all(names[k][0] != 'e' for k, x in enumerate(e) if x) for e in d) for (l, n), d in J.items()
            if l[0] == 8 or lev(n) == 8)
print('   Jacobian entries (stage 8, any) and (stage 9, level 8) are free of jet coordinates: %s' % const)


def rref(A):
    A = [list(r) for r in A]
    piv = []
    r = 0
    for c in range(len(A[0])):
        k = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if k is None:
            continue
        A[r], A[k] = A[k], A[r]
        iv = 1 / A[r][c]
        A[r] = [x * iv for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0:
                fac = A[i][c]
                A[i] = [x - fac * y for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
    return A[:r], piv


rnd = random.Random(3)
allok = True
for trial in range(3):
    pt = [Fraction(rnd.randint(-9, 9), rnd.randint(1, 5)) for _ in names]
    for k in ('ph', 'pg', 'ps'):
        while pt[ix[k]] == 0:
            pt[ix[k]] = Fraction(rnd.randint(1, 9), rnd.randint(1, 5))
    Jm = [[pev(J.get((l, n), {}), pt) for n in top] for l in rows_e]
    Rr, piv = rref(Jm)
    free = [c for c in range(len(top)) if c not in piv]
    kern = []
    for f in free:
        v = [Fraction(0)] * len(top)
        v[f] = Fraction(1)
        for i, c in enumerate(piv):
            v[c] = -Rr[i][f]
        kern.append(v)
    print('   point %d: rank of the even Jacobian in levels 7, 8: %d; kernel dimension %d (free columns %s)'
          % (trial, len(piv), len(kern), [top[f] for f in free]))
    for v in kern:
        has7 = any(v[k] != 0 for k, n in enumerate(top) if lev(n) == 7)
        DM = {}
        for k, n in enumerate(top):
            if v[k] == 0:
                continue
            for key, d in D[n].items():
                DM[key] = DM.get(key, 0) + v[k] * pev(d, pt)
        DM = {k: x for k, x in DM.items() if x != 0}
        rows = sorted({i for (i, j) in DM})
        cols = sorted({j for (i, j) in DM})
        other = [lab(odd_labels[i]) for i in rows if i not in zfree9 and i not in (i311, i131)]
        ssum = all(DM.get((i311, j), 0) + DM.get((i131, j), 0) == 0 for j in range(nc))
        ok = not other and ssum
        allok &= ok
        print('      direction with level-7 part: %s; D_d M: rows %s, columns %s; other rows: %s; '
              'rows 311 + 131 sum to zero: %s' % (has7, [lab(odd_labels[i]) for i in rows], [onames[j] for j in cols],
                                                   other or 'none', ssum))
        if has7:
            l7 = [(n, v[k]) for k, n in enumerate(top) if lev(n) == 7]
            h_, s_ = pt[ix['ph']], pt[ix['ps']]
            print('      its level-7 part (h = %s, s = %s, (2h+s)/s = %s): %s'
                  % (h_, s_, (2 * h_ + s_) / s_, ', '.join('%s: %s' % (n, x) for n, x in l7)))
print('\n(F) at the three random rational points: every fibre direction d has D_d M on rows 500, 320, 140, 311, 131 '
      'only, with rows 311 + 131 = 0: %s' % allok)
print('done (%.1fs)' % (time.time() - t0))
sys.exit(0 if allok else 3)
