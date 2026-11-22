"""M71 (optional, not used by Theorem 1): M25 Prop. 4 (a) (S1 display, (E1)), Prop. 4 (b), Prop. 5 (a)-(c) as exact
algebra on the CERTIFIED (L13) polynomials (swarm/M71/runs/L13_polys.txt; symb_L13.py). Own code; no M25 code.

Variables: jets k_j, h_j, a_j, g_j, s_j and the Laurent variables ik = 1/k0, ig = 1/g0 (monomials reduced with
k0 ik = g0 ig = 1; total derivative D(ik) = -ik^2 k1, D(ig) = -ig^2 g1). M25's claims are checked up to the
normalisation constants and monomials in k, g that M25's scripts (t14-t16) chose, i.e. as factorisation statements.
  P4a: R1 has no stage-5 jet but a'' (a2), linearly, coefficient +-2 k^2 g; and R1 = c (2 k^2 g s' - S1) with S1 the
       displayed 48-term polynomial and s from (E0) (s' its total derivative), c a constant.
  P4b: S1|_(s=0) = 2k^2 (8kh + g) U_im - 4k^2 (5k^2 + 4h^2 + g a - 4k') U_re, a', a'' from (E0) at s = 0,
       U = -i a'' + 2 i lambda a' + (lambda^2 - lambda')(1 - i a).
  P5:  substitute a'' from R1 = 0, a''' = D(a''), a' from (E0) in terms of s; then
       (a) dT11/dg''' = (factor) s a (1+a^2) (1, -a) up to monomials in k, g; T11 free of k'''', h''''; D11 free of h'''';
           dD11/dk'''' = (factor) (1+a^2) h a (2a, 1 - a^2) up to monomials in k, g;
       (b) CA := (a T11_re + T11_im)/((1+a^2) g) is a polynomial (after clearing k, g), linear in the stage-5 jets
           (k''', h''', g''), dCA/dh''' ~ (1+a^2) h a^2, dCA/dk''' ~ a (1+a^2)(9k^3 a + 8kh^2 a + 2kga^2 + 8k^2 h - 8kk'a
           + 3hga), dCA/dg'' ~ (48 terms) (all up to monomials in k, g and constants);
       (c) (a^2 - 1) D11_re + 2a D11_im is k''''-free and, after g''' is eliminated with T11_re, equals
           s a^2 (1+a^2)^2 g^2 k^4 CA up to a constant and monomials in k, g.
Usage: python swarm/M71/props45.py
"""
import sys, time, hashlib
sys.path.insert(0, 'swarm/M71')
from fractions import Fraction as Fr
from l13io import read_txt
from flint import fmpq_mpoly_ctx, Ordering, fmpq

t0 = time.time()
ALL = []


def report(name, ok, info=''):
    ALL.append(bool(ok))
    print(('PASS ' if ok else 'FAIL ') + name + ((' ' + info) if info else '') + '  [%.1f s]' % (time.time() - t0), flush=True)


NJ = 7
names = []
for b in 'khags':
    names += ['%s%d' % (b, j) for j in range(NJ + 1)]
names += ['ik', 'ig']
CTX = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
G = dict(zip(names, CTX.gens()))
IX = {n: i for i, n in enumerate(names)}
ZERO = CTX.from_dict({})
ONE = CTX.from_dict({tuple([0] * len(names)): 1})
K0, IK, G0, IG = IX['k0'], IX['ik'], IX['g0'], IX['ig']


def v(n):
    return G[n]


def red(f):
    d = {}
    for m, c in f.to_dict().items():
        m = list(m)
        e = min(m[K0], m[IK]); m[K0] -= e; m[IK] -= e
        e = min(m[G0], m[IG]); m[G0] -= e; m[IG] -= e
        m = tuple(m)
        d[m] = d.get(m, 0) + c
    return CTX.from_dict({m: c for m, c in d.items() if c != 0})


NEXT = {}
for b in 'khags':
    for j in range(NJ):
        NEXT[IX['%s%d' % (b, j)]] = G['%s%d' % (b, j + 1)]


