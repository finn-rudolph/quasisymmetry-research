# Last updated 2026-11-26 11:39 by the referee of M98 and M99 (Claude Opus 5.5)
"""Referee of M98 (prior-art check, U34/U31): the wt-top forms of (ii-a)'s chart-N rows, rebuilt WITHOUT M83's
generator (swarm/M83/work/chart72Q.py) and analysed with Singular over Q(h0)[...] (another engine than M98's flint
substitutions).

Rows, own pipeline from M52's core (swarm/M52/work/core_iia_L10_nr2_top_allow.json, the same input as the generator):
  ratio map s1v -> nr2 s1v, nr3 -> nr2 nr3 on exponents, then the lowest power of nr2 divided out;
  the unknown that occurs in one row only, linearly (a5v at stage 9, a6v at stage 10), drops with its row;
  a4v (stage 9; then a5v at stage 10) eliminated by a flint RESULTANT with the row that is linear in it with a unit
  pivot (constant x guard powers x nr2 powers; checked); the lowest power of nr2 divided out again.
  Guard factors h0, g0, 8h0 + g0 are NOT stripped (they do not change a top form's support).
Top form: the part of maximal weight, wt = (2, 4, 1, 1, 2) on (a2v, a3v, s1v, nr2, nr3).
Checks (Singular; ring (0,h0),(a2v,a3v,s1v,nr2,nr3,g0): h0 a parameter, so a3v -> -2 a2v^2/(3 h0) is exact):
  A  the rows of lowest wt-degree on nr2 = 0, factored (flint), and the 2 x 2 algebra of M98's T1;
  B  Gamma: every top form vanishes on nr2 = s1v = 0, a3v = -2 a2v^2/(3 h0), identically in (h0, g0);
  C  S: every top form on nr2 = 0, a3v = -2 a2v^2/(3 h0) vanishes at g0 = 2h0 (so tau s1v divides it, with B);
  D  the surface ansatz a3v = c a2v^2 on nr2 = 0, c symbolic: minimal primes of the coefficient ideal in Q[c, h0, g0];
  E  dimension of the top-form cone at rational points (Singular over Q);
  F  census mod p on a line h0 = H (every g0 in F_p^*), the top forms read in characteristic p by Singular's parser.
usage: swarm/sw run M98 swarm/M98/review/ref98_tops.py STAGE [census: P,H ...]"""
import sys, os, json, time
from fractions import Fraction
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from qslib.singular import run, emit

stage = int(sys.argv[1])
census = [tuple(int(x) for x in a.split(',')) for a in sys.argv[2:]]
t0 = time.time()
d = json.load(open(os.path.join(ROOT, 'swarm', 'M52', 'work', 'core_iia_L10_nr2_top_allow.json')))
names = d['names']
V = ['h0', 'g0', 'a2v', 'a3v', 'a4v', 'a5v', 'a6v', 's1v', 'nr2', 'nr3']
iV = {v: i for i, v in enumerate(V)}
pos = [names.index(v) for v in V]
ctx = fmpq_mpoly_ctx.get(V, Ordering.degrevlex)
G = dict(zip(V, ctx.gens()))


def strip_nr2(f):
    dd = f.to_dict()
    k = min(e[iV['nr2']] for e in dd)
    if k == 0:
        return f
    return ctx.from_dict({tuple(x - (k if i == iV['nr2'] else 0) for i, x in enumerate(e)): c for e, c in dd.items()})


def load(terms):
    dd = {}
    for m, c in terms:
        assert all(m[i] == 0 for i in range(len(m)) if i not in pos)
        e = [m[i] for i in pos]
        e[iV['nr2']] += e[iV['s1v']] + e[iV['nr3']]          # ratio map (injective on monomials)
        num, _, den = c.partition('/')
        key = tuple(e)
        assert key not in dd
        dd[key] = fmpq(int(num), int(den) if den else 1)
    return strip_nr2(ctx.from_dict(dd))


