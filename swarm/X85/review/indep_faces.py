"""X85 referee: the decisive deductions of the constant-curvature theorem, recomputed from the referee's own rows
(indep_rows.pkl, written by indep_rows.py) with the referee's own face, series and elimination code.

Checks (all exact):
 A. bounded T at a pole of x: weights (x:1, T_j: j); the limits of Q3/x^6 and Q4/x^10;
 B. algebraicity: R = C3 reduced by the Q2 flow, DR; weighted top forms, full U-degree, resultant;
 C. growing T at a pole of x (0<a<2, a=2, a>2) and poles of T over finite x: upper envelopes and faces;
 D. isotropic direction T = J x + h, h ~ H x^t: upper envelope of Q2 on t < 1 and its face;
 E. the conic x^2 + T^2 = A: Laurent coefficients at a pole from an independent series construction,
    then an independent elimination (Groebner basis) showing the coefficient system has no solution.
Usage: swarm/sw run X85 swarm/X85/review/indep_faces.py [indep_rows.pkl]
"""
import pickle
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp
from flint import Ordering, fmpq, fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
src = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / 'indep_rows.pkl'
data = pickle.load(open(src, 'rb'))
VARS, ROWS = data['vars'], data['rows']
EXTRA = ['Ti', 'J', 'A', 'Q']
NAMES = VARS + EXTRA
ctx = fmpq_mpoly_ctx.get(NAMES, Ordering.lex)
g = dict(zip(NAMES, ctx.gens()))
idx = {nm: i for i, nm in enumerate(NAMES)}
zero, one = ctx.constant(0), ctx.constant(1)
JETS = [nm for nm in VARS if nm.startswith('h')]
NJ = len(JETS)
CONST = 'b20 b11 b02 c30 c21 c12 c03 e40 e31 e22 e13 e04 j2 j4 I2 pp I4 pp2'.split()
NEW = ['e40', 'e31', 'e22', 'e13', 'e04', 'j4', 'pp2']
k, L, nu, nui, x = g['k0'], g['L'], g['nu'], g['nui'], g['x']


def load(name):
    d = {}
    for m, (a, b) in ROWS[name].items():
        d[tuple(list(m) + [0] * len(EXTRA))] = fmpq(a, b)
    return ctx.from_dict(d)


R0 = {nm: load(nm) for nm in ROWS}
RELS = [L * k - 1, nui * nu - 1]


def red(p, extra=()):
    for r in list(RELS) + list(extra):
        p = divmod(p, r)[1]
    return p


c0 = red(nu**2 * (1 - L**4))
cc = red(2 * nu * L**2)

SYM = {nm: sp.Symbol(nm) for nm in NAMES}


def tosym(p, vals=None):
    vals = vals or {}
    vs = [vals.get(nm, SYM[nm]) for nm in NAMES]
    out = sp.S.Zero
    for m, cf in p.to_dict().items():
        t = sp.Rational(int(cf.p), int(cf.q))
        for e, val in zip(m, vs):
            if e:
                t *= val**int(e)
        out += t
    return out


def weighted_top(p, weights):
    """weights: name -> Fraction. Return (top weight, top part, max weight per monomial list)."""
    wt = {}
    for m in p.to_dict():
        wt[m] = sum((Fr(int(m[idx[nm]])) * w for nm, w in weights.items()), Fr(0))
    top = max(wt.values())
    part = ctx.from_dict({m: cf for m, cf in p.to_dict().items() if wt[m] == top})
    return top, part


t0 = time.time()
# ------------------------------------------------------------------ A. bounded T
print('A. bounded T at a pole of x')
W = {'x': Fr(1), **{h: Fr(j) for j, h in enumerate(JETS)}}
lim = {}
for name, expect_w in (('Q3', 6), ('Q4', 10)):
    w, part = weighted_top(R0[name], W)
    vals = {h: 0 for h in JETS[1:]}
    vals['x'] = 1
    val = sp.expand(tosym(part, vals))
    lim[name] = val
    newc = [c for c in NEW if val.has(SYM[c])]
    print(f'  {name}: top weight {w} (expected {expect_w}); limit {sp.factor(val)}; new constants at top: {newc}')
    assert w == expect_w and not newc