def D(f, subst=None):
    """total x-derivative; subst: dict var index -> replacement of the NEXT jet (e.g. a1 -> F1 when differentiating a0)"""
    out = ZERO
    for i, dg in enumerate(f.degrees()):
        if dg == 0:
            continue
        df = f.derivative(i)
        if i == IK:
            out += df * (-v('ik') ** 2 * v('k1'))
        elif i == IG:
            out += df * (-v('ig') ** 2 * v('g1'))
        else:
            nxt = NEXT[i] if subst is None or i not in subst else subst[i]
            out += df * nxt
    return red(out)


def sub(f, var, expr):
    imgs = list(CTX.gens())
    imgs[IX[var]] = expr
    return red(f.compose(*imgs))


def clear(f):
    """multiply by k0^p g0^q to remove ik, ig; returns (polynomial, p, q)"""
    dg = f.degrees()
    p, q = dg[IK], dg[IG]
    return red(f * v('k0') ** p * v('g0') ** q), p, q


TXT = 'swarm/M71/runs/L13_polys.txt'
print(TXT, 'sha256', hashlib.sha256(open(TXT, 'rb').read()).hexdigest())
tn, tp = read_txt(TXT)


def stored(nm):
    d = {}
    for e, q in tp[nm].items():
        m = [0] * len(names)
        for n, ee in zip(tn, e):
            m[IX[n]] = ee
        d[tuple(m)] = fmpq(q.numerator, q.denominator)
    return CTX.from_dict(d)


R1, T11r, T11i, D11r, D11i = (stored(n) for n in ('R1_im', 'T11_re', 'T11_im', 'D11_re', 'D11_im'))
k0, k1, k2, h0, h1, a0, a1, g0, g1, s0 = (v(n) for n in ('k0', 'k1', 'k2', 'h0', 'h1', 'a0', 'a1', 'g0', 'g1', 's0'))

# ------------------------------------------------------------------ P4a
ca2 = R1.derivative(IX['a2'])
st5 = {'k3', 'h3', 'g2'}
used = {n for n, dg in zip(names, R1.degrees()) if dg > 0}
report('P4a: R1 involves no stage-5 jet but a2, and a2 linearly with coefficient %s' % ca2,
       (not (used & st5)) and R1.degrees()[IX['a2']] == 1 and ((ca2 - 2 * k0 ** 2 * g0).is_zero() or (ca2 + 2 * k0 ** 2 * g0).is_zero()))
S1_0 = (-a0 ** 3 * g0 ** 3 - 4 * a0 ** 3 * g0 ** 2 * h0 * k0 - 6 * a0 ** 2 * g0 ** 2 * h0 ** 2 - 4 * a0 ** 2 * g0 ** 2 * k0 ** 2
        + 4 * a0 ** 2 * g0 ** 2 * k1 - 16 * a0 ** 2 * g0 * h0 ** 3 * k0 - 4 * a0 ** 2 * g0 * h0 * k0 ** 3 + 8 * a0 ** 2 * g0 * h0 * k0 * k1
        - a0 * g0 ** 3 - 8 * a0 * g0 * h0 ** 4 + 14 * a0 * g0 * h0 ** 2 * k0 ** 2 + 12 * a0 * g0 * h0 ** 2 * k1 - 6 * a0 * g0 * k0 ** 4
        + 6 * a0 * g0 * k0 ** 2 * k1 - 4 * a0 * g0 * k1 ** 2 + 64 * a0 * h0 ** 3 * k0 ** 3 + 24 * a0 * h0 * k0 ** 5
        - 56 * a0 * h0 * k0 ** 3 * k1 - 2 * g0 ** 2 * h0 ** 2 + 2 * g0 ** 2 * k1 + 8 * g0 * h0 ** 3 * k0 + 24 * g0 * h0 * k0 ** 3
        - 4 * g0 * h0 * k0 * k1 + 16 * h0 ** 4 * k0 ** 2 - 44 * h0 ** 2 * k0 ** 4 + 32 * h0 ** 2 * k0 ** 2 * k1 - 20 * k0 ** 6
        + 36 * k0 ** 4 * k1 - 16 * k0 ** 2 * k1 ** 2)