rows = [('c%d' % k, load(t)) for k, t in enumerate(d['stage%d' % stage]['polys'])]
del d
UNITS = [G['h0'], G['g0'], 8 * G['h0'] + G['g0'], G['nr2']]


def is_unit(c):
    _, fl = c.factor()
    return all(any((q - u).is_zero() or (q + u).is_zero() for u in UNITS) for q, m in fl)


log = []


def say(s):
    print(s, flush=True)
    log.append(s)


# drop: unknowns in one row only, linearly
for v in ('a5v', 'a6v'):
    occ = [(l, f) for l, f in rows if f.degrees()[iV[v]] > 0]
    if len(occ) == 1:
        assert occ[0][1].degrees()[iV[v]] == 1
        rows = [(l, f) for l, f in rows if l != occ[0][0]]
        say('drop %s with its row %s (only occurrence, linear)' % (v, occ[0][0]))


def eliminate(rows, v, lab):
    piv_row = [f for l, f in rows if l == lab][0]
    assert piv_row.degrees()[iV[v]] == 1
    piv = piv_row.derivative(v)
    assert is_unit(piv), 'pivot not a unit'
    out = []
    for l, f in rows:
        if l == lab:
            continue
        if f.degrees()[iV[v]] == 0:
            out.append((l, f))
            continue
        r = f.resultant(piv_row, v)
        out.append((l, strip_nr2(r)))
    say('eliminate %s by a resultant with %s (pivot a unit: %d terms, factors %s)' % (
        v, lab, len(piv), ' '.join(str(q) for q, m in piv.factor()[1])))
    return out


rows = eliminate(rows, 'a4v', 'c2')
if stage == 10:
    rows = eliminate(rows, 'a5v', 'c12')
# duplicates up to a scalar
seen, uniq = {}, []
for l, f in rows:
    k = str(f * (fmpq(1) / f.leading_coefficient()))
    if k in seen:
        say('row %s equals row %s up to a constant: kept once' % (l, seen[k]))
        continue
    seen[k] = l
    uniq.append((l, f))
rows = uniq
for v in ('a4v', 'a5v', 'a6v'):
    assert all(f.degrees()[iV[v]] == 0 for l, f in rows), v
W = {'a2v': 2, 'a3v': 4, 's1v': 1, 'nr2': 1, 'nr3': 2}
wv = [W.get(v, 0) for v in V]


def wdeg(e):
    return sum(a * b for a, b in zip(wv, e))


tops = []
for l, f in rows:
    dd = f.to_dict()
    mw = max(wdeg(e) for e in dd)
    tops.append((l, mw, ctx.from_dict({e: c for e, c in dd.items() if wdeg(e) == mw}), len(dd)))
say('== ref98_tops.py stage %d: %d rows %s; wt-degrees %s; %.1f s' % (
    stage, len(rows), [l for l, f in rows], [mw for l, mw, t, n in tops], time.time() - t0))

# A: lowest wt-degree rows on nr2 = 0
lo = min(mw for l, mw, t, n in tops)
say('-- A. rows of wt-degree %d, top form on nr2 = 0, factored:' % lo)
low = {}
for l, mw, t, n in tops:
    if mw != lo:
        continue
    t0n = t.subs({iV['nr2']: 0})
    co, fl = t0n.factor()
    say('   %s: %s * %s' % (l, co, ' * '.join('(%s)^%d' % (q, m) if m > 1 else '(%s)' % q for q, m in fl)))
    low[l] = t0n
h0, g0, a2v, a3v, s1v = G['h0'], G['g0'], G['a2v'], G['a3v'], G['s1v']
F4 = s1v * (3 * h0 * a3v + 2 * a2v ** 2)
F0 = s1v * ((4 * h0 - 5 * g0) * h0 * a3v - 2 * g0 * a2v ** 2)
for l, form in (('c4', F4), ('c0', F0)):
    q, r = divmod(low[l], form)
    say('   %s on nr2 = 0 = (%s) * %s ; remainder zero: %s; cofactor a unit: %s' % (
        l, q, 'F4' if l == 'c4' else 'F0', r.is_zero(), is_unit(q)))
