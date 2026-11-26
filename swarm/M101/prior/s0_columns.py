"""M101 prior-art check, test 1 (exact over Q, M56's Q-model of M40's engine; all 33 even kernel coordinates and h, g
symbolic, s = 0 substituted): the z-type stage-9 rows of every column of M40's linearised odd system M = [C | c_P | c_u]
at s = 0.

Question (R11 I87, M96 N4): at s = 0 the 960 s of M96's (T2) vanishes. Does Z = span(e_500, e_320, e_140, e_311 - e_131)
leave the column space of C? Printed: for every odd column, its entries on the six z-type rows 311, 131, 302, 122,
113, 104 at s = 0, and whether the column is c * h * (e_311 - e_131) plus z-free rows with c a constant (then Z lies in
col C at s = 0 wherever h != 0, identically in the jet). Also D|_{s=0} = 2h dM/de7_0 on the rows 311, 131.
Also at general s: the same rows of the o7_* columns, to see which column carries e_311 - e_131 at s = 0.
Exit 0 iff the level-7 combination o7_1 + 6 o7_2 - 20 o7_3 + 6 o7_4 is -1920 h (e_311 - e_131) plus z-free rows at s = 0
(on all 28 rows), so that Z lies in col C at s = 0 wherever h != 0.
usage (repository root): swarm/sw run M101 swarm/M101/prior/s0_columns.py
Last updated 2026-11-26 12:58 by the prior-art checker of M101 (Claude Opus 5.5)
"""
import pickle, sys, time, hashlib
import sympy as sp

t0 = time.time()
raw = open('swarm/M56/runs/qmodel.pkl', 'rb').read()
print('Q-model swarm/M56/runs/qmodel.pkl sha256 %s' % hashlib.sha256(raw).hexdigest()[:16])
Q = pickle.loads(raw)
names, onames = Q['names'], Q['onames']
ix = {n: i for i, n in enumerate(names)}
odd_labels = Q['odd_labels']
syms = sp.symbols(names)
h, g, s = syms[ix['ph']], syms[ix['pg']], syms[ix['ps']]
jet = [syms[ix[n]] for n in names if n[0] == 'e']


def to_sp(f):
    tot = sp.Integer(0)
    for e, c in f.items():
        t = sp.Rational(c.numerator, c.denominator)
        for i, k in enumerate(e):
            if k:
                t *= syms[i] ** k
        tot += t
    return tot


row = {l: i for i, l in enumerate(odd_labels)}
zt = ['311', '131', '302', '122', '113', '104']
zrow = {lab: row[(9, tuple(int(c) for c in lab))] for lab in zt}
M = {(i, j): to_sp(f) for (st, mon, col), f in Q['odd'].items() for i, j in [(row[(st, mon)], onames.index(col))]}

found = []
print('\nz-type stage-9 rows of every odd column at s = 0 (columns with no z-type entry at s = 0 omitted):')
for j, cn in enumerate(onames):
    ent = {lab: sp.expand(sp.sympify(M.get((zrow[lab], j), 0)).subs(s, 0)) for lab in zt}
    nz = {lab: x for lab, x in ent.items() if x != 0}
    if not nz:
        continue
    jetfree = all(not (x.free_symbols & set(jet)) for x in nz.values())
    special = (set(nz) == {'311', '131'} and sp.expand(nz['311'] + nz['131']) == 0
               and sp.simplify(nz['311'] / h).is_number)
    if special and cn not in ('Pp', 'q11'):
        found.append((cn, nz['311']))
    short = {lab: (sp.factor(x) if len(str(x)) < 90 else '<%d chars>' % len(str(x))) for lab, x in nz.items()}
    print('  %-5s jet-free: %-5s  %s%s' % (cn, jetfree, short, '   <== c h (e_311 - e_131)' if special else ''))