print('  S1_0 as displayed: %d terms (M25 states no count for S1_0)' % len(S1_0))
S1 = (-4 * k0 ** 2 * s0 * g1 - 4 * g0 * k0 * (a0 * g0 + 4 * a0 * h0 * k0 + 2 * h0 ** 2 - k0 ** 2 - k1) * s0
      - k0 * (1 + a0 ** 2) * (g0 + 8 * h0 * k0) * g1 + 2 * a0 * k0 * (g0 + 8 * h0 * k0) * k2
      + 2 * k0 * (2 * a0 ** 2 * g0 * k0 - 4 * a0 * g0 * h0 - 24 * a0 * h0 ** 2 * k0 + 10 * a0 * k0 ** 3 - 8 * a0 * k0 * k1
                  + g0 * k0 + 8 * h0 * k0 ** 2) * h1 + S1_0)
report('P4a: S1 as displayed has 48 terms', len(S1) == 48, '(%d)' % len(S1))
Q0 = 2 * k1 * a0 + 4 * k0 * h0 - 4 * (k0 ** 2 + h0 ** 2) * a0 - (1 + a0 ** 2) * g0      # 4ks = 2 k a' + Q0
Ns = 2 * k0 * a1 + Q0                                                                  # = 4 k s   (E0)
s_expr = red(Ns * v('ik') * fmpq(1, 4))
sp_expr = D(s_expr)
X = red(2 * k0 ** 2 * g0 * sp_expr - sub(S1, 's0', s_expr))
Xc, p, q = clear(X)
ratio = None
lm = R1.leading_monomial() if hasattr(R1, 'leading_monomial') else None
dR = R1.to_dict()
m0 = next(iter(dR))
dX = Xc.to_dict()
if m0 in dX:
    ratio = dX[m0] / dR[m0]
report('P4a: (E1): 2 k^2 g s\' - S1 (s from (E0)) = c R1 identically', ratio is not None and (Xc - R1 * ratio).is_zero() and p == 0 and q == 0,
       'c = %s' % ratio)
bad = sub(S1, 'k2', ZERO)   # control: drop the k'' term
Xb, _, _ = clear(red(2 * k0 ** 2 * g0 * sp_expr - sub(bad, 's0', s_expr)))
report('P4a negative control (k\'\' term of S1 dropped) detected', ratio is None or not (Xb - R1 * ratio).is_zero())

# ------------------------------------------------------------------ P4b
A1s0 = red(-Q0 * v('ik') * fmpq(1, 2))                    # a' at s = 0
A2s0 = D(A1s0, subst={IX['a0']: A1s0})                    # a'' at s = 0 (s' = 0)
Ure = -2 * h0 * A1s0 + (k0 ** 2 - h0 ** 2 - k1) + a0 * (2 * k0 * h0 - h1)
Uim = -A2s0 + 2 * k0 * A1s0 + (2 * k0 * h0 - h1) - a0 * (k0 ** 2 - h0 ** 2 - k1)
rhs = red(2 * k0 ** 2 * (8 * k0 * h0 + g0) * Uim - 4 * k0 ** 2 * (5 * k0 ** 2 + 4 * h0 ** 2 + g0 * a0 - 4 * k1) * Ure)
lhs = sub(S1, 's0', ZERO)
report('P4b: S1|_(s=0) = 2k^2(8kh+g) U_im - 4k^2(5k^2+4h^2+ga-4k\') U_re, a\', a\'\' from (E0) at s = 0', red(lhs - rhs).is_zero())
rhs_bad = red(2 * k0 ** 2 * (8 * k0 * h0 + g0) * Uim - 4 * k0 ** 2 * (5 * k0 ** 2 + 4 * h0 ** 2 + g0 * a0 - 3 * k1) * Ure)
report('P4b negative control (4k\' -> 3k\') detected', not red(lhs - rhs_bad).is_zero())