comb = F0 + g0 * F4
say('   F0 + g0 F4 = %s ; = -4 h0 tau s1v a3v (tau = g0/2 - h0): %s' % (
    comb, (comb - (-4 * h0 * (g0 * fmpq(1, 2) - h0) * s1v * a3v)).is_zero()))
# determinant of the coefficient matrix in the basis (s1v a3v, s1v a2v^2)
m = [[(3 * h0), ctx.from_dict({}) + 2], [(4 * h0 - 5 * g0) * h0, -2 * g0]]
det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
say('   det [[3h0, 2], [(4h0 - 5g0) h0, -2g0]] = %s = 8 h0 tau: %s' % (det, (det - 8 * h0 * (g0 * fmpq(1, 2) - h0)).is_zero()))
# other lowest rows in the span of F0, F4 (over Q(h0, g0))
for l, t0n in low.items():
    if l in ('c0', 'c4'):
        continue
    dd = t0n.to_dict()
    mons = set(dd)
    say('   %s: monomials in (a2v, a3v, s1v, nr3): %s' % (l, sorted({tuple(e[2:]) for e in mons})))

# write top forms for Singular
vs = ['a2v', 'a3v', 's1v', 'nr2', 'nr3', 'h0', 'g0']


def stxt(f):
    out = []
    for e, c in f.to_dict().items():
        assert all(e[iV[v]] == 0 for v in V if v not in vs)
        out.append('(%s)%s' % (c, ''.join('*%s^%d' % (v, e[iV[v]]) for v in vs if e[iV[v]])))
    return '+'.join(out) if out else '0'


TT = ',\n'.join(stxt(t) for l, mw, t, n in tops)
code = 'LIB "primdec.lib";\nring r = (0,h0), (a2v, a3v, s1v, nr2, nr3, g0), dp;\nideal T = %s;\n' % TT
code += ('int i; string sB = ""; string sC = ""; poly u; poly w;\n'
         'for (i = 1; i <= size(T); i++) {\n'
         '  u = subst(T[i], nr2, 0); u = subst(u, a3v, -2*a2v^2/(3*h0));\n'
         '  w = subst(u, s1v, 0); sB = sB + string(w == 0) + " ";\n'
         '  w = subst(u, g0, 2*h0); sC = sC + string(w == 0) + " ";\n'
         '}\n') + emit('B', 'sB') + emit('C', 'sC')
# C': the cofactors on S for the rows that do not vanish there: (u / (s1v (g0 - 2h0))) non-zero
code += ('string sN = "";\nfor (i = 1; i <= size(T); i++) {\n'
         '  u = subst(T[i], nr2, 0); u = subst(u, a3v, -2*a2v^2/(3*h0)); sN = sN + string(u != 0) + " ";\n}\n'
         + emit('N', 'sN'))
t1 = time.time()
R = run(code, timeout=600, max_rss_gb=2.0)
if not R.ok:
    say('   Singular (B, C): no answer (%s): unfinished' % R.reason)
    sys.exit(3)
B = R.values['B'].split()
C = R.values['C'].split()
N = R.values['N'].split()
say('-- B. Gamma {nr2 = s1v = 0, 3 h0 a3v + 2 a2v^2 = 0}: top forms vanishing identically: %d of %d %s' % (
    B.count('1'), len(B), '' if B.count('1') == len(B) else [tops[i][0] for i, x in enumerate(B) if x != '1']))
say('-- C. S {nr2 = 0, 3 h0 a3v + 2 a2v^2 = 0}: top forms vanishing identically on S: %d of %d (%s); the others vanish '
    'at g0 = 2h0: %d of %d (failures: %s)  [Singular %.0f s]' % (
        N.count('0'), len(N), [tops[i][0] for i, x in enumerate(N) if x == '0'],
        sum(1 for i, x in enumerate(N) if x == '1' and C[i] == '1'), N.count('1'),
        [tops[i][0] for i, x in enumerate(N) if x == '1' and C[i] != '1'], time.time() - t1))

