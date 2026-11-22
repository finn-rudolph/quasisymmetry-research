"""M70 item 1 (b): rank C <= 26 at every jet and every (h, g, s), by four explicit kernel vectors (exact, on the Q-model).

Independent of oddcore_q.py's elimination: it reads the Q-model's odd matrix C (28 x 30) directly.
Structure used (checked here, not assumed):
  * the odd columns of levels 7-8 (o7_0..o7_5, o8_0..o8_5) occur only in 11 rows; o8_0 occurs in none (a zero column);
  * on the rows R7 = {rows with level-7 entries but no level-8 entries}, the entries in o7_0..o7_4 are polynomials in
    (h, g, s) only; A7 = R7 x (o7_0..o7_4);
  * the level-8 entries (rows R8 = {19, 20, 23}) are polynomials in (h, g, s) only; B8 = R8 x (o8_1..o8_5).
Kernel vectors (supported on levels 7-8, o7_5 = 0): k1 = e(o8_0); k2, k3 a basis of ker B8 (level 8 only); k4 = x (a
kernel vector of A7 in o7_0..o7_4) + y with B8 y = -(R8 x (o7_0..o7_4)) x. Each is verified as C k = 0 on all 28 rows,
exactly over Q[jet, h, g, s] (sympy builds x, y over Q(h, g, s); the product with C is checked with fmpq_mpoly).
Logic for "everywhere": if A7(h, g, s) has a non-zero kernel vector x (rank A7 <= 4 identically) then at every point
dim ker C >= 4: if rank B8 = 3 then dim ker C >= 1 (o8_0) + 2 (ker B8) + 1 (x extended by a solution y); if rank B8 < 3
then dim ker C >= 1 + 3.
usage: rankC_cert.py
"""
import sys, os, time, pickle
from fractions import Fraction
import sympy as sp
from flint import fmpq_mpoly_ctx, Ordering, fmpq

TMP = os.environ.get('M70_TMP', '/tmp')
t0 = time.time()
Q = pickle.load(open(os.path.join(TMP, 'qmodel.pkl'), 'rb'))
names = Q['names']; cols = Q['onames']
Ccols = [c for c in cols if c not in ('Pp', 'q11')]
par = ('ph', 'pg', 'ps')
pidx = [names.index(n) for n in par]
h, g, s = sp.symbols('h g s')
rows = Q['odd_labels']


def ent(r, c):
    st, mon = rows[r]
    return Q['odd'].get((st, mon, c), {})


def is_param_only(d):
    return all(all(e == 0 for i, e in enumerate(m) if i not in pidx) for m in d)


def to_sym(d):
    out = 0
    for m, c in d.items():
        out += sp.Rational(c.numerator, c.denominator) * h ** m[pidx[0]] * g ** m[pidx[1]] * s ** m[pidx[2]]
    return out


L7 = ['o7_%d' % i for i in range(6)]; L8 = ['o8_%d' % i for i in range(6)]
touch = [r for r in range(len(rows)) if any(ent(r, c) for c in L7 + L8)]
R8 = [r for r in touch if any(ent(r, c) for c in L8)]
R7 = [r for r in touch if r not in R8]
print('rows touching levels 7-8:', touch, '; with level-8 entries:', R8, '; o8_0 column zero:', not any(ent(r, 'o8_0') for r in range(len(rows))))
assert not any(ent(r, 'o8_0') for r in range(len(rows)))
x_cols = L7[:5]
assert all(is_param_only(ent(r, c)) for r in R7 for c in x_cols), 'A7 has a jet-dependent entry'
assert all(is_param_only(ent(r, c)) for r in R8 for c in L8), 'B8 has a jet-dependent entry'
A7 = sp.Matrix([[to_sym(ent(r, c)) for c in x_cols] for r in R7])
B8 = sp.Matrix([[to_sym(ent(r, c)) for c in L8[1:]] for r in R8])
print('A7 (rows %s x %s):' % (R7, x_cols))
sp.pprint(A7.applyfunc(sp.factor), wrap_line=False)
print('B8 (rows %s x %s):' % (R8, L8[1:]))
sp.pprint(B8.applyfunc(sp.factor), wrap_line=False)
rA = A7.rank(simplify=True); rB = B8.rank(simplify=True)
print('rank A7 over Q(h, g, s) = %d; rank B8 = %d' % (rA, rB))
nsA = A7.nullspace(simplify=True)
assert len(nsA) == 5 - rA
x = nsA[0]
den = sp.lcm([sp.fraction(sp.together(v))[1] for v in x])
x = (x * den).applyfunc(sp.factor)
assert (A7 * x).applyfunc(sp.expand) == sp.zeros(len(R7), 1)
print('kernel vector x of A7 (o7_0..o7_4), polynomial:', list(x))
# 5 x 5 minors of A7 vanish identically: rank <= 4 for every (h, g, s)
nsB = [v for v in B8.nullspace(simplify=True)]
kB = []
for v in nsB:
    dv = sp.lcm([sp.fraction(sp.together(t))[1] for t in v])
    kB.append((v * dv).applyfunc(sp.factor))