# ------------------------------------------------------------------ P5: a'' from R1 = 0, a''' = D(a''), a' from (E0)
R1rest = R1 - ca2 * v('a2')
F2 = red(-R1rest * (v('ik') ** 2 * v('ig')) * fmpq(1, 1) * (1 if (ca2 - 2 * k0 ** 2 * g0).is_zero() else -1) * fmpq(1, 2))
assert red(sub(R1, 'a2', F2)).is_zero()
F3 = D(F2, subst={IX['a1']: F2})                           # d/dx with a'' -> F2
F1 = red((4 * k0 * s0 - Q0) * v('ik') * fmpq(1, 2))        # a' from (E0) in terms of s


def to_phase(f):
    f = sub(f, 'a3', F3)
    f = sub(f, 'a2', F2)
    f = sub(f, 'a1', F1)
    return f


Tr, Ti, Dr, Di = (to_phase(f) for f in (T11r, T11i, D11r, D11i))
for nm, f in (('T11_re', Tr), ('T11_im', Ti), ('D11_re', Dr), ('D11_im', Di)):
    u = [n for n, dg in zip(names, f.degrees()) if dg > 0]
    print('  %s after substitution: %d terms, variables %s' % (nm, len(f), u))
top6 = {'k4', 'h4', 'g3'}
uT = {n for n, dg in zip(names, Tr.degrees()) if dg > 0} | {n for n, dg in zip(names, Ti.degrees()) if dg > 0}
uD = {n for n, dg in zip(names, Dr.degrees()) if dg > 0} | {n for n, dg in zip(names, Di.degrees()) if dg > 0}
report('P5a: T11 contains, of the stage-6 jets, only g\'\'\'; D11 contains k\'\'\'\' and g\'\'\' but not h\'\'\'\'',
       (uT & top6) == {'g3'} and (uD & top6) == {'k4', 'g3'})
dTr, dTi = Tr.derivative(IX['g3']), Ti.derivative(IX['g3'])
report('P5a: dT11_im/dg\'\'\' = -a dT11_re/dg\'\'\'', red(dTi + a0 * dTr).is_zero())
c, p, q = clear(dTr)
fac = c.factor()
print('  dT11_re/dg\'\'\' (times k^%d g^%d) factors: %s' % (p, q, [(str(f_) if len(f_) < 12 else '%d terms' % len(f_), e) for f_, e in fac[1]]))
okf = all(str(f_) in ('s0', 'a0', 'a0^2 + 1', 'k0', 'g0') for f_, e in fac[1]) and {str(f_) for f_, e in fac[1]} >= {'s0', 'a0', 'a0^2 + 1'}
report('P5a: dT11_re/dg\'\'\' = const s a (1 + a^2) x (monomial in k, g)', okf)
dDr, dDi = Dr.derivative(IX['k4']), Di.derivative(IX['k4'])
report('P5a: 2a dD11_im/dk\'\'\'\' = (1 - a^2) dD11_re/dk\'\'\'\'', red(2 * a0 * dDi - (1 - a0 ** 2) * dDr).is_zero())
c, p, q = clear(dDr)
fac = c.factor()
print('  dD11_re/dk\'\'\'\' (times k^%d g^%d) factors: %s' % (p, q, [(str(f_), e) for f_, e in fac[1]]))
okf = {str(f_) for f_, e in fac[1]} <= {'a0', 'h0', 'a0^2 + 1', 'k0', 'g0'} and dict((str(f_), e) for f_, e in fac[1]).get('a0') == 2 \
    and 'h0' in {str(f_) for f_, e in fac[1]} and 'a0^2 + 1' in {str(f_) for f_, e in fac[1]}
report('P5a: dD11_re/dk\'\'\'\' = const (1 + a^2) h a (2a) x (monomial in k, g)', okf)
# (b) CA
num = red(a0 * Tr + Ti)
numc, p, q = clear(num)
fac = numc.factor()
small = [(str(f_), e) for f_, e in fac[1] if len(f_) < 6]
big = [(len(f_), e) for f_, e in fac[1] if len(f_) >= 6]
print('  a T11_re + T11_im (times k^%d g^%d): small factors %s, other factors (terms, exp) %s' % (p, q, small, big))
CA = None
for f_, e in fac[1]:
    if len(f_) >= 6:
        CA = f_
