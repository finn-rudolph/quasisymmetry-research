"""M103 prior-art check (R11 I85): the column facts behind M96's Lemma 2 on the wall g = 0, as polynomial identities
over Q on M56's Q-model of M40's engine (all even kernel coordinates and h, g, s symbolic). Read-only use of the
Q-model and of M96's conventions (swarm/M96/q2_exact.py).

At g = 0 the free family of invariant stage-9 jets gains the direction k0 = e7_1 - (6 e3_3 + 3 h^2) e8_3 (68342c39 (b):
A k0 = 0 at g = 0). By (T3) of 75e0c575, M is affine in levels 7, 8 with jet-free derivatives and dM/de8_3 = 0, so the
family moves M along k0 by dM/de7_1 (a matrix in h, g, s). Lemma 2 at g = 0 needs its columns in
Z = span(e_500, e_320, e_140, e_311 - e_131). This prints:
  (a) dM/de7_k for k = 0..5: support (rows, columns) and entries, at general g;
  (b) dM/de7_1 at g = 0: in Z?  and dM/de7_1 = N0 + g N1: the part N1 (what an escape e7_1 ~ c'/g adds at order 1);
  (c) D = sum d7_k dM/de7_k at g = 0 (unchanged: M96's (T3) is an identity in g);
  (d) the stage-8 and stage-9 even rows along k0 at g = 0 (68342c39 (b) re-read: A k0 = 0) and along e7_1 at general g.
Exit 0 iff dM/de7_1 at g = 0 has its columns in Z and (d) holds.
usage (repository root): swarm/sw run M103 swarm/M103/prior/g0_columns.py
Last updated 2026-11-26 14:06 by the prior-art checker of M103 (Claude Opus 5.5)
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


def inZ(Dm):
    """columns of a sparse matrix {(i, j): sympy expr} in Z: support in rows 500, 320, 140, 311, 131, rows 311 + 131 = 0"""
    rows = {i for (i, j) in Dm}
    if not rows <= zf | {i311, i131}:
        return False
    return all(sp.expand(Dm.get((i311, j), 0) + Dm.get((i131, j), 0)) == 0 for j in range(len(onames)))


# (a)
D = {}
for n in top:
    Dn = {}
    for key, f in M.items():
        d = pder(f, ix[n])
        if d:
            assert not has_vars(d, jet), 'derivative with jet coordinates (T3 fails?)'
            Dn[key] = sp.expand(to_sp(d))
    D[n] = {k: x for k, x in Dn.items() if x != 0}
for k in range(6):
    n = 'e7_%d' % k
    print('(a) dM/d%s: %s' % (n, {(lab(odd_labels[i]), onames[j]): sp.factor(x) for (i, j), x in sorted(D[n].items())}))
print('    dM/de8_k non-zero for k in %s' % [n for n in top if n.startswith('e8_') and D[n]])

# (b)
D71 = D['e7_1']
N0 = {k: sp.expand(x.subs(g, 0)) for k, x in D71.items()}
N0 = {k: x for k, x in N0.items() if x != 0}
N1 = {k: sp.expand(sp.diff(x, g).subs(g, 0)) for k, x in D71.items()}
N1 = {k: x for k, x in N1.items() if x != 0}
deg_g = max((sp.Poly(x, g).degree() for x in D71.values()), default=0)
b0 = inZ(N0)
print('(b) dM/de7_1 at g = 0: %s; columns in Z: %s' % ({(lab(odd_labels[i]), onames[j]): sp.factor(x)
                                                       for (i, j), x in sorted(N0.items())}, b0))
print('    degree of dM/de7_1 in g: %d; N1 = d/dg at g = 0: %s; columns of N1 in Z: %s'
      % (deg_g, {(lab(odd_labels[i]), onames[j]): sp.factor(x) for (i, j), x in sorted(N1.items())}, inZ(N1)))
ok &= b0

# (c)
d7 = {'e7_0': 2 * h + s, 'e7_1': -7 * s, 'e7_2': 105 * s, 'e7_3': -105 * s, 'e7_4': 7 * s, 'e7_5': sp.Integer(0)}
DM = {}
for n, c in d7.items():
    for key, d in D[n].items():
        DM[key] = DM.get(key, 0) + c * d
DM0 = {k: sp.expand(x.subs(g, 0)) for k, x in DM.items()}
DM0 = {k: x for k, x in DM0.items() if x != 0}
print('(c) D = sum d7_k dM/de7_k at g = 0: columns in Z: %s; row 311: %s'
      % (inZ(DM0), {onames[j]: sp.factor(DM0[(i311, j)]) for j in range(len(onames)) if (i311, j) in DM0}))
ok &= inZ(DM0)

# (d) even rows along k0 = e7_1 - (6 e3_3 + 3 h^2) e8_3
E = Q['inv']
e33 = syms[ix['e3_3']]
bad = []
for l in inv_labels:
    if l[0] not in (8, 9):
        continue
    a = to_sp(pder(E[l], ix['e7_1'])) - (6 * e33 + 3 * h ** 2) * to_sp(pder(E[l], ix['e8_3']))
    a0 = sp.expand(a.subs(g, 0))
    if a0 != 0:
        bad.append((lab(l), sp.factor(a0)))
print('(d) even rows of stages 8, 9 along k0 at g = 0 (68342c39 (b) says: only row 9:410 may be non-zero, and A k0 = 0 '
      'holds on the affine part; here the full derivative): %s' % bad)
gen = []
for l in inv_labels:
    if l[0] not in (8, 9):
        continue
    a = sp.expand(to_sp(pder(E[l], ix['e7_1'])))
    if a != 0:
        gen.append((lab(l), sp.factor(a)))
print('    even rows along e7_1 at general g: %s' % gen)
dok = not bad
print('    A k0 = 0 at g = 0 on every even row of stages 8, 9: %s' % dok)
ok &= dok

# (e) the level-7 part of the free family at g = 0 lies in span(d7, e7_1): kernel of the stage-8 even rows' level-7
#     Jacobian J87 (stage 8 does not see level 8, M96 (F)); and the level-8 block of stage 9 keeps rank 3 at g = 0
lev7 = [n for n in top if n.startswith('e7_')]
lev8 = [n for n in top if n.startswith('e8_')]
r8 = [l for l in inv_labels if l[0] == 8]
r9 = [l for l in inv_labels if l[0] == 9]
J87 = sp.Matrix([[to_sp(pder(E[l], ix[n])) for n in lev7] for l in r8])
J87g0 = J87.subs(g, 0).applyfunc(sp.expand)
ker87 = J87g0.nullspace()
d7v = sp.Matrix([d7[n] for n in lev7])
e71 = sp.Matrix([1 if n == 'e7_1' else 0 for n in lev7])
span_ok = len(ker87) == 2 and sp.Matrix.hstack(*(ker87 + [d7v, e71])).rank() == 2
print('(e) stage-8 even rows, level-7 Jacobian at g = 0: rank %d over Q(jet, h, s), kernel dimension %d; kernel = '
      'span(d7, e7_1): %s; jet coordinates in J87: %s'
      % (J87g0.rank(), len(ker87), span_ok, sorted({str(x) for x in J87g0.free_symbols})))
J98 = sp.Matrix([[to_sp(pder(E[l], ix[n])) for n in lev8] for l in r9]).subs(g, 0).applyfunc(sp.expand)
print('    stage-9 level-8 block at g = 0: rank %d (3 at general g, 75e0c575); symbols %s'
      % (J98.rank(), sorted({str(x) for x in J98.free_symbols})))
# the level-7 part x7 of a family direction (levels <= 6 fixed): J87 x7 = 0 and J97 x7 in col(J98), i.e.
# N^T J97 x7 = 0 for the left kernel N of J98 (stage-9 rows are affine in levels 7, 8: (F))
J97 = sp.Matrix([[to_sp(pder(E[l], ix[n])) for n in lev7] for l in r9])
fam = {}
for gv, tag in ((0, 'g = 0'), (g, 'general g')):
    J98g = sp.Matrix([[to_sp(pder(E[l], ix[n])) for n in lev8] for l in r9]).subs(g, gv).applyfunc(sp.expand)
    Nk = J98g.T.nullspace()
    cond = sp.Matrix.vstack(J87.subs(g, gv), *[(v.T * J97.subs(g, gv)) for v in Nk]).applyfunc(sp.expand)
    kk = cond.nullspace()
    ins = len(kk) and sp.Matrix.hstack(*(kk + ([d7v, e71] if gv == 0 else [d7v]))).rank() == len(kk)
    fam[tag] = (len(kk), bool(ins))
    if gv == 0:
        # where can the dimension jump? gcd of the maximal minors of cond (rank 6 - 2 = 4)
        from itertools import combinations
        rk = cond.rank()
        gcdm = sp.Integer(0)
        monos = set()
        rows_nz = [i for i in range(cond.rows) if any(x != 0 for x in cond.row(i))]
        for R in combinations(rows_nz, rk):
            for Cc in combinations(range(cond.cols), rk):
                dm = sp.expand(cond.extract(list(R), list(Cc)).det())
                if dm != 0:
                    gcdm = sp.gcd(gcdm, dm)
                    if len(sp.Add.make_args(dm)) == 1:
                        monos.add(str(sp.factor(dm)))
        print('    g = 0: rank of the conditions %d; gcd of the maximal minors: %s; minors that are monomials: %s '
              '(a monomial c h^k means: the family is span(d7, e7_1) exactly where h != 0)'
              % (rk, sp.factor(gcdm), sorted(monos)[:4]))
    print('    level-7 parts of the family directions at %s: dimension %d; equal to %s: %s; jet symbols in the '
          'conditions: %s' % (tag, len(kk), 'span(d7, e7_1)' if gv == 0 else 'span(d7)', bool(ins),
                              sorted({str(x) for x in cond.free_symbols} - {'ph', 'ps', 'pg'})))
span_ok = fam['g = 0'] == (2, True)
ok &= span_ok and J98.rank() == 3
# (f) for U37 (not part of the exit status): along a class-1 end of E_T(R) the jet is y0 + (c'/g) k(g) + O(g) with
#     k(g) = k0 - (30 g / kappa_6) k1 + 3 h g e8_3 + O(g^2) (0d44ccda); the k0 part moves M by (c'/g) dM/de7_1 (row 500
#     only, (b)), invisible to K and S; the finite shift t k1, t = -30 c'/kappa_6, moves M by t dM/dk1 with
#     k1 = e6_2 - (5/2)(2 e3_3 + h^2) e7_2 + c e8_3 + (5/2)(2 e3_3 + h^2)^2 e8_4 (68342c39): is dM/dk1 in Z?
D62 = {}
aff6 = True
for key, f in M.items():
    d = pder(f, ix['e6_2'])
    if d:
        aff6 &= not has_vars(d, [n for n in jet if int(n[1]) >= 6])
        D62[key] = sp.expand(to_sp(d))
Dk1 = {}
for key in set(D62) | set(D['e7_2']):
    x = sp.expand(D62.get(key, 0) - sp.Rational(5, 2) * (2 * e33 + h ** 2) * D['e7_2'].get(key, 0))
    x = sp.expand(x.subs(g, 0))
    if x != 0:
        Dk1[key] = x
print('(f) M affine in e6_2 with a derivative free of levels >= 6: %s; dM/dk1 at g = 0 (e8_3, e8_4 do not move M): '
      'rows %s; columns in Z: %s' % (aff6, sorted({lab(odd_labels[i]) for (i, j) in Dk1}), inZ(Dk1)))
print('    entries of dM/dk1 at g = 0 outside the rows 500, 320, 140: %s'
      % {(lab(odd_labels[i]), onames[j]): sp.factor(x) for (i, j), x in sorted(Dk1.items()) if i not in zf})
print('ALL CHECKS HOLD' if ok else 'A CHECK FAILS')
print('done (%.1fs)' % (time.time() - t0))
sys.exit(0 if ok else 3)
