"""M71 prior-art first test: an independent Cartesian check of the five polynomials (L13) that Lemma F reads.

Written for M71 (2026-11-22); shares no code with swarm/M25/linesys.py, tower.py, realvars.py or M31's qexp.

What is tested.  M27's Lemma F (swarm/M27/theorem.md Sec. 2) reads R1, T11_re, T11_im, D11_re, D11_im from
swarm/M25/runs/stage6_real.pkl (made by swarm/M25/t13_stage6.py from linesys.py).  They are claimed to be
  R1  = Im(E1) / (stripped factor),   E1 := D_{1,0} + (lambda + lambdabar) Th_{1,0}   (free of gamma_5; Re E1 = 0),
  T11 = (Delta Th)_{1,0},  D11 = (Delta D)_{1,0}  after gamma_5, gamma_5' are eliminated with Th_{1,0} = 0 and its
        x-derivative, written in the real line functions (k, h, a, g) of M25 Lemma 3, factors stripped,
where Th = i T, T = det(grad F, grad G, grad H), D = grad W . (grad F x grad G).  M25's only Cartesian validation
(t2_validate.py, run with NT = 1) compared normal degree <= 1; T11, D11 come from normal degree 3.

How.  chi = Re sum_{m odd <= 7} sum_j a_{m,j} |w|^(2j) c_m^(2j)(x) w^m with random polynomial c_m of degree 7 - m
(exactly harmonic, checked), c_1(0) = 1 (gauge factor 1 at the base point x = 0, which is a general point of the line:
a(0) != 0).  T, D are computed in (x, y, z) to total degree 3 (python-flint fmpq_mpoly, exact over Q).  The line
functions are computed from their geometric definitions (M25 Lemma 3 conventions, e_perp = e_x x e_par):
  k = (B0.B0')/b^2,  h = (B_z B_y' - B_y B_z')/b^2,  a = B_z u_y - B_y u_z (u = N/W on the line),  g = W/(2 k b^6),
as power series in x, and their jets at 0 are inserted into the stored polynomials.

Tests (per random seed):
  R1:  Re E1 = 0;  E1 does not change when c_5 changes;  along a stage-5 direction (t = [x^2] c_3) E1 and the stored
       R1 are affine in t and vanish at the same t (equivalently: their ratio is the same at two values of t).
  T11, D11: c_5(0), c_5'(0) solved so that T_{1,0} and its x-derivative vanish at 0 (Th_{1,0} = 0 to first order);
       then along stage-6 directions (t = [x^3] c_3, real or imaginary) Q_T := phi_T * i (Delta T)_{1,0} and
       Q_D := phi_D * (Delta D)_{1,0} (phi = aT^pa conj(aT)^pb with aT = -120 V00, V00 = 2 F_x (G_y + i G_z)/2 from
       the Cartesian G; pa, pb from the degrees given on the command line) must have Re, Im proportional to the stored
       T11_re, T11_im (D11_re, D11_im) with t-independent ratios.
  Negative control: the same tests with one coefficient of the stored T11_re changed must fail.
Usage: python swarm/M71/prior/cart_L13.py SEED [pa pb qa qb]
"""
import sys, time, pickle, random, hashlib
from fractions import Fraction as Fr
from math import factorial, comb
from flint import fmpq_mpoly_ctx, Ordering, fmpq

t_start = time.time()
SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 1
PA, PB, QA, QB = (int(v) for v in sys.argv[2:6]) if len(sys.argv) >= 6 else (2, 2, 2, 2)
CTX = fmpq_mpoly_ctx.get(['x', 'y', 'z'], Ordering.degrevlex)
X, Y, Z = CTX.gens()
ONE = CTX.from_dict({(0, 0, 0): 1})
ZERO = CTX.from_dict({})

PKL = 'swarm/M25/runs/stage6_real.pkl'
raw = open(PKL, 'rb').read()
print('stage6_real.pkl sha256', hashlib.sha256(raw).hexdigest())
stored = pickle.loads(raw)
RNAMES = stored['names']
RCTX = fmpq_mpoly_ctx.get(RNAMES, Ordering.degrevlex)
POLYS = {k: RCTX.from_dict(v) for k, v in stored['polys'].items()}