kk, nn, TT, II = SYM['k0'], SYM['nu'], SYM['h0'], SYM['I2']
LL, NI = SYM['L'], SYM['nui']
sub_inv = {LL: 1 / kk, NI: 1 / nn}
A3 = sp.expand(kk**2 * nn * lim['Q3'].subs(sub_inv) / 4)
A4 = sp.expand(5 * nn**3 * lim['Q4'].subs(sub_inv) / 108)
print('  A3 =', A3, ';  A4 =', A4, ';  7 A3 + A4 =', sp.expand(7 * A3 + A4))
assert sp.expand(A3 - (13 * kk**2 * II - 14 * kk**2 * TT - 37 * nn)) == 0
assert sp.expand(A4 - (-91 * kk**2 * II + 98 * kk**2 * TT - 61 * nn)) == 0
assert sp.expand(7 * A3 + A4 + 320 * nn) == 0
# the T-jets of positive order really carry positive weight in every top monomial they appear in: shown by the
# limit being taken with them set to zero; all monomials of the row have weight <= the top (max taken above).

# ------------------------------------------------------------------ B. algebraicity
print('B. algebraicity of T over C(x)')
h = [g[nm] for nm in JETS]
Ti = g['Ti']
TREL = [Ti * h[0] - 1]
Q2 = R0['Q2']
assert Q2.degrees()[idx['h2']] == 1 and all(Q2.degrees()[idx[nm]] == 0 for nm in JETS[3:])
lead = Q2.derivative(idx['h2'])
assert red(lead - fmpq(8, 3) * h[0]).is_zero()
Tacc = red(-fmpq(3, 8) * (Q2 - lead * h[2]))           # T * T'' = Tacc on Q2 = 0
acc = red(Ti * Tacc, TREL)                               # T'' = acc(x, T, U, 1/T)
DTAB = {'x': red(x**2 + c0 + cc * h[0]), 'h0': h[1], 'h1': acc, 'Ti': red(-h[1] * Ti**2, TREL)}


def Dflow(p):
    out = zero
    dg = p.degrees()
    for nm, d in DTAB.items():
        if dg[idx[nm]] > 0:
            out += p.derivative(idx[nm]) * d
    assert all(dg[idx[nm]] == 0 for nm in JETS[2:])
    return red(out, TREL)


subs = [g[nm] for nm in NAMES]
subs[idx['h2']] = acc
subs[idx['h3']] = Dflow(acc)
subs[idx['h4']] = Dflow(subs[idx['h3']])
C3 = R0['C3']
assert all(C3.degrees()[idx[nm]] == 0 for nm in JETS[5:])
R = red(C3.compose(*subs), TREL)
DR = Dflow(R)
WB = {'x': Fr(1), 'h0': Fr(1, 2), 'h1': Fr(3, 2), 'Ti': Fr(-1, 2)}
vv = sp.Symbol('v')
forms = []
for nm, p, deg in (('R', R, 3), ('DR', DR, 4)):
    w, part = weighted_top(p, WB)
    f = sp.expand(tosym(part, {'x': 1, 'h0': 1, 'Ti': 1, 'h1': vv}))
    print(f'  {nm}: U-degree {p.degrees()[idx["h1"]]}, top weight {w}, top form at (1,1,v): {f}')
    assert p.degrees()[idx['h1']] == deg and sp.degree(f, vv) == deg and not (f.free_symbols - {vv})
    forms.append(f)
res = sp.resultant(forms[0], forms[1], vv)
print('  resultant of the top forms:', res)
assert res != 0

# ------------------------------------------------------------------ C. growing T, poles of T over finite x
print('C. growing T')
aa = sp.Symbol('a')


def envelope(p, wfun, interval, label):
    """wfun(name) -> sympy linear function of a. Check on the open interval which monomials are top, uniformly."""
    lo, hi = interval
    tests = [lo + Fr(1, 7) * (hi - lo) * i for i in range(1, 7)] if hi is not None else [lo + Fr(i, 3) for i in range(1, 30)]
    lin = {}
    for m, cf in p.to_dict().items():
        lin[m] = sp.expand(sum(int(m[idx[nm]]) * wfun(nm) for nm in ('x', 'h0', 'h1', 'h2', 'Ti') if m[idx[nm]]))
    # the top set must be the same at every test point and be the set of monomials of maximal linear weight
    tops = []
    for a0 in tests:
        vals = {m: l.subs(aa, sp.Rational(a0.numerator, a0.denominator)) for m, l in lin.items()}
        mx = max(vals.values())
        tops.append(frozenset(m for m, val in vals.items() if val == mx))
    assert len(set(tops)) == 1, f'{label}: top set changes inside the interval'
    top = tops[0]
    wtop = lin[next(iter(top))]
    # every other monomial: weight difference is linear in a and must be < 0 on the closed interval ends
    for m, l in lin.items():
        dif = sp.expand(l - wtop)
        if m in top:
            assert dif == 0
            continue
        ends = [sp.Rational(lo.numerator, lo.denominator)]
        if hi is not None:
            ends.append(sp.Rational(hi.numerator, hi.denominator))
        else:
            assert sp.diff(dif, aa) <= 0
        assert all(dif.subs(aa, e) <= 0 for e in ends) and any(True for _ in [0])
    return wtop, ctx.from_dict({m: p.to_dict()[m] for m in top})


