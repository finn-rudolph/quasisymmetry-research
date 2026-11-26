"""Referee of M103 (short referee of the prior-art check): the z-exponent >= 2 step of M96's Theorem 1 at g = 0, over Q,
by an engine independent of M40's (no M40 engine, no Q-model, no m63lib/m96lib/z0lib): the M63 referee's engine
(swarm/M63/review/ref_engine.py: chi harmonic, B = grad chi, div u = 0, [u, B] = 0, u.B = 1 written from the
definitions over Q, python-flint), loaded unchanged up to its "H1 at n = 9" section, with the 2-jet put on the wall:
u12 = h, u21 = 2s - h (g = 0). Background: invariant jet through level 4 with h, s, the invariant 3-jet a0..a3 and
the invariant 4-jet c0..c4 symbolic (every invariant jet over (h, 0, s) through level 4; no stage condition imposed,
so every identity below is a polynomial identity in these symbols).

Coordinate-free statements checked (stage L conditions use levels <= L - 1, as in the engine):
 (F7) The level-7 parts of the free family at g = 0: a level-7 invariant kernel element is the level-7 part of a
      tangent direction of the invariant stage-9 jets with levels <= 6 fixed iff its stage-8 column vanishes and its
      stage-9 column vanishes on the z-type rows (the z-free rows are filled by level-8 streams, T_9 of rank 3).
      Over the 6-dimensional level-7 kernel: the solution space is span(X7, s(x^7)) wherever h s != 0, with
      X7 = (2h+s) g(Im zeta^7) - s s(Re zeta^7) (M96's -d7) and s(x^7) the stream of x^7 (M40's e7_1 up to scale).
 (F8) Level 8: the invariant level-8 kernel (7-dimensional) has T_9 of rank 3 (constant on the streams), and
      G = g(Im zeta^8), SH = s(Re zeta^8), SB = s(x^8), K = kk(Re zeta^7) - (h+s) s((x^2+y^2) Re zeta^6) lie in its
      kernel: they span the level-8 family directions.
 (A)  Stage-10 columns (nine z-type rows) of the six family directions G, SH, SB, K, X0 (X7 completed), K0 (s(x^7)
      completed, its stage-9 z-free rows killed by a level-8 stream). On the six rows with z-exponent >= 2:
      l1 = [x z^5], l2 = [x y z^4], l3 = 3[x^3 z^3] + [x y^2 z^3], l4 = [x^3 y z^2] + [x y^3 z^2] - 12(h+2s)[x^3 z^3]
      kill every column identically, and the block has rank 2 where h s != 0 (a 2 x 2 minor c h^2 s). Hence the
      functionals on these six rows that kill A at g = 0 are exactly span(l1..l4) where h s != 0: the step of M96's
      Theorem 1 that compares phi = kappa^T R with the l_i. (Level-9 columns are z-free: d23b8cb5 (a), all g.)
 (x)  Extra, not needed for the rule: K0's z^1 rows; whether l5 = l5o - Omega/(2240 h s)[x^3 z^3] (Omega of M63 at
      g = 0) kills K0 (the prior check's "left kernel of A at g = 0 is span(l1..l5)"); rank of the 9 z-type rows.
usage (repository root): swarm/sw run M103 swarm/M103/review/ref_g0_cge2.py      (seconds)
Written 2026-11-26 by the short referee of M103 (Claude Opus 5.5).
"""
import sys, time
from fractions import Fraction
from itertools import combinations
import sympy as sp

t0 = time.time()
src = open('swarm/M63/review/ref_engine.py').read()
src = src[:src.index('# ---------------------------------------------------------------- H1 at n = 9')]
for a, b in (('u12 = h - cst(Fraction(1, 2)) * g', 'u12 = h'),
             ('u21 = cst(2) * s - h + cst(Fraction(1, 2)) * g', 'u21 = cst(2) * s - h')):
    assert src.count(a) == 1, a
    src = src.replace(a, b)
G = {'__name__': 'ref_engine_g0'}
exec(compile(src, 'swarm/M63/review/ref_engine.py [g = 0]', 'exec'), G)
ctx, x, y, z, h, s = G['ctx'], G['x'], G['y'], G['z'], G['h'], G['s']
ZERO, ONE, cst, Level, LV, BG = G['ZERO'], G['ONE'], G['cst'], G['Level'], G['LV'], G['BG']
Lin, rows_at, dPsi_part, respond, column = G['Lin'], G['rows_at'], G['dPsi_part'], G['respond'], G['column']
stream, gel, kkel, add, ReIm, VARS = G['stream'], G['gel'], G['kkel'], G['add'], G['ReIm'], G['VARS']
allok = True