# D: surface ansatz a3v = c a2v^2 on nr2 = 0, coefficient ideal in Q[c, h0, g0]
K = fmpq_mpoly_ctx.get(['a2v', 's1v', 'nr3', 'c', 'h0', 'g0'], Ordering.lex)
ka2v, ks1v, knr3, kc, kh0, kg0 = K.gens()
img = [kh0, kg0, ka2v, kc * ka2v ** 2, K.from_dict({}), K.from_dict({}), K.from_dict({}), ks1v, K.from_dict({}), knr3]
coefs = {}
for l, mw, t, n in tops:
    q = t.compose(*img, ctx=K)
    for e, co in q.to_dict().items():
        key = (l, e[0], e[1], e[2])
        coefs.setdefault(key, {})
        ee = (0, 0, 0, e[3], e[4], e[5])
        coefs[key][ee] = coefs[key].get(ee, fmpq(0)) + co
P = [K.from_dict(dd) for dd in coefs.values()]
P = [p for p in P if not p.is_zero()]
code = ('LIB "primdec.lib";\nring r = 0, (c, h0, g0), dp;\nideal I = %s;\nideal Gs = std(I);\n' %
        ',\n'.join(str(p).replace('**', '^') for p in P))
code += ('list L = minAssGTZ(Gs); int i; string s = ""; ideal pq;\n'
         'for (i = 1; i <= size(L); i++) { pq = std(L[i]); s = s + "[" + string(dim(pq)) + "] " + string(pq) + " ;; "; }\n'
         + emit('comp', 's') + 'ideal E = eliminate(Gs, c);\n' + emit('elim', 'string(E)'))
code += 'list FL = factorize(E[1]); string fs = ""; for (i = 1; i <= size(FL[1]); i++) { fs = fs + string(FL[1][i]) + "^" + string(FL[2][i]) + " "; }\n' + emit('fac', 'fs')
t1 = time.time()
R = run(code, timeout=900, max_rss_gb=2.0)
if not R.ok:
    say('-- D. Singular: no answer (%s): unfinished' % R.reason)
    sys.exit(3)
say('-- D. surface ansatz {nr2 = 0, a3v = c a2v^2}: %d coefficient polynomials in (c, h0, g0); minimal primes:' % len(P))
for comp in R.values['comp'].split(' ;; '):
    if comp.strip():
        say('   %s' % comp.strip()[:300])
say('   eliminant in (h0, g0), factored: %s  [Singular %.0f s]' % (R.values['fac'], time.time() - t1))

# E: dimension at rational points
pts = [(3, 6), (5, 10), (-1, -2), (3, 7), (1, -3), (6, 6)] if stage == 9 else [(3, 6), (3, 7)]
TQ = ',\n'.join(stxt(t) for l, mw, t, n in tops)
code = 'ring r0 = 0, (a2v, a3v, s1v, nr2, nr3, h0, g0), dp;\nideal T = %s;\n' % TQ
code += 'ring r1 = 0, (a2v, a3v, s1v, nr2, nr3), dp;\nideal J; string s = "";\n'
for (hh, gg) in pts:
    code += ('setring r0; ideal Tp = subst(subst(T, h0, %d), g0, %d); setring r1; J = std(imap(r0, Tp)); '
             's = s + "(%d,%d):" + string(dim(J)) + "/" + string(dim(std(J + ideal(nr2)))) + " ";\n' % (hh, gg, hh, gg))