# pole of x, 0<a<2: x ~ 1, T ~ a, U ~ a+1;  T T'' = Tacc
w, part = envelope(Tacc, lambda nm: {'x': 1, 'h0': aa, 'h1': aa + 1}[nm], (Fr(0), Fr(2)), '0<a<2')
HH = sp.Symbol('H')
form = sp.expand(tosym(part, {'x': 1, 'h0': HH, 'h1': aa * HH}))
eqa = sp.factor(aa * (aa + 1) * HH**2 - form)
print('  0<a<2: top of T*acc has weight', w, '; T T\'\' - top =', eqa)
assert sp.expand(eqa - HH**2 * (4 * aa + 1) * (aa - 1) / 2) == 0
w, part = weighted_top(R, {'x': Fr(1), 'h0': Fr(1), 'h1': Fr(2), 'Ti': Fr(-1)})
form = sp.factor(tosym(part, {'x': 1, 'h0': HH, 'h1': HH, 'Ti': 1 / HH}))
print('  a=1: R top weight', w, 'form', form)
assert w == 5 and sp.expand(form + 9 * HH * (HH**2 + 1)) == 0
# a = 2: T ~ H x^2, Dx ~ mu x^2 with mu = 1 + c H; U ~ 2 H mu x^3, T'' ~ 6 H mu^2 x^4 (also mu = 0: o(.))
mu = sp.Symbol('mu')
Hm = (mu - 1) * kk**2 / (2 * nn)
vals = {'x': 1, 'h0': Hm, 'h1': 2 * mu * Hm, 'Ti': 1 / Hm, 'L': 1 / kk, 'nui': 1 / nn}
w, part = weighted_top(Tacc, {'x': Fr(1), 'h0': Fr(2), 'h1': Fr(3)})
form = sp.factor(Hm * 6 * mu**2 * Hm - tosym(part, vals))
print('  a=2: T*acc top weight', w, '; T T\'\' - top =', form)
assert w == 6 and sp.expand(form - Hm**2 * (40 * mu**2 - 23 * mu + 1) / 4) == 0
w, part = weighted_top(R, {'x': Fr(1), 'h0': Fr(2), 'h1': Fr(3), 'Ti': Fr(-2)})
form = sp.factor(tosym(part, vals))
print('  a=2: R top weight', w, 'form', form)
assert w == 8 and sp.expand(form + 31 * Hm**3 * mu / 2) == 0
# a > 2: Dx ~ c T, x ~ 1, T ~ a, U ~ 2a-1, T'' ~ 3a-2
w, part = envelope(Tacc, lambda nm: {'x': 1, 'h0': aa, 'h1': 2 * aa - 1}[nm], (Fr(2), None), 'a>2')
print('  a>2: top of T*acc:', tosym(part), ' weight', w)
assert tosym(part) == -SYM['h1']**2
# finite x pole of T: x ~ 0, T ~ a, U ~ 2a+1, T'' ~ 3a+2
w, part = envelope(Tacc, lambda nm: {'x': 0, 'h0': aa, 'h1': 2 * aa + 1}[nm], (Fr(0), None), 'finite x')
print('  finite x: top of T*acc:', tosym(part), ' weight', w)
assert tosym(part) == -SYM['h1']**2
print('  => a>2: a(2a-1) = -a^2; finite x: a(2a+1) = -a^2; no positive solution.')

# ------------------------------------------------------------------ D. isotropic direction
print('D. T = J x + h at a pole of x')
J = g['J']
JREL = [J**2 + 1]
hj = [g[nm] for nm in JETS]
T0iso = J * x + hj[0]
DT2 = {'x': red(x**2 + c0 + cc * T0iso, JREL)}
DT2.update({JETS[j]: hj[j + 1] for j in range(NJ - 1)})


def Diso(p):
    out = zero
    dg = p.degrees()
    for nm, d in DT2.items():
        if dg[idx[nm]] > 0:
            out += p.derivative(idx[nm]) * d
    return red(out, JREL)


Tj = [T0iso]
for j in range(1, 6):
    Tj.append(Diso(Tj[-1]))