print('kernel of B8 (o8_1..o8_5):', [list(v) for v in kB])
# B8 y = -J x: the jet-dependent level-7 entries of the rows R8; solve on the chart of a 3x3 minor of B8
ctx = fmpq_mpoly_ctx.get(tuple(names), Ordering.degrevlex)


def fq(d):
    return ctx.from_dict({m: fmpq(c.numerator, c.denominator) for m, c in d.items()}) if d else ctx.from_dict({})


def sym_to_fq(e):
    e = sp.Poly(sp.expand(e), h, g, s)
    out = ctx.from_dict({})
    for (a, b, c), co in e.terms():
        mon = [0] * len(names); mon[pidx[0]] = a; mon[pidx[1]] = b; mon[pidx[2]] = c
        co = sp.Rational(co)
        out = out + ctx.from_dict({tuple(mon): fmpq(int(co.p), int(co.q))})
    return out


# choose the 3x3 minor of B8 with the simplest determinant
best = None
import itertools
for cc in itertools.combinations(range(5), 3):
    dtm = sp.factor(B8[:, list(cc)].det())
    if dtm != 0 and (best is None or len(str(dtm)) < len(str(best[1]))):
        best = (cc, dtm)
cc, dB = best
print('3x3 minor of B8 used (columns %s): det = %s' % ([L8[1:][i] for i in cc], dB))
# right-hand side over the jet ring: r = -(J x) on the rows R8 (fmpq_mpoly); y_cc = adj(B8_cc) r / det, y_other = 0
xq = [sym_to_fq(v) for v in x]
rhs = []
for r in R8:
    acc = ctx.from_dict({})
    for c, xv in zip(x_cols, xq):
        acc = acc - fq(ent(r, c)) * xv
    rhs.append(acc)
Bcc = B8[:, list(cc)]
adj = Bcc.adjugate()
yq = [ctx.from_dict({})] * 5
for a, i in enumerate(cc):
    acc = ctx.from_dict({})
    for b in range(3):
        acc = acc + sym_to_fq(adj[a, b]) * rhs[b]
    yq[i] = acc
dq = sym_to_fq(dB)
# k4 = (dB * x on o7_0..o7_4, 0 on o7_5) + (y on o8_1..o8_5): polynomial
vecs = {}
k1 = {'o8_0': ctx.from_dict({tuple([0] * len(names)): 1})}
vecs['k1'] = k1
for t, v in enumerate(kB):
    vecs['k%d' % (t + 2)] = {c: sym_to_fq(v[i]) for i, c in enumerate(L8[1:]) if v[i] != 0}
k4 = {c: dq * xv for c, xv in zip(x_cols, xq)}
for i, c in enumerate(L8[1:]):
    if not yq[i].is_zero():
        k4[c] = yq[i]
vecs['k4'] = k4
ok = True
for nm, k in vecs.items():
    bad = 0
    for r in range(len(rows)):
        acc = ctx.from_dict({})
        for c, kv in k.items():
            e = ent(r, c)
            if e:
                acc = acc + fq(e) * kv
        if not acc.is_zero():
            bad += 1
    print('C %s = 0 on all %d rows (exact over Q[jet, h, g, s]): %s; support %s; entry terms %s' % (
        nm, len(rows), bad == 0, sorted(k), [len(v) for v in k.values()]))
    ok &= bad == 0
# independence: coordinates (o8_0, two ker-B8 pivots, o7 coordinate of x)
print('all four kernel vectors verified:', ok)
print("rank C <= 26 identically needs only: o8_0 a zero column and rank A7 <= 4 (both exact above). (%.1fs)" % (time.time() - t0))