print('\nthe o7_* columns at general s on the rows 311, 131 (factored):')
for cn in ('o7_0', 'o7_1', 'o7_2', 'o7_3', 'o7_4', 'o7_5'):
    j = onames.index(cn)
    e311 = sp.factor(sp.sympify(M.get((zrow["311"], j), 0)))
    e131 = sp.factor(sp.sympify(M.get((zrow["131"], j), 0)))
    other = [lab for lab in zt[2:] if sp.expand(sp.sympify(M.get((zrow[lab], j), 0))) != 0]
    print('  %s: row 311: %s; row 131: %s; other z-type rows non-zero: %s' % (cn, e311, e131, other))

# D at s = 0: along the free direction of s = 0 (level-7 part 2h e7_0)
j_u, j_P = onames.index('q11'), onames.index('Pp')


def pder_sp(x, v):
    return sp.expand(sp.diff(x, v))


e70 = syms[ix['e7_0']]
dM = {(i, j): pder_sp(x, e70) for (i, j), x in M.items() if x.has(e70)}
dM = {k: x for k, x in dM.items() if x != 0}
rows311 = {onames[j]: sp.factor(2 * h * x.subs(s, 0)) for (i, j), x in dM.items() if i == zrow['311'] and x.subs(s, 0) != 0}
rows131 = {onames[j]: sp.factor(2 * h * x.subs(s, 0)) for (i, j), x in dM.items() if i == zrow['131'] and x.subs(s, 0) != 0}
print('\nD|_{s=0} = 2h dM/de7_0: row 311: %s; row 131: %s' % (rows311, rows131))
print('\nsingle columns of C with z-type part c h (e_311 - e_131) at s = 0: %s' % found)

# A combination of the level-7 columns (read off the jet-free s = 0 entries above): on ALL 28 rows of M, at s = 0,
#   o7_1 + 6 o7_2 - 20 o7_3 + 6 o7_4 = -1920 h (e_311 - e_131) + (entries on the rows 500, 320, 140 only).
comb = {'o7_1': 1, 'o7_2': 6, 'o7_3': -20, 'o7_4': 6}
zf = {row[(9, (5, 0, 0))], row[(9, (3, 2, 0))], row[(9, (1, 4, 0))]}
col = {}
for cn, c in comb.items():
    j = onames.index(cn)
    for (i, jj), x in M.items():
        if jj == j:
            col[i] = col.get(i, 0) + c * x
col0 = {i: sp.expand(sp.sympify(x).subs(s, 0)) for i, x in col.items()}
col0 = {i: x for i, x in col0.items() if x != 0}
lab = lambda i: '%d:%s' % (odd_labels[i][0], ''.join(str(t) for t in odd_labels[i][1]))  # noqa: E731
outside = {lab(i): x for i, x in col0.items() if i not in zf | {zrow['311'], zrow['131']}}
ok_comb = (not outside and sp.expand(col0.get(zrow['311'], 0) + 1920 * h) == 0
           and sp.expand(col0.get(zrow['131'], 0) - 1920 * h) == 0)
print('combination o7_1 + 6 o7_2 - 20 o7_3 + 6 o7_4 at s = 0, on all 28 rows: rows with non-zero entries %s;'
      % sorted(lab(i) for i in col0))
print('   row 311: %s, row 131: %s; entries outside the rows 500, 320, 140, 311, 131: %s'
      % (col0.get(zrow['311']), col0.get(zrow['131']), outside or 'none'))
print('   at general s, rows 311, 131 of the same combination: %s, %s'
      % (sp.factor(sp.expand(col.get(zrow['311'], 0))), sp.factor(sp.expand(col.get(zrow['131'], 0)))))
print('=> -1920 h (e_311 - e_131) + (rows 500, 320, 140): %s. With (T1) (o8_1..o8_3 span e_500, e_320, e_140), Z lies '
      'in col C at s = 0 wherever h != 0, identically in the jet: %s' % (ok_comb, ok_comb))
print('done (%.1fs)' % (time.time() - t0))
sys.exit(0 if ok_comb else 3)