# on the line g0 = 2h0: the top-dimensional minimal primes (is S the only one?)
code += 'LIB "primdec.lib";\nlist LL; int jj; string sp = ""; ideal Jq;\n'
for (hh, gg) in pts:
    if gg != 2 * hh:
        continue
    code += ('setring r0; ideal Tq = subst(subst(T, h0, %d), g0, %d); setring r1; Jq = std(imap(r0, Tq)); '
             'LL = minAssGTZ(Jq); sp = sp + "(%d,%d): ";\n'
             'for (jj = 1; jj <= size(LL); jj++) { if (dim(std(LL[jj])) == dim(Jq)) { sp = sp + string(std(LL[jj])) + " ;; "; } }\n'
             % (hh, gg, hh, gg))
code += emit('dims', 's') + emit('topcomp', 'sp')
t1 = time.time()
R = run(code, timeout=900, max_rss_gb=2.0)
if not R.ok:
    say('-- E. Singular: no answer (%s): unfinished' % R.reason)
else:
    say('-- E. affine dimension of the top-form cone / with nr2 = 0 added (projective = affine - 1): %s  [%.0f s]' % (
        R.values['dims'], time.time() - t1))
    say('   top-dimensional minimal primes on g0 = 2h0: %s' % R.values['topcomp'])

# F: census mod p on the line h0 = H
for (p, H) in census:
    code = 'ring r = %d, (a2v, a3v, s1v, nr2, nr3, g0), dp;\npoly h0 = %d;\nideal T = %s;\n' % (p, H, TQ)
    code += ('int k; string ss = ""; ideal J;\nfor (k = 1; k < %d; k++) { J = std(subst(T, g0, k)); '
             'ss = ss + string(k) + ":" + string(dim(J) - 1) + " "; }\n' % p) + emit('scan', 'ss')
    t1 = time.time()
    R = run(code, timeout=1500, max_rss_gb=2.0)
    if not R.ok:
        say('-- F. census p = %d, h0 = %d: no answer (%s): unfinished' % (p, H, R.reason))
        continue
    vals = dict(tuple(int(x) for x in it.split(':')) for it in R.values['scan'].split())
    from collections import Counter
    cnt = Counter(vals.values())
    gen = cnt.most_common(1)[0][0]
    exc = {k: v for k, v in vals.items() if v != gen}
    say('-- F. census p = %d, h0 = %d: affine cone dims (the unused ring variable g0 subtracted) %s; exceptions g0 -> dim: %s; 2h0 = %d, -8h0 = %d mod p  [%.0f s]' % (
        p, H, dict(cnt), exc, (2 * H) % p, (-8 * H) % p, time.time() - t1))
# G: is the top-form system jointly quasi-homogeneous with deg h0 = deg g0 = 1 (then its special set in (h0, g0) is a
# union of lines through the origin, and a census on one line h0 = H sees every rational slope mod p)?
import sympy as sp
diffs = set()
for l, mw, t, n in tops:
    ms = list(t.to_dict())
    for e in ms[1:]:
        diffs.add(tuple(a - b for a, b in zip(e, ms[0])))
cols = [iV[v] for v in ('a2v', 'a3v', 's1v', 'nr2', 'nr3', 'h0', 'g0')]
Mx = sp.Matrix([[dd[c] for c in cols] for dd in sorted(diffs)])
ns = Mx.nullspace()
# a solution with w_h0 = w_g0 = 1 exists iff the target (.., 1, 1) lies in span(ns) restricted to those two entries
ok = False
if ns:
    Bm = sp.Matrix.hstack(*ns)
    sol = sp.Matrix([[Bm[5, j] for j in range(Bm.shape[1])], [Bm[6, j] for j in range(Bm.shape[1])]])
    try:
        x = sol.gauss_jordan_solve(sp.Matrix([1, 1]))[0]
        x = x.subs({sy: 0 for sy in x.free_symbols})
        w = Bm * x
        ok = True
    except ValueError:
        ok = False
say('-- G. top forms jointly quasi-homogeneous with deg h0 = deg g0 = 1: %s%s (nullspace dimension %d)' % (
    ok, (' ; one weight vector on (a2v, a3v, s1v, nr2, nr3, h0, g0): %s' % list(w)) if ok else '', len(ns)))
say('[total %.0f s]' % (time.time() - t0))
