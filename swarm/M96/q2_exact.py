"""M96 q2: the three matrix facts behind the stratified Cramer rule, as polynomial identities over Q on M56's Q-model
of M40's engine (all 33 even kernel coordinates and h, g, s symbolic).  theorem.md, Lemma 2.

(T1) the six level-8 odd columns o8_* of M are zero outside the rows 9:500, 9:320, 9:140, and the 3 x 3 block on
     (o8_1, o8_2, o8_3) is triangular with constant diagonal;
(T2) the column o7_0 of M is 960 s (e_311 - e_131) plus entries on the rows 9:500, 9:320, 9:140;
(T3) M is affine in the 13 even coordinates of levels 7, 8, with derivatives free of jet coordinates;
     dM/de8_k = 0 except dM/de8_6, which lives on rows 500, 320, 140 and columns Pp, q11;
     for d7 = (2h+s, -7s, 105s, -105s, 7s, 0) on (e7_0..e7_5):  D := sum_k d7_k dM/de7_k lives on rows 500, 320, 140,
     311, 131 and columns o3_3, Pp, q11, and its rows 311 and 131 add up to zero;
(F)  d7 is the level-7 part of the fibre direction: the even conditions of stage 8 are killed by d7, and the even
     conditions of stage 9 along d7 lie in the image of the (constant) level-8 block, identically in the jet.
Exit status 0 iff all hold.
usage (repository root): swarm/sw run M96 swarm/M96/q2_exact.py
Last updated 2026-11-26 09:03 by M96 (Claude Fable 5.2)
"""
import pickle, sys, time, hashlib
import sympy as sp

t0 = time.time()
raw = open('swarm/M56/runs/qmodel.pkl', 'rb').read()
print('Q-model swarm/M56/runs/qmodel.pkl sha256 %s' % hashlib.sha256(raw).hexdigest()[:16])
Q = pickle.loads(raw)
names, onames = Q['names'], Q['onames']
ix = {n: i for i, n in enumerate(names)}
odd_labels, inv_labels = Q['odd_labels'], Q['inv_labels']
syms = sp.symbols(names)
h, g, s = syms[ix['ph']], syms[ix['pg']], syms[ix['ps']]
top = [n for n in names if n[0] == 'e' and int(n[1]) >= 7]
jet = [n for n in names if n[0] == 'e']


def lab(l):
    return '%d:%s' % (l[0], ''.join(str(t) for t in l[1]))


def pder(f, n):
    out = {}
    for e, c in f.items():
        if e[n]:
            e2 = list(e); k = e2[n]; e2[n] -= 1
            out[tuple(e2)] = out.get(tuple(e2), 0) + c * k
    return {e: c for e, c in out.items() if c}


def to_sp(f):
    tot = sp.Integer(0)
    for e, c in f.items():
        t = sp.Rational(c.numerator, c.denominator)
        for i, k in enumerate(e):
            if k:
                t *= syms[i] ** k
        tot += t
    return tot


def has_vars(f, vs):
    return any(e[ix[v]] for e in f for v in vs)


row = {l: i for i, l in enumerate(odd_labels)}
M = {(row[(st, mon)], onames.index(col)): f for (st, mon, col), f in Q['odd'].items()}
i500, i320, i140 = row[(9, (5, 0, 0))], row[(9, (3, 2, 0))], row[(9, (1, 4, 0))]
i311, i131 = row[(9, (3, 1, 1))], row[(9, (1, 3, 1))]
zf = {i500, i320, i140}
ok = True

# (T1)
o8 = [j for j, n in enumerate(onames) if n.startswith('o8_')]
t1a = all(i in zf for (i, j) in M if j in o8)
blk = sp.Matrix([[to_sp(M.get((i, onames.index(c)), {})) for c in ('o8_1', 'o8_2', 'o8_3')] for i in (i500, i320, i140)])
t1b = blk.is_upper and all(blk[k, k].is_number and blk[k, k] != 0 for k in range(3))
print('(T1) columns o8_* vanish outside rows 500, 320, 140: %s; block on (o8_1, o8_2, o8_3) = %s, triangular with '
      'constant non-zero diagonal: %s (determinant %s)' % (t1a, blk.tolist(), t1b, blk.det()))
ok &= t1a and bool(t1b)

# (T2)
j70 = onames.index('o7_0')
col = {i: to_sp(f) for (i, j), f in M.items() if j == j70}
t2 = set(col) <= zf | {i311, i131} and sp.expand(col[i311] - 960 * s) == 0 and sp.expand(col[i131] + 960 * s) == 0
print('(T2) column o7_0: rows %s; entry at 311: %s, at 131: %s  => 960 s (e_311 - e_131) mod rows 500, 320, 140: %s'
      % ([lab(odd_labels[i]) for i in sorted(col)], col[i311], col[i131], t2))