def iso_row(p):
    s_ = [g[nm] for nm in NAMES]
    for j in range(6):
        s_[idx[JETS[j]]] = Tj[j]
    assert all(p.degrees()[idx[nm]] == 0 for nm in JETS[6:])
    return red(p.compose(*s_), JREL)


Q2i = iso_row(Q2)
tt = sp.Symbol('t')
# group monomials by (x-degree + sum j * e_j, total h-degree): weight = base + t * hdeg
groups = {}
for m, cf in Q2i.to_dict().items():
    base = int(m[idx['x']]) + sum(j * int(m[idx[JETS[j]]]) for j in range(NJ))
    hd = sum(int(m[idx[JETS[j]]]) for j in range(NJ))
    groups.setdefault((base, hd), {})[m] = cf
keys = sorted(groups)
best = {}
for b_, d_ in keys:
    best[d_] = max(best.get(d_, -99), b_)
print('  max base weight per h-degree:', dict(sorted(best.items())))
# on -1 < t < 1 the top must be the h-linear group of base 3: compare 3 + t with best[d] + d t
for d_, b_ in best.items():
    if d_ == 1:
        assert b_ == 3
        continue
    for tv in (Fr(-1), Fr(1)):
        assert b_ + d_ * tv <= 3 + tv, (d_, b_, tv)
    if d_ != 1:
        # strictly below inside the interval: the difference is linear, so check it is not identically zero
        assert not (b_ == 3 + 0 and d_ == 1)
# strictness inside (-1, 1): equality at an interior point would need equality on the whole line
for d_, b_ in best.items():
    if d_ != 1:
        assert not (b_ - 3 == 0 and d_ - 1 == 0)
        mid = Fr(0)
        assert b_ + d_ * mid < 3 + mid
face = ctx.from_dict(groups[(3, 1)])
vals = {'x': 1, 'J': SYM['J']}
for j in range(NJ):
    vals[JETS[j]] = HH * sp.rf(tt, j)
form = sp.factor(sp.expand(tosym(face, vals)))
print('  face at weight 3+t (h-linear):', form)
assert sp.expand(form - sp.Rational(4, 3) * SYM['J'] * HH * (tt - 1) * (2 * tt + 3)) == 0
print('  => h = O(1/x) at every pole of x; x^2 + T^2 = 2 J x h + h^2 is bounded there.')
print(f'  ({time.time()-t0:.1f}s)', flush=True)

# ------------------------------------------------------------------ E. the conic
print('E. the conic x^2 + T^2 = A')
# series in Q = 1/x.  S_j := Q^(1+j) T_j is a power series; S_0 = J sqrt(1 - A Q^2);
# D = -(1 + c0 Q^2 + c Q S_0) d/dQ, hence S_(j+1) = (1 + c0 Q^2 + c Q S_0) ((1+j) S_j - Q S_j').
Qv, A = g['Q'], g['A']
ORD = 14


def trunc(p, n=ORD):
    return ctx.from_dict({m: cf for m, cf in p.to_dict().items() if m[idx['Q']] <= n}) if not p.is_zero() else p


def smul(a, b):
    return red(trunc(trunc(a) * trunc(b)), JREL)


