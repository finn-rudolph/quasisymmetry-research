"""Referee of M101: Lemma 2's level-7 hypothesis at s = 0 (exact over Q on M56's Q-model, all 33 even kernel
coordinates and h, g symbolic).

The free family F(y) = invariant stage-9 jets with the levels <= 6 of y. Its directions (d7, d8) in the 13 even
coordinates of levels 7, 8 solve J87 d7 = 0 (stage-8 even rows; level 8 does not enter them) and J97 d7 + J98 d8 = 0
(stage-9 even rows; affine in levels 7, 8, M96 (F)). Printed: J87 at s = 0 (is it jet-free? its rank and kernel),
the level-8 block J98 (rank), J97 at s = 0 restricted to ker J87, and hence the space of level-7 parts of the family's
directions at s = 0 (the hypothesis: span(e7_0)); dimension of the direction space (5 expected).
usage (repository root): swarm/sw run M101 swarm/M101/review/ref_family_s0.py
Written 2026-11-26 by the referee of M101 (Claude Opus 5.5).
"""
import pickle, sys, time, hashlib
import sympy as sp

t0 = time.time()
raw = open('swarm/M56/runs/qmodel.pkl', 'rb').read()
print('Q-model swarm/M56/runs/qmodel.pkl sha256 %s' % hashlib.sha256(raw).hexdigest()[:16])
Q = pickle.loads(raw)
names = Q['names']
ix = {n: i for i, n in enumerate(names)}
syms = sp.symbols(names)
h, g, s = syms[ix['ph']], syms[ix['pg']], syms[ix['ps']]
jet = [syms[ix[n]] for n in names if n[0] == 'e']
lev7 = ['e7_%d' % k for k in range(6)]
lev8 = ['e8_%d' % k for k in range(7)]


def to_sp(f):
    tot = sp.Integer(0)
    for e, c in f.items():
        t = sp.Rational(c.numerator, c.denominator)
        for i, k in enumerate(e):
            if k:
                t *= syms[i] ** k
        tot += t
    return tot


E = {l: to_sp(f) for l, f in Q['inv'].items()}
r8 = [l for l in Q['inv_labels'] if l[0] == 8]
r9 = [l for l in Q['inv_labels'] if l[0] == 9]
J87 = sp.Matrix([[sp.expand(sp.diff(E[l], syms[ix[n]])) for n in lev7] for l in r8])
J88 = sp.Matrix([[sp.expand(sp.diff(E[l], syms[ix[n]])) for n in lev8] for l in r8])
J97 = sp.Matrix([[sp.expand(sp.diff(E[l], syms[ix[n]])) for n in lev7] for l in r9])
J98 = sp.Matrix([[sp.expand(sp.diff(E[l], syms[ix[n]])) for n in lev8] for l in r9])
top = [syms[ix[n]] for n in lev7 + lev8]
print('stage-8 even rows do not see level 8: %s' % (J88 == sp.zeros(*J88.shape)))
print('J87 free of jet coordinates: %s; J98 free of jet coordinates: %s; J97 free of levels 7, 8: %s'
      % (not (set().union(*[x.free_symbols for x in J87]) & set(jet)),
         not (set().union(*[x.free_symbols for x in J98]) & set(jet)),
         not (set().union(*[x.free_symbols for x in J97]) & set(top))))
print('J87 (general s) =')
sp.pprint(J87.applyfunc(sp.factor))
J87_0 = J87.subs(s, 0)
print('rank J87 at general s: %d; at s = 0: %d' % (J87.rank(), J87_0.rank()))
ker0 = J87_0.nullspace()
print('ker J87 at s = 0: %s' % [list(v) for v in ker0])
print('(ker J87 at s = 0 is 4-dimensional: the stage-9 rows must cut it down)')
print('rank J98 = %d (level-8 directions with zero level-7 part: %d)' % (J98.rank(), 7 - J98.rank()))
# level-7 parts of the directions: d in ker J87 with J97 d in im J98, i.e. N^T J97 d = 0 for a basis N of the left
# kernel of J98 (J98 is constant)
N = J98.T.nullspace()
NT = sp.Matrix.hstack(*N).T
B0 = sp.Matrix.hstack(*ker0)
W = (NT * J97.subs(s, 0) * B0).applyfunc(sp.expand)
print('W := N^T J97 B0 at s = 0 (%d x %d; N: left kernel of J98, B0: basis of ker J87): free of jet coordinates: %s'
      % (W.shape[0], W.shape[1], not (set().union(*[x.free_symbols for x in W]) & set(jet))))
nzrows = [i for i in range(W.shape[0]) if any(x != 0 for x in W.row(i))]
print('non-zero rows of W:')
sp.pprint(W.extract(nzrows, list(range(W.shape[1]))).applyfunc(sp.factor))
rkW = W.rank(simplify=True)
kW = W.nullspace(simplify=True)
print('rank W = %d over Q(h, g, jet); kernel %s' % (rkW, [list(B0 * v) for v in kW]))
ok = rkW == 3 and len(kW) == 1 and all(sp.simplify((B0 * kW[0])[k]) == 0 for k in range(1, 6))
# where can the rank of W drop? gcd of its 3 x 3 minors
from itertools import combinations
Wn = W.extract(nzrows, list(range(W.shape[1])))
cols = [c for c in range(4) if c != 0]
mins = []
for rr in combinations(range(Wn.shape[0]), 3):
    for cc in combinations(range(4), 3):
        d = sp.factor(Wn.extract(list(rr), list(cc)).det())
        if d != 0:
            mins.append(d)
gm = mins[0]
for d in mins[1:]:
    gm = sp.gcd(gm, d)
print('3 x 3 minors of W: %d non-zero; gcd %s' % (len(mins), sp.factor(gm)))
print('RESULT: at s = 0 the level-7 part of every direction of the free family is a multiple of e7_0 '
      '(= d7|_{s=0} / 2h), wherever the gcd above is non-zero: %s' % ok)
print('done (%.1fs)' % (time.time() - t0))
sys.exit(0 if ok else 3)