def chk(label, val):
    global allok
    print('%-118s %s' % (label, val), flush=True)
    allok &= bool(val)


def nog(f):
    return all(e[VARS.index('g')] == 0 for e in f.to_dict())


chi_bg, u_bg = BG
chk('background on the wall: no g anywhere in chi, u (levels <= 4)', nog(chi_bg) and all(nog(c) for c in u_bg))
SY = sp.symbols(VARS)


def S(f):
    return sp.sympify(str(f).replace('^', '**'), locals={str(v): v for v in SY}) if not f.is_zero() else sp.Integer(0)


hS, sS = SY[VARS.index('h')], SY[VARS.index('s')]


def complete(el, n, upto):
    """particular solutions of the linearised equations of levels n+1..upto (no compensation)"""
    d_chi, d_u = el
    for m in range(n + 1, upto + 1):
        pc, pu = LV[m].solve({k: -c for k, c in rows_at(Lin(BG, d_chi, d_u), m).items()})
        d_chi, d_u = d_chi + pc, [d_u[i] + pu[i] for i in range(3)]
    return d_chi, d_u


def nz(col):
    return {m: c for m, c in col.items() if not c.is_zero()}


# ------------------------------------------------------------------ (F7) level-7 parts of the family
GENS = ctx.gens()


def to_f(e):
    """sympy polynomial in VARS -> fmpq_mpoly"""
    out = ZERO
    for monom, co in sp.Poly(sp.expand(e), *SY).terms():
        co = sp.Rational(co)
        t = cst(Fraction(int(co.p), int(co.q)))
        for v, k in zip(GENS, monom):
            if k:
                t = t * v ** k
        out = out + t
    return out


def is_monomial(d):
    return d != 0 and all(isinstance(f, sp.Symbol) or (f.is_Pow and isinstance(f.base, sp.Symbol)) or f.is_Number
                          for f in sp.Mul.make_args(sp.factor(d)))


def monomial_minor(Mx, r):
    """a non-zero r x r minor of Mx that is a monomial (times a constant), or None"""
    for R in combinations(range(Mx.rows), r):
        for Cc in combinations(range(Mx.cols), r):
            d = sp.factor(Mx.extract(list(R), list(Cc)).det())
            if is_monomial(d):
                return d
    return None


def matrix(cols_):
    keys = {}
    for col in cols_:
        for k in col:
            keys.setdefault(k, len(keys))
    Mx = sp.zeros(len(keys), len(cols_))
    for j, col in enumerate(cols_):
        for k, v in col.items():
            Mx[keys[k], j] = S(v)
    return Mx, keys


def combo(vec, basis):
    d_chi, d_u = ZERO, [ZERO] * 3
    for co, (a, b) in zip(vec, basis):
        if co != 0:
            f = to_f(co)
            d_chi = d_chi + f * a
            d_u = [d_u[i] + f * b[i] for i in range(3)]
    return d_chi, d_u


LV[7] = Level(7)
n7 = len(LV[7].free)
basis7 = [LV[7].kernel([ONE if i == j else ZERO for i in range(n7)]) for j in range(n7)]
J8, k8 = matrix([nz(dPsi_part(*el, 4)) for el in basis7])        # stage 8 sees levels <= 7 only
print('(F7) level-7 invariant kernel: dimension %d; stage-8 columns: %d rows, rank %d over Q(h, s, jet), symbols %s'
      % (n7, J8.rows, J8.rank(), sorted(str(v) for v in J8.free_symbols)), flush=True)
m8 = monomial_minor(J8, 2)
chk('(F7) stage 8: rank 2 wherever h s != 0 (a 2 x 2 minor monomial in h, s: %s)' % m8, J8.rank() == 2 and m8 is not None)
ker = []
for v in J8.nullspace():
    den = sp.lcm([sp.fraction(sp.cancel(t))[1] for t in v])
    v = (v * den).applyfunc(sp.cancel)
    ker.append(v)
Bk = sp.Matrix.hstack(*ker)
mk = monomial_minor(Bk, len(ker))
chk('(F7) stage-8 kernel: %d polynomial vectors, independent wherever h s != 0 (minor %s)' % (len(ker), mk),
    len(ker) == 4 and mk is not None)