ok &= bool(t2)

# (T3)
D = {}
aff = True
jetfree = True
for n in top:
    Dn = {}
    for key, f in M.items():
        d = pder(f, ix[n])
        if d:
            Dn[key] = d
            aff &= not has_vars(d, top)
            jetfree &= not has_vars(d, jet)
    D[n] = Dn
print('(T3) M is affine in the 13 even coordinates of levels 7, 8: %s; the derivatives contain no jet coordinate: %s'
      % (aff, jetfree))
t3a = all(not D[n] for n in top if n.startswith('e8_') and n != 'e8_6')
t3b = all(i in zf and onames[j] in ('Pp', 'q11') for (i, j) in D['e8_6'])
print('     dM/de8_k = 0 for k != 6: %s; dM/de8_6 on rows 500, 320, 140 and columns Pp, q11 only: %s' % (t3a, t3b))
d7 = {'e7_0': 2 * h + s, 'e7_1': -7 * s, 'e7_2': 105 * s, 'e7_3': -105 * s, 'e7_4': 7 * s, 'e7_5': sp.Integer(0)}
DM = {}
for n, c in d7.items():
    for key, d in D[n].items():
        DM[key] = DM.get(key, 0) + c * to_sp(d)
DM = {k: sp.expand(x) for k, x in DM.items()}
DM = {k: x for k, x in DM.items() if x != 0}
rows = sorted({i for (i, j) in DM}); cols = sorted({j for (i, j) in DM})
t3c = set(rows) <= zf | {i311, i131} and all(onames[j] in ('o3_3', 'Pp', 'q11') for j in cols)
t3d = all(sp.expand(DM.get((i311, j), 0) + DM.get((i131, j), 0)) == 0 for j in range(len(onames)))
print('     D = sum d7_k dM/de7_k: rows %s, columns %s; only rows 500, 320, 140, 311, 131 and columns o3_3, Pp, q11: '
      '%s; rows 311 + 131 = 0: %s' % ([lab(odd_labels[i]) for i in rows], [onames[j] for j in cols], t3c, t3d))
print('     row 311 of D: %s' % {onames[j]: sp.factor(DM[(i311, j)]) for j in cols if (i311, j) in DM})
ok &= aff and jetfree and t3a and t3b and t3c and bool(t3d)

# (F)
E = Q['inv']
r8 = [l for l in inv_labels if l[0] == 8]
r9 = [l for l in inv_labels if l[0] == 9]
lev7 = [n for n in top if n.startswith('e7_')]
lev8 = [n for n in top if n.startswith('e8_')]
f8 = all(not pder(E[l], ix[n]) for l in r8 for n in lev8)
J87 = sp.Matrix([[to_sp(pder(E[l], ix[n])) for n in lev7] for l in r8])
d7v = sp.Matrix([d7[n] for n in lev7])
fa = all(sp.expand(x) == 0 for x in J87 * d7v)
J98 = sp.Matrix([[to_sp(pder(E[l], ix[n])) for n in lev8] for l in r9])
J98_const = all(not has_vars(pder(E[l], ix[n]), jet) for l in r9 for n in lev8)
aff9 = all(not has_vars(pder(E[l], ix[n]), top) for l in r9 for n in top)
w = sp.Matrix([sum(d7[n] * to_sp(pder(E[l], ix[n])) for n in lev7) for l in r9])
w = w.applyfunc(sp.expand)
# left kernel of J98 over Q(h, g, s)
LK = J98.T.nullspace()
fb = all(sp.simplify(sp.expand((v.T * w)[0, 0] * sp.lcm([sp.fraction(sp.together(x))[1] for x in v]))) == 0 for v in LK)
print('(F)  stage-8 even rows do not see level 8: %s; they kill d7: %s; stage-9 even rows are affine in levels 7, 8: %s; '
      'their level-8 block is free of jet coordinates: %s, of rank %d (left kernel of dimension %d); the stage-9 rows '
      'along d7 lie in its image, identically in the jet: %s'
      % (f8, fa, aff9, J98_const, J98.rank(), len(LK), fb))
print('     rows z-type of stage 9 along d7 (must vanish; the level-8 block is zero there): %s'
      % {lab(l): sp.factor(w[i]) for i, l in enumerate(r9) if l[1][2] >= 1 and w[i] != 0})
ok &= f8 and fa and aff9 and J98_const and bool(fb)
print('ALL EXACT CHECKS HOLD' if ok else 'A CHECK FAILS')
print('done (%.1fs)' % (time.time() - t0))
sys.exit(0 if ok else 3)