sq = zero
from math import comb
for j in range(ORD // 2 + 1):
    # sqrt(1 - y) = sum_j binom(1/2, j) (-y)^j
    cj = sp.binomial(sp.Rational(1, 2), j) * (-1)**j
    sq += fmpq(int(cj.p), int(cj.q)) * A**j * Qv**(2 * j)
S = [red(J * sq, JREL)]
fac = red(1 + c0 * Qv**2 + cc * Qv * S[0], JREL)
for j in range(5):
    Sj = S[-1]
    S.append(smul(fac, (1 + j) * Sj - Qv * Sj.derivative(idx['Q'])))
# check: S_1 from D(x^2+T^2) = 0, i.e. T T' = -x x'
lhs = smul(S[0], S[1])   # Q^3 T T'
rhs = red(-smul(one, (1 + c0 * Qv**2 + cc * Qv * S[0])), JREL)  # Q^3 (-x x') = -(1 + c0 Q^2 + c Q S0)
assert red(lhs - rhs, JREL).is_zero() or trunc(red(lhs - rhs, JREL), ORD - 2).is_zero()


def laurent(p, depth):
    """Coefficients of x^d of p on the conic, d from the top weight down `depth` steps."""
    wts = {}
    for m in p.to_dict():
        wts[m] = int(m[idx['x']]) + sum((1 + j) * int(m[idx[JETS[j]]]) for j in range(NJ))
    W = max(wts.values())
    assert W - (-depth) <= ORD - 2
    tot = zero
    for m, cf in p.to_dict().items():
        term = ctx.from_dict({tuple(0 if i == idx['x'] or NAMES[i] in JETS else e for i, e in enumerate(m)): cf})
        term *= Qv**(W - wts[m])
        for j in range(NJ):
            for _ in range(int(m[idx[JETS[j]]])):
                term = smul(term, S[j])
        tot += term
    tot = red(trunc(tot), JREL)
    # x^d coefficient = coefficient of Q^(W - d)
    out = {}
    for d in range(W, -depth - 1, -1):
        out[d] = ctx.from_dict({tuple(0 if i == idx['Q'] else e for i, e in enumerate(m)): cf
                                for m, cf in tot.to_dict().items() if m[idx['Q']] == W - d}) \
            if any(m[idx['Q']] == W - d for m in tot.to_dict()) else zero
    return W, out


co = {}
for nm, depth in (('Q2', 2), ('C3', 0), ('Q3', 0)):
    W, out = laurent(R0[nm], depth)
    co[nm] = out
    nz = [d for d in sorted(out, reverse=True) if not out[d].is_zero()]
    print(f'  {nm}: weight {W}; nonzero Laurent coefficients at x^d, d = {nz}')

zz, yy, bb, BB, mm = sp.symbols('z y b B m')
Jn = SYM['J']


def norm(p):
    ex = sp.expand(tosym(p, {'L': 1 / kk, 'nui': 1 / nn}))
    ex = sp.expand(ex.subs({SYM['A']: zz * kk**2, SYM['b11']: -Jn * bb * kk**2,
                            SYM['b20']: (BB + 2 * SYM['b02'] - SYM['pp']) / 4}))
    ex = sp.expand(sp.rem(sp.expand(ex), Jn**2 + 1, Jn))
    ex = sp.expand(sp.rem(ex, II**2 - yy * kk**2, II))
    return ex


E0 = norm(co['Q2'][2])
E1 = norm(co['Q2'][1])
E2 = norm(co['C3'][3])
E3 = norm(co['Q3'][4])
E4 = norm(co['Q2'][-2])
for nm_, ex in (('[x^2]Q2', E0), ('[x]Q2', E1), ('[x^3]C3', E2), ('[x^4]Q3', E3), ('[x^-2]Q2', E4)):
    print(f'  {nm_} =', sp.factor(ex))
lane = {
    'E0': sp.expand(3 * E0 / kk**2 - (-4 * zz - BB + 4 * yy + 12 * bb - 2)),
    'E1': sp.expand(-3 * E1 / (2 * Jn * nn) - (8 * zz - 2 * BB - 2 * yy + 3 * bb * kk**4 - 6 * bb + 4)),
    'E2': sp.expand(12 * E2 / (Jn * kk**2) - (-260 * zz - 25 * BB + 20 * yy + 6 * bb * kk**4 + 60 * bb - 19)),
    'E4': sp.expand(E4 + kk**6 * zz**2 * bb / 2),
}
for key, val in lane.items():
    val = sp.expand(sp.rem(sp.expand(val), Jn**2 + 1, Jn))
    print(f'  lane formula {key}: difference', val)
    assert val == 0
# independent elimination on the RAW coefficients (no normalisation): unknowns A, I2, b20, b02, pp, b11 and any
# other constant present; parameters k, nu with k nu != 0 (saturation variable wk); J^2 = -1.
def raw(p):
    ex = sp.together(sp.expand(tosym(p, {'L': 1 / kk, 'nui': 1 / nn})))
    num = sp.expand(sp.numer(ex))
    return sp.expand(sp.rem(num, Jn**2 + 1, Jn))


polys = [raw(co['Q2'][2]), raw(co['Q2'][1]), raw(co['C3'][3]), raw(co['Q3'][4]), raw(co['Q2'][-2])]
fs = sorted({str(s_) for p_ in polys for s_ in p_.free_symbols})
print('  free symbols of the raw system:', fs)
wk = sp.Symbol('wk')    # wk = 1/(k nu): saturation by k nu
gens = [wk] + [SYM[s_] for s_ in fs if s_ not in ('J', 'k0', 'nu')] + [Jn, kk, nn]
GB = sp.groebner(polys + [Jn**2 + 1, wk * kk * nn - 1], *gens, order='grevlex')
print('  Groebner basis of {five raw coefficients, J^2+1, wk k nu - 1}:', list(GB))
assert list(GB) == [1]
print(f'  => no conic (any A, including A = 0) satisfies levels <= 4 at its pole.  ({time.time()-t0:.1f}s)')
print('ALL REFEREE FACE CHECKS PASSED')