els = [combo(list(v), basis7) for v in ker]
chk('(F7) the four combinations have zero stage-8 column identically', all(not nz(dPsi_part(*e, 4)) for e in els))
N9, k9 = matrix([{m: c for m, c in nz(dPsi_part(*complete(e, 7, 8), 5)).items() if m[2] > 0} for e in els])
m9 = monomial_minor(N9, 2)
chk('(F7) stage 9 (z-type rows) on the stage-8 kernel: rank %d, a 2 x 2 minor monomial in h, s: %s' % (N9.rank(), m9),
    N9.rank() == 2 and m9 is not None)
print('     => the level-7 parts of the family at g = 0 form a 2-dimensional space wherever h s != 0', flush=True)
re7, im7 = ReIm(7)
X7 = add((cst(2) * h + s, gel(im7)), (-s, stream(re7)))
SX7 = stream(x ** 7)


def cond_zero(el):
    c8 = nz(dPsi_part(*el, 4))
    c9 = {m: c for m, c in nz(dPsi_part(*complete(el, 7, 8), 5)).items() if m[2] > 0}
    return not c8 and not c9


chk('(F7) X7 = (2h+s) g(Im zeta^7) - s s(Re zeta^7): stage-8 column 0 and stage-9 z-type rows 0 (identically)',
    cond_zero(X7))
chk('(F7) s(x^7): stage-8 column 0 and stage-9 z-type rows 0 at g = 0 (identically)', cond_zero(SX7))
print('     so the level-7 parts of the family at g = 0 are exactly span(X7, s(x^7)) where h s != 0 (independent for '
      's != 0)', flush=True)

# ------------------------------------------------------------------ (F8) level 8
n8 = len(LV[8].free)
basis8 = [LV[8].kernel([ONE if i == j else ZERO for i in range(n8)]) for j in range(n8)]
r9 = {}
cols8 = []
for el in basis8:
    c9 = nz(dPsi_part(*el, 5))
    for k in c9:
        r9.setdefault(k, len(r9))
    cols8.append(c9)
T9 = sp.Matrix(len(r9), n8, lambda i, j: 0)
for j, col in enumerate(cols8):
    for k, c in col.items():
        T9[r9[k], j] = S(c)
re8, im8 = ReIm(8)
re6, im6 = ReIm(6)
lev8 = {'G': gel(im8), 'SH': stream(re8), 'SB': stream(x ** 8),
        'K': add((ONE, kkel(re7)), (-(h + s), stream((x * x + y * y) * re6)))}
z8 = all(not nz(dPsi_part(*el, 5)) for el in lev8.values())
consts = [j for j in range(n8) if all(T9[i, j].is_number for i in range(T9.rows))]
rk_const = T9.extract(list(range(T9.rows)), consts).rank() if consts else 0
print('(F8) level-8 invariant kernel: dimension %d; T_9 rows %s; rank over Q(h, s, jet) %d; constant columns %d of rank '
      '%d' % (n8, sorted(r9), T9.rank(), len(consts), rk_const), flush=True)
chk('(F8) G, SH, SB, K have zero stage-9 column; T_9 has rank 3 on constant columns: level-8 family = span(G, SH, SB, K)',
    z8 and rk_const == 3 and T9.rank() == 3 and n8 == 7)

# ------------------------------------------------------------------ (A) stage-10 columns
dirs = {k: respond(v, 8, False) for k, v in lev8.items()}
dirs['X0'] = respond(X7, 7, True)
dirs['K0'] = respond(SX7, 7, True)
cols = {k: column(v) for k, v in dirs.items()}
ZT = [(5, 0, 1), (3, 2, 1), (1, 4, 1), (3, 1, 2), (1, 3, 2), (3, 0, 3), (1, 2, 3), (1, 1, 4), (1, 0, 5)]
C2 = [m for m in ZT if m[2] >= 2]
c = {k: (lambda m, cc=cc: cc.get(m, ZERO)) for k, cc in cols.items()}
for k in cols:
    print('   %-3s z-type rows: %s' % (k, {'%d%d%d' % m: str(c[k](m)) for m in ZT if not c[k](m).is_zero()}))
hs2 = h + cst(2) * s
LAM = {'l1': lambda cc: cc((1, 0, 5)), 'l2': lambda cc: cc((1, 1, 4)),
       'l3': lambda cc: cst(3) * cc((3, 0, 3)) + cc((1, 2, 3)),
       'l4': lambda cc: cc((3, 1, 2)) + cc((1, 3, 2)) - cst(12) * hs2 * cc((3, 0, 3))}