ok_div = ('a0^2 + 1', 1) in small or any(s_ == 'a0^2 + 1' for s_, e in small)
report('P5b: a T11_re + T11_im is divisible by (1 + a^2) (and is free of g\'\'\')', ok_div and num.degrees()[IX['g3']] == 0)
st5b = ['k3', 'h3', 'g2']
lin = CA is not None and all(CA.degrees()[IX[n]] <= 1 for n in st5b) and \
    all(CA.derivative(IX[x]).derivative(IX[y]).is_zero() for x in st5b for y in st5b)
report('P5b: CA (the non-monomial factor, %s terms) is linear in the stage-5 jets k\'\'\', h\'\'\', g\'\'' % (len(CA) if CA is not None else None), lin)
if CA is not None:
    for x, expect in (('h3', None), ('k3', None), ('g2', None)):
        dc = CA.derivative(IX[x])
        fd = dc.factor()
        print('  dCA/d%s factors: %s' % (x, [(str(f_) if len(f_) < 16 else '%d terms' % len(f_), e) for f_, e in fd[1]]))
    fh = {str(f_): e for f_, e in CA.derivative(IX['h3']).factor()[1]}
    report('P5b: dCA/dh\'\'\' = const (1 + a^2) h a^2 x (monomial in k)', set(fh) <= {'a0^2 + 1', 'h0', 'a0', 'k0'} and fh.get('a0') == 2
           and fh.get('h0') == 1 and fh.get('a0^2 + 1') == 1)
    fk = [(f_, e) for f_, e in CA.derivative(IX['k3']).factor()[1]]
    target = 9 * k0 ** 3 * a0 + 8 * k0 * h0 ** 2 * a0 + 2 * k0 * g0 * a0 ** 2 + 8 * k0 ** 2 * h0 - 8 * k0 * k1 * a0 + 3 * h0 * g0 * a0
    hit = any((f_ - target).is_zero() or (f_ + target).is_zero() or (f_ * target.leading_coefficient() - target * f_.leading_coefficient()).is_zero() for f_, e in fk)
    rest_ok = all(str(f_) in ('a0', 'a0^2 + 1', 'k0') or len(f_) == len(target) for f_, e in fk)
    report('P5b: dCA/dk\'\'\' = const a (1 + a^2) (9k^3 a + 8kh^2 a + 2kga^2 + 8k^2 h - 8kk\'a + 3hga) x k^p', hit and rest_ok)
    fg = [(f_, e) for f_, e in CA.derivative(IX['g2']).factor()[1]]
    bigg = [len(f_) for f_, e in fg if len(f_) > 2]
    report('P5b: dCA/dg\'\' = monomial x one factor of 48 terms', bigg == [48], str(bigg))
# (c)
comb = red((a0 ** 2 - 1) * Dr + 2 * a0 * Di)
report('P5c: (a^2 - 1) D11_re + 2a D11_im is free of k\'\'\'\'', comb.degrees()[IX['k4']] == 0)
t1, t0_ = Tr.derivative(IX['g3']), sub(Tr, 'g3', ZERO)
c1, c0 = comb.derivative(IX['g3']), sub(comb, 'g3', ZERO)
elim = red(t1 * c0 - c1 * t0_)
elimc, p, q = clear(elim)
fe = elimc.factor()
smallc = [(str(f_), e) for f_, e in fe[1] if len(f_) < 6]
bigc = [f_ for f_, e in fe[1] if len(f_) >= 6]
print('  t1 c0 - c1 t0 (g\'\'\' eliminated with T11_re; times k^%d g^%d): small factors %s, other factors %s' % (p, q, smallc, [len(f_) for f_ in bigc]))
same = CA is not None and len(bigc) == 1 and ((bigc[0] * CA.leading_coefficient() - CA * bigc[0].leading_coefficient()).is_zero())
report('P5c: after eliminating g\'\'\' with T11_re the combination is a monomial-type factor x CA (no second condition)', same,
       'factor (excluding CA): %s' % smallc)
print('ALL OK' if all(ALL) else 'FAILED', '(%d checks)' % len(ALL), round(time.time() - t0, 1), 's')