# ---------------------------------------------------------------- truncated polynomial algebra in (x, y, z)
def trunc(f, d):
    return CTX.from_dict({m: c for m, c in f.to_dict().items() if sum(m) <= d})


def mul(f, g, d):
    return trunc(f * g, d)


def grad(f):
    return [f.derivative(i) for i in range(3)]


def dot(u, v, d):
    return trunc(sum((a * b for a, b in zip(u, v)), ZERO), d)


def cross(u, v, d):
    return [trunc(u[1] * v[2] - u[2] * v[1], d), trunc(u[2] * v[0] - u[0] * v[2], d),
            trunc(u[0] * v[1] - u[1] * v[0], d)]


def lap(f):
    return f.derivative(0).derivative(0) + f.derivative(1).derivative(1) + f.derivative(2).derivative(2)


# ---------------------------------------------------------------- complex helpers (pairs of Fractions)
def cmul(p, q):
    return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])


def cpow(p, n):
    r = (Fr(1), Fr(0))
    for _ in range(n):
        r = cmul(r, p)
    return r


def a_coef(m, j):
    return Fr((-1) ** j * factorial(m), 4 ** j * factorial(j) * factorial(j + m))


def re_im_wpow(m):
    """Re, Im of (y + i z)^m as polynomials"""
    re, im = ZERO, ZERO
    for r in range(m + 1):
        c = comb(m, r)
        term = c * Y ** (m - r) * Z ** r     # (i z)^r = i^r z^r
        k = r % 4
        if k == 0:
            re += term
        elif k == 1:
            im += term
        elif k == 2:
            re -= term
        else:
            im -= term
    return re, im