for ln, lam in LAM.items():
    chk('(A) %s kills all six family columns at g = 0 (G, SH, SB, K, X0, K0), identically' % ln,
        all(lam(c[k]).is_zero() for k in cols))
B2 = sp.Matrix(len(C2), len(cols), lambda i, j: S(c[list(cols)[j]](C2[i])))
mnr = sp.factor(B2.extract([C2.index((3, 1, 2)), C2.index((3, 0, 3))],
                           [list(cols).index('K'), list(cols).index('X0')]).det())
chk('(A) the six z^>=2 rows: rank %d over Q(h, s, jet); minor (rows 312, 303; columns K, X0) = %s'
    % (B2.rank(), mnr), B2.rank() == 2 and mnr.free_symbols <= {hS, sS} and mnr != 0)
chk('(A) K0 (the new direction) has no entry on the z^>=2 rows in this completion', all(c['K0'](m).is_zero() for m in C2))
dep = sorted({k for k in cols for m in ZT for e in c[k](m).to_dict() if any(e[VARS.index('c%d' % i)] for i in range(5))})
chk('(A) no z-type entry depends on the 4-jet (c0..c4): columns depending on it: %s' % dep, not dep)

# ------------------------------------------------------------------ (x) extras
cf = G['cf']; cu = G['cu']
q_ = cst(2) * cu[2].get((2, 0, 0), ZERO)
uy_x2, ux_xy, chi_x2y = cu[1].get((2, 0, 0), ZERO), cu[0].get((1, 1, 0), ZERO), cf.get((2, 1, 0), ZERO)
Om0 = (cst(-13440) * h * uy_x2 - cst(20160) * h * ux_xy + cst(53760) * s * chi_x2y
       + q_ * (cst(134400) * h * h + cst(134400) * h * s - cst(107520) * s * s)
       + cst(967680) * h ** 3 * s + cst(322560) * h * h * s * s - cst(967680) * h * s ** 3 - cst(40320) * h * s)


def l5x(cc):      # 2240 h s l5 = 2240 h s l5o - Omega [x^3 z^3]
    l5o = cc((3, 2, 1)) + cst(2) * cc((1, 4, 1)) - cst(2) * hs2 * (cc((3, 1, 2)) - cc((1, 3, 2)))
    return cst(2240) * h * s * l5o - Om0 * cc((3, 0, 3))


print('(x) q = 2[x^2]u_z at g = 0: %s' % q_)
print('(x) K0 on [x^5 z]: %s' % c['K0']((5, 0, 1)))
print('(x) 2240 h s l5 on the six columns: %s' % {k: str(l5x(c[k])) for k in cols})
B9 = sp.Matrix(len(ZT), len(cols), lambda i, j: S(c[list(cols)[j]](ZT[i])))
print('(x) rank of the nine z-type rows over the six columns (generic): %d (4 means: with the three z-free rows of '
      'level 9, rank A = 7 and the left kernel of A has dimension 5)' % B9.rank())
a0, a2, a3 = (SY[VARS.index(n)] for n in ('a0', 'a2', 'a3'))
k6e = 3 * a0 - a2 + 2 * (hS - sS) * a3 + hS ** 2 * (hS - sS)      # M94's kappa_6 / (-120), with e3_i -> a_i
mk6 = sp.factor(B9.extract([ZT.index(m) for m in ((5, 0, 1), (3, 1, 2), (3, 0, 3), (1, 4, 1))],
                           [list(cols).index(k) for k in ('K0', 'K', 'X0', 'G')]).det())
print('(x) K0 on [x^5 z] = 1176 (3 a0 - a2 + 2 (h - s) a3 + h^2 (h - s)): %s (the form of kappa_6 = -120 (3 e3_0 - e3_2 + '
      '2 (h - s) e3_3 + h^2 (h - s)), 68342c39)' % sp.expand(S(c['K0']((5, 0, 1))) - 1176 * k6e).is_zero)
print('(x) 4 x 4 minor (rows 501, 312, 303, 141; columns K0, K, X0, G) = %s; divided by that form: %s' % (
    mk6, sp.factor(mk6 / k6e)))
print('\nALL CHECKS PASS' if allok else '\nSOME CHECK FAILED', '(%.1fs)' % (time.time() - t0))
sys.exit(0 if allok else 3)