def build_chi(cs):
    """cs: m -> list of complex coefficients (re, im) of c_m(x) = sum_i c_i x^i"""
    chi = ZERO
    rho2 = Y ** 2 + Z ** 2
    for m, coeffs in cs.items():
        wr, wi = re_im_wpow(m)
        deg = len(coeffs) - 1
        for j in range(0, deg // 2 + 1):
            # (2j)-th derivative of c_m
            dr = ZERO
            di = ZERO
            for i in range(2 * j, deg + 1):
                f = Fr(factorial(i), factorial(i - 2 * j))
                cr, ci = coeffs[i]
                dr += Q(cr * f) * X ** (i - 2 * j)
                di += Q(ci * f) * X ** (i - 2 * j)
            a = a_coef(m, j)
            chi += Q(a) * rho2 ** j * (dr * wr - di * wi)
    return chi


def cartesian(cs):
    chi = build_chi(cs)
    assert trunc(lap(chi), 10).is_zero(), 'chi not harmonic'
    B = grad(chi)                                   # degree 6
    F = dot(B, B, 6)
    gF = grad(F)
    G = dot(B, gF, 5)
    gG = grad(G)
    H = dot(B, gG, 4)
    gH = grad(H)
    N = cross(gF, gG, 4)
    W = dot(N, B, 4)
    gW = grad(W)
    T = dot(N, gH, 3)
    D = dot(N, gW, 3)
    return dict(chi=chi, B=B, F=F, G=G, N=N, W=W, T=T, D=D)


def Q(v):
    v = Fr(v)
    return fmpq(v.numerator, v.denominator)


def _coef(f, m):
    c = f.to_dict().get(m, 0)
    return Fr(int(c.numerator), int(c.denominator)) if c != 0 else Fr(0)


def comp10(f, xpow=0):
    """[x^xpow] of the w^1 coefficient of f: for f = alpha y + beta z (at x^xpow): (alpha - i beta)/2"""
    al = _coef(f, (xpow, 1, 0))
    be = _coef(f, (xpow, 0, 1))
    return (al / 2, -be / 2)


# ---------------------------------------------------------------- power series in x (lists of Fractions)
NS = 6


def ser_line(f):
    """f(x, 0, 0) as a list of Fractions, length NS"""
    return [_coef(f, (i, 0, 0)) for i in range(NS)]


def smul(a, b):
    return [sum(a[i] * b[n - i] for i in range(n + 1)) for n in range(NS)]


def sinv(a):
    assert a[0] != 0
    r = [Fr(0)] * NS
    r[0] = 1 / a[0]
    for n in range(1, NS):
        r[n] = -sum(a[i] * r[n - i] for i in range(1, n + 1)) / a[0]
    return r


def sder(a):
    return [a[i + 1] * (i + 1) for i in range(NS - 1)] + [Fr(0)]


def sadd(*args):
    return [sum(v) for v in zip(*args)]


def sscal(c, a):
    return [c * v for v in a]


def line_jets(C):
    By, Bz = ser_line(C['B'][1]), ser_line(C['B'][2])
    Bx = ser_line(C['B'][0])
    assert all(v == 0 for v in Bx), 'B not perpendicular to the line'
    b2 = sadd(smul(By, By), smul(Bz, Bz))
    ib2 = sinv(b2)
    k = smul(sadd(smul(By, sder(By)), smul(Bz, sder(Bz))), ib2)
    h = smul(sadd(smul(Bz, sder(By)), sscal(-1, smul(By, sder(Bz)))), ib2)
    Wl = ser_line(C['W'])
    iW = sinv(Wl)
    uy, uz = smul(ser_line(C['N'][1]), iW), smul(ser_line(C['N'][2]), iW)
    ux = smul(ser_line(C['N'][0]), iW)
    assert all(v == 0 for v in ux), 'u not perpendicular to the line'
    a = sadd(smul(Bz, uy), sscal(-1, smul(By, uz)))
    b6 = smul(b2, smul(b2, b2))
    g = smul(Wl, sinv(sscal(2, smul(k, b6))))
    jets = {}
    for nm, s in (('k', k), ('h', h), ('a', a), ('g', g)):
        for j in range(5):
            jets['%s%d' % (nm, j)] = s[j] * factorial(j)
    return jets


def ev_stored(name, jets, poly=None):
    P = POLYS[name] if poly is None else poly
    vals = [Q(jets[n]) if n != 'I' else fmpq(0) for n in RNAMES]
    assert P.degrees()[RNAMES.index('I')] == 0
    v = P(*vals)
    return Fr(int(v.numerator), int(v.denominator))


# ---------------------------------------------------------------- data
rng = random.Random(SEED)


def rq():
    return Fr(rng.randint(-9, 9), rng.randint(1, 7))


def rc():
    return (rq(), rq())


def base_data():
    cs = {1: [(Fr(1), Fr(0))] + [rc() for _ in range(6)],   # c_1(0) = 1
          3: [rc() for _ in range(5)],
          5: [rc() for _ in range(3)],
          7: [rc()]}
    return cs


def with_change(cs, m, i, delta):
    c2 = {mm: list(v) for mm, v in cs.items()}
    old = c2[m][i]
    c2[m][i] = (old[0] + delta[0], old[1] + delta[1])
    return c2


def solve_lin(A, b):
    n = len(b)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def kill_T10(cs):
    """choose c_5(0), c_5'(0) so that T_{1,0}(0) = 0 and d/dx T_{1,0}(0) = 0 (T_{1,0} is affine in them)"""
    def vec(c):
        C = cartesian(c)
        t0 = comp10(C['T'], 0)
        t1 = comp10(C['T'], 1)
        return [t0[0], t0[1], t1[0], t1[1]]
    base = vec(cs)
    cols = []
    for (i, d) in ((0, (1, 0)), (0, (0, 1)), (1, (1, 0)), (1, (0, 1))):
        v = vec(with_change(cs, 5, i, (Fr(d[0]), Fr(d[1]))))
        cols.append([v[r] - base[r] for r in range(4)])
    A = [[cols[c][r] for c in range(4)] for r in range(4)]
    sol = solve_lin(A, [-v for v in base])
    c2 = with_change(cs, 5, 0, (sol[0], sol[1]))
    c2 = with_change(c2, 5, 1, (sol[2], sol[3]))
    chk = vec(c2)
    assert all(v == 0 for v in chk), chk
    return c2


def evaluate(cs):
    C = cartesian(cs)
    jets = line_jets(C)
    T10 = comp10(C['T'], 0)
    D10 = comp10(C['D'], 0)
    k0 = jets['k0']
    # E1 = D_{1,0} + (lambda + lambdabar) Th_{1,0},  Th = i T,  lambda + lambdabar = 2 k
    iT10 = (-T10[1], T10[0])
    E1 = (D10[0] + 2 * k0 * iT10[0], D10[1] + 2 * k0 * iT10[1])
    LT = comp10(lap(C['T']), 0)
    LD = comp10(lap(C['D']), 0)
    # V00 = 2 (F_x G_wb - G_x F_wb) at 0; G_x = F_wb = 0 there; G_wb = (G_y + i G_z)/2
    Fx = _coef(C['F'], (1, 0, 0))
    Gy, Gz = _coef(C['G'], (0, 1, 0)), _coef(C['G'], (0, 0, 1))
    V00 = (Fx * Gy, Fx * Gz)
    aT = (-120 * V00[0], -120 * V00[1])
    aTc = (aT[0], -aT[1])
    phiT = cmul(cpow(aT, PA), cpow(aTc, PB))
    phiD = cmul(cpow(aT, QA), cpow(aTc, QB))
    QT = cmul(phiT, (-LT[1], LT[0]))          # phi_T * i (Delta T)_{1,0}
    QD = cmul(phiD, LD)
    st = {n: ev_stored(n, jets) for n in ('R1_im', 'T11_re', 'T11_im', 'D11_re', 'D11_im')}
    return dict(jets=jets, E1=E1, QT=QT, QD=QD, st=st, T10=T10, V00=V00)


def ratio(a, b):
    return None if b == 0 else a / b


ok = True


def report(name, good, info=''):
    global ok
    ok &= bool(good)
    print(('PASS ' if good else 'FAIL ') + name + (' ' + info if info else ''), flush=True)


cs0 = base_data()
print('seed', SEED, 'degrees pa pb qa qb', PA, PB, QA, QB)

# ---- R1 tests (arbitrary data, no elimination needed)
e_a = evaluate(cs0)
j = e_a['jets']
print('base point: k0 %s h0 %s a0 %s g0 %s' % (j['k0'], j['h0'], j['a0'], j['g0']))
assert j['a0'] != 0 and j['g0'] != 0 and j['k0'] != 0
e_b = evaluate(with_change(cs0, 5, 0, (Fr(2, 3), Fr(-5, 7))))
report('R1: Re E1 = 0 (off shell)', e_a['E1'][0] == 0 and e_b['E1'][0] == 0)
report('R1: E1 independent of c_5', e_a['E1'] == e_b['E1'])
e_c = evaluate(with_change(cs0, 3, 2, (Fr(3, 2), Fr(1, 3))))   # stage-5 direction
r_a, r_c = ratio(e_a['E1'][1], e_a['st']['R1_im']), ratio(e_c['E1'][1], e_c['st']['R1_im'])
report('R1: Im E1 / R1_stored independent of a stage-5 jet', r_a is not None and r_a == r_c,
       'ratio %s, g0 = %s, ratio/g0 = %s' % (r_a, j['g0'], r_a / j['g0'] if r_a else None))
e_d = evaluate(with_change(cs0, 3, 2, (Fr(-1, 5), Fr(7, 2))))
report('R1: same ratio along a second stage-5 direction', r_a == ratio(e_d['E1'][1], e_d['st']['R1_im']))

# ---- T11, D11 tests (on Th_{1,0} = 0 to first order)
cs1 = kill_T10(cs0)
print('c_5(0), c_5\'(0) solved (Th_{1,0} = Th_{1,0}\' = 0 at the base point)', round(time.time() - t_start, 1), 's')


def family(delta):
    """stage-6 direction: [x^3] c_3 += delta (re-solving c_5'(0) to keep Th_{1,0}' = 0)"""
    return kill_T10(with_change(cs1, 3, 3, delta))


p0 = evaluate(cs1)
p1 = evaluate(family((Fr(1), Fr(0))))
p2 = evaluate(family((Fr(0), Fr(1))))
p3 = evaluate(family((Fr(-3, 4), Fr(5, 3))))
for nm, Qk, comp in (('T11_re', 'QT', 0), ('T11_im', 'QT', 1), ('D11_re', 'QD', 0), ('D11_im', 'QD', 1)):
    rs = [ratio(p[Qk][comp], p['st'][nm]) for p in (p0, p1, p2, p3)]
    vals = [(p[Qk][comp], p['st'][nm]) for p in (p0, p1, p2, p3)]
    nonconst = len(set(v[1] for v in vals)) > 1
    report('%s: Cartesian / stored independent of the stage-6 jets' % nm,
           None not in rs and len(set(rs)) == 1 and nonconst,
           'ratio %s; stored values vary: %s' % (rs[0], nonconst))

# ---- full-polynomial test: change ALL jets of stage >= 4 at random (keep c_1 to x^2 and c_3(0), hence k0, h0, a0,
#      g0 and the normalisation phase), re-solve c_5(0), c_5'(0); every ratio must stay the same.
def variant():
    c2 = {m: list(v) for m, v in cs0.items()}
    for i in range(3, 7):
        c2[1][i] = rc()
    for i in range(1, 5):
        c2[3][i] = rc()
    c2[5] = [rc() for _ in range(3)]
    c2[7] = [rc()]
    return c2


ref = {nm: ratio(p0[Qk][comp], p0['st'][nm]) for nm, Qk, comp in
       (('T11_re', 'QT', 0), ('T11_im', 'QT', 1), ('D11_re', 'QD', 0), ('D11_im', 'QD', 1))}
ref['R1_im'] = r_a
NV = 6
same = {nm: True for nm in ref}
for _ in range(NV):
    c2 = variant()
    e = evaluate(c2)
    same['R1_im'] &= ratio(e['E1'][1], e['st']['R1_im']) == ref['R1_im'] and e['E1'][0] == 0
    pv = evaluate(kill_T10(c2))
    for nm, Qk, comp in (('T11_re', 'QT', 0), ('T11_im', 'QT', 1), ('D11_re', 'QD', 0), ('D11_im', 'QD', 1)):
        same[nm] &= ratio(pv[Qk][comp], pv['st'][nm]) == ref[nm]
for nm in ref:
    report('%s: ratio unchanged under %d random changes of all jets of stage >= 4' % (nm, NV), same[nm])
k0, g0 = j['k0'], j['g0']
print('normalised ratios (should not depend on the seed): R1: ratio/g0 = %s;  T11: ratio/(k0^2 g0^4) = %s;  '
      'D11: ratio/(k0^3 g0^4) = %s' % (ref['R1_im'] / g0, ref['T11_re'] / (k0 ** 2 * g0 ** 4),
                                       ref['D11_re'] / (k0 ** 3 * g0 ** 4)))

# ---- negative control: one changed coefficient in T11_re
P = POLYS['T11_re']
dd = P.to_dict()
mono = max(dd, key=lambda m: m[RNAMES.index('g3')])          # a monomial containing g3
dd2 = dict(dd)
dd2[mono] = dd2[mono] + 1
Pbad = RCTX.from_dict(dd2)
rs_bad = [ratio(p['QT'][0], ev_stored('T11_re', p['jets'], Pbad)) for p in (p0, p1, p2, p3)]
neg_ok = len(set(rs_bad)) > 1
print(('PASS ' if neg_ok else 'FAIL ') + 'negative control (T11_re with one coefficient + 1 must fail): '
      + ('fails as it should' if neg_ok else 'NOT detected'))
ok &= neg_ok
print('ALL OK' if ok else 'FAILED', 'seed', SEED, round(time.time() - t_start, 1), 's')
