"""M136 referee: an independent derivation of the level-5 W rows along the X-orbit at Fix points.

What is shared with the lane: only M126's level-<=4 field X (X64's export r4_exact.json: Q2, Qb2, ImQQ3; graded,
fa5003f0 / 7f4c1a9f) and the definitions KC1..KC4 (M128). What is not shared: the level-5 rows. Here the W residual
is computed from the definitions by X73's referee engine (swarm/X73/review/indep_engine.py, copied and parametrised
below; it shares no code with X73's export res_L45.json, M132's hz.py or M136's build_l5.py), along the axis whose
Q(s) is the Taylor series of the X-orbit through the Fix point (computed here exactly over Q(i), by my own series
code). Everything is exact over Q(i); the comparison with the lane reduces mod p (i -> I = min sqrt(-1)).

Checks:
 (0) the orbit is a level-<=4 solution in the engine's sense: (H - h)_2 (level 3) and L4_W11 vanish identically in s
     (valid orders), and the L4_H rows vanish at s^0 with h_FFF := their common root (the engine's Xi_4);
 (1) the lane's rows (dump of build_l5.py --top, rows 0..9 of L5_W12 at Fix): row_n == n! * bet^e_n * engine
     row_n mod p, entry by entry (columns mFFF, mFGG, m-free), at random rational Fix points;
 (2) the lane's N_2, N_4 against the engine's Xi_4(s) (up to the units gam^a bet^b and a constant: equal ratios at
     points with the same gam, bet);
 (3) the strata, exactly over Q: at rational points of S_2, S_3, S_4 (KC_1..KC_(j-1) = 0 solved for hF, rho, hFF)
     and of S_5 (Killing, also lGG): coefficient parts of rows 1..j-1 proportional to row 0, the minor of rows 0, j
     nonzero (j <= 4), and on S_5 all augmented rows proportional (consistent); the slope a = g/K has D^k a = 0 for
     k < j and D^j a != 0.
Usage: swarm/sw run M136 swarm/M136/review/indep_rows.py PICKLE65537 [S] [npts] [seed]
"""
import sys, json, math, random, pickle, time
from fractions import Fraction as Fr
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq, nmod_mpoly_ctx
import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
PK = sys.argv[1]
S = int(sys.argv[2]) if len(sys.argv) > 2 else 16
NPTS = int(sys.argv[3]) if len(sys.argv) > 3 else 3
SEED = int(sys.argv[4]) if len(sys.argv) > 4 else 11
NT = 5
t0 = time.time()


class Gq:
    __slots__ = ('re', 'im')

    def __init__(s_, re=0, im=0):
        s_.re, s_.im = Fr(re), Fr(im)

    def __add__(a, b):
        b = b if isinstance(b, Gq) else Gq(b)
        return Gq(a.re + b.re, a.im + b.im)
    __radd__ = __add__

    def __neg__(a):
        return Gq(-a.re, -a.im)

    def __sub__(a, b):
        return a + (-(b if isinstance(b, Gq) else Gq(b)))

    def __rsub__(a, b):
        return (-a) + b

    def __mul__(a, b):
        b = b if isinstance(b, Gq) else Gq(b)
        return Gq(a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re)
    __rmul__ = __mul__

    def conj(a):
        return Gq(a.re, -a.im)

    def inv(a):
        n = a.re * a.re + a.im * a.im
        return Gq(a.re / n, -a.im / n)

    def __truediv__(a, b):
        b = b if isinstance(b, Gq) else Gq(b)
        return a * b.inv()

    def __eq__(a, b):
        b = b if isinstance(b, Gq) else Gq(b)
        return a.re == b.re and a.im == b.im

    def iszero(a):
        return a.re == 0 and a.im == 0

    def __repr__(a):
        return f'({a.re}+{a.im}i)'


I = Gq(0, 1)


# ---------------- complex power series (lists of Gq, length S+1)
def cmul(a, b):
    return [sum((a[i] * b[k - i] for i in range(k + 1)), Gq()) for k in range(S + 1)]


def cinv(a):
    out = []
    a0 = a[0].inv()
    for k in range(S + 1):
        acc = Gq(1 if k == 0 else 0) - sum((out[i] * a[k - i] for i in range(k)), Gq())
        out.append(acc * a0)
    return out


def cconst(c):
    return [c if isinstance(c, Gq) else Gq(c)] + [Gq() for _ in range(S)]


# ---------------- the field X from X64's export, evaluated on series
EXP = json.loads((ROOT / 'swarm/X64/lane/r4_exact.json').read_text())


def eval_terms(terms, atoms, consts):
    """atoms: name -> series; consts: name -> Fraction (constants); I -> i"""
    tot = cconst(0)
    cache = {}
    for num, den, factors in terms:
        c = Gq(Fr(num, den))
        ser = None
        for v, e in factors:
            if v == 'I':
                for _ in range(e):
                    c = c * I
            elif v in consts:
                c = c * (consts[v] ** e)
            else:
                key = (v, e)
                if key not in cache:
                    x = atoms[v]
                    y = x
                    for _ in range(e - 1):
                        y = cmul(y, x)
                    cache[key] = y
                ser = cache[key] if ser is None else cmul(ser, cache[key])
        if c.iszero():
            continue
        if ser is None:
            ser = cconst(1)
        tot = [x + c * y for x, y in zip(tot, ser)]
    return tot


def orbit(x0, consts):
    """Taylor series to order S of the X-orbit through x0 = (K, Kb, g, gb, Q, Qb, Q1, Qb1, J)"""
    names = ('K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J')
    st = [[x] + [Gq() for _ in range(S)] for x in x0]
    hF = consts['hF']
    for k in range(S):
        at = dict(zip(names, st))
        at['u0'] = cinv(at['K0']); at['ub0'] = cinv(at['Kb0'])
        at['q0'] = cinv(at['Q0']); at['qb0'] = cinv(at['Qb0'])
        Q2 = eval_terms(EXP['Q2'], at, consts)
        Qb2 = eval_terms(EXP['Qb2'], at, consts)
        Im3 = eval_terms(EXP['ImQQ3'], at, consts)
        K, Kb, g, gb, Q, Qb, Q1, Qb1, J = st
        mi = (2 * I).inv()
        rhs = [[a - 2 * b for a, b in zip(g, cmul(Kb, Q))], [a - 2 * b for a, b in zip(gb, cmul(K, Qb))],
               [hF * a - 2 * b for a, b in zip(K, cmul(gb, Q))], [hF * a - 2 * b for a, b in zip(Kb, cmul(g, Qb))],
               Q1, Qb1, Q2, Qb2,
               [mi * a - mi * b + c for a, b, c in zip(cmul(Q2, Qb1), cmul(Qb2, Q1), Im3)]]
        for j in range(9):
            st[j][k + 1] = rhs[j][k] / (k + 1)
    return dict(zip(names, st))


def field_at(x0, consts):
    """Q2 and J' at the point (for KC3, KC4)"""
    names = ('K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J')
    at = {n: [x] for n, x in zip(names, x0)}
    global S
    S0, S = S, 0
    at['u0'] = cinv(at['K0']); at['ub0'] = cinv(at['Kb0']); at['q0'] = cinv(at['Q0']); at['qb0'] = cinv(at['Qb0'])
    Q2 = eval_terms(EXP['Q2'], at, consts)[0]
    Qb2 = eval_terms(EXP['Qb2'], at, consts)[0]
    Im3 = eval_terms(EXP['ImQQ3'], at, consts)[0]
    S = S0
    mi = (2 * I).inv()
    Jp = mi * Q2 * x0[7] - mi * Qb2 * x0[6] + Im3
    return Q2, Jp


# ---------------- X73 referee's engine, parametrised (logic unchanged)
ctx = fmpq_mpoly_ctx.get(('s', 'y1', 'y2'))
s_, y1, y2 = ctx.gens()
ONE = ctx.constant(1)


def trunc(p, nt=NT):
    return ctx.from_dict({e: c for e, c in p.terms() if e[0] <= S and e[1] + e[2] <= nt})


def mul(a, b):
    return trunc(a * b)


def spoly(coeffs):
    return ctx.from_dict({(j, 0, 0): fmpq(c.numerator, c.denominator) for j, c in enumerate(coeffs) if c})


def Ds(p):
    return trunc(p.derivative(0))


def D1(p):
    return p.derivative(1)


def D2(p):
    return p.derivative(2)


def degpart(p, d):
    return ctx.from_dict({e: c for e, c in p.terms() if e[1] + e[2] == d})


def harm(n, a, b):
    out = ctx.constant(0)
    for kk in range(n + 1):
        r = [a, b, -a, -b][kk % 4]
        out = out + math.comb(n, kk) * r * y1 ** (n - kk) * y2 ** kk
    return out


def zcoef(p, a, b):
    m = a + b
    out = [Gq() for _ in range(S + 1)]
    for e, c in p.terms():
        si, i, j = int(e[0]), int(e[1]), int(e[2])
        if i + j != m:
            continue
        tot = Fr(0)
        for pp in range(i + 1):
            qq = a - pp
            if qq < 0 or qq > j:
                continue
            tot += math.comb(i, pp) * math.comb(j, qq) * (-1) ** (j - qq)
        if tot == 0:
            continue
        val = Gq(Fr(int(c.p), int(c.q)) * tot / 2 ** m) * ([Gq(1), Gq(0, -1), Gq(-1), Gq(0, 1)][j % 4])
        out[si] = out[si] + val
    return out


_LI = {}


def lap_inverse(m):
    if m in _LI:
        return _LI[m]
    ys1, ys2 = sp.symbols('ys1 ys2')
    basis = [ys1 ** i * ys2 ** (m - i) for i in range(m + 1)]
    cols = []
    for bm in basis:
        e = sp.expand(sp.diff((ys1 ** 2 + ys2 ** 2) * bm, ys1, 2) + sp.diff((ys1 ** 2 + ys2 ** 2) * bm, ys2, 2))
        cols.append([sp.Poly(e, ys1, ys2).coeff_monomial(ys1 ** i * ys2 ** (m - i)) for i in range(m + 1)])
    _LI[m] = sp.Matrix(cols).T.inv()
    return _LI[m]


def particular(R, m):
    Minv = lap_inverse(m)
    vec = [ctx.from_dict({(e[0], 0, 0): c for e, c in R.terms() if e[1] == i and e[2] == m - i}) for i in range(m + 1)]
    out = ctx.constant(0)
    for i in range(m + 1):
        coef = ctx.constant(0)
        for j in range(m + 1):
            mij = Minv[i, j]
            if mij != 0:
                coef = coef + fmpq(int(sp.fraction(mij)[0]), int(sp.fraction(mij)[1])) * vec[j]
        out = out + coef * (y1 ** 2 + y2 ** 2) * y1 ** i * y2 ** (m - i)
    return out


fs, Gs = sp.symbols('f G')
Lsym = {(1, 0): 'omF', (0, 1): 'omG', (2, 0): 'lFF', (1, 1): 'lFG', (0, 2): 'lGG',
        (3, 0): 'mFFF', (2, 1): 'mFFG', (1, 2): 'mFGG', (0, 3): 'mGGG'}
Lser = sum(sp.Symbol(nm) * fs ** a * Gs ** b / (math.factorial(a) * math.factorial(b)) for (a, b), nm in Lsym.items())
Hc = {(1, 0): sp.Symbol('hF'), (2, 0): sp.Symbol('hFF'), (3, 0): sp.Symbol('hFFF'), (4, 0): sp.Symbol('hFFFF'),
      (0, 0): sp.Integer(0)}
for d in range(1, 5):
    hcur = sum(c * fs ** a * Gs ** b / (math.factorial(a) * math.factorial(b)) for (a, b), c in Hc.items())
    rhs_ = sp.expand(Gs * sp.diff(Lser, fs) + hcur * sp.diff(Lser, Gs))
    for b in range(0, d):
        a = d - 1 - b
        coef = sp.Poly(rhs_, fs, Gs).coeff_monomial(fs ** a * Gs ** b)
        Hc[(a, b + 1)] = sp.expand(coef * math.factorial(a) * math.factorial(b))


def sdiv(a, b):
    out = []
    b0inv = b[0].inv()
    for k in range(S + 1):
        acc = a[k] - sum((out[i] * b[k - i] for i in range(k)), Gq())
        out.append(acc * b0inv)
    return out


def engine(q, par):
    """X73 referee's engine with Q(s) = sum q_j s^j given; returns {row: series in s (list of Gq)}"""
    K0, g0 = q['K0'], q['g0']
    qq = q['q']
    K = [K0] + [Gq() for _ in range(S)]
    g = [g0] + [Gq() for _ in range(S)]
    for j in range(S):
        Kc = [x.conj() for x in K]
        gc = [x.conj() for x in g]
        K[j + 1] = (g[j] - 2 * sum((Kc[i] * qq[j - i] for i in range(j + 1)), Gq())) / (j + 1)
        g[j + 1] = (par['hF'] * K[j] - 2 * sum((gc[i] * qq[j - i] for i in range(j + 1)), Gq())) / (j + 1)
    k1 = spoly([x.re for x in K])
    k2 = spoly([x.im for x in K])
    rho = k1 * y1 + k2 * y2
    hh = ONE - rho
    hinv = ONE
    acc = ONE
    for _ in range(NT + 1):
        acc = mul(acc, rho)
        hinv = hinv + acc
    hinv = trunc(hinv)
    hinv2 = mul(hinv, hinv)

    def hlap(chi):
        return trunc(Ds(mul(Ds(chi), hinv)) + D1(mul(hh, D1(chi))) + D2(mul(hh, D2(chi))))

    HNUM = {k: Fr(str(sp.sympify(v).subs({sp.Symbol(n): sp.Rational(str(x)) for n, x in par.items()})))
            for k, v in Hc.items()}
    LNUM = {k: par[nm] for k, nm in Lsym.items()}

    def compose(fpoly, Gpoly, coeffs, maxdeg):
        fp = [ONE]
        Gp = [ONE]
        for _ in range(maxdeg):
            fp.append(mul(fp[-1], fpoly))
            Gp.append(mul(Gp[-1], Gpoly))
        out = ctx.constant(0)
        for (a, b), c in coeffs.items():
            if c == 0 or a + b > maxdeg:
                continue
            cc = c / (math.factorial(a) * math.factorial(b))
            out = out + fmpq(cc.numerator, cc.denominator) * mul(fp[a], Gp[b])
        return trunc(out)

    def fields(chi):
        cs, c1, c2 = Ds(chi), D1(chi), D2(chi)
        F = trunc(mul(mul(cs, cs), hinv2) + mul(c1, c1) + mul(c2, c2))

        def Bf(f):
            return trunc(mul(mul(cs, Ds(f)), hinv2) + mul(c1, D1(f)) + mul(c2, D2(f)))
        G = Bf(F)
        H = Bf(G)
        Fs_, F1, F2 = Ds(F), D1(F), D2(F)
        Gs_, G1, G2 = Ds(G), D1(G), D2(G)
        det = (mul(Fs_, mul(G1, c2) - mul(G2, c1)) - mul(F1, mul(Gs_, c2) - mul(G2, cs))
               + mul(F2, mul(Gs_, c1) - mul(G1, cs)))
        W = mul(hinv, trunc(det))
        return F, G, H, W

    def wprof(F, G, w0):
        f = trunc(F - ONE)
        L = compose(f, G, LNUM, 3)
        tot, Lk, fac = ONE, ONE, 1
        for kk in range(1, NT + 1):
            Lk = mul(Lk, L)
            fac *= kk
            tot = tot + Lk / fac
        return trunc(fmpq(w0.numerator, w0.denominator) * tot)

    qr = spoly([x.re for x in qq])
    qi = spoly([x.im for x in qq])
    chi = s_ + qr * (y1 ** 2 - y2 ** 2) + 2 * qi * y1 * y2
    F, G, H, W = fields(chi)
    W0 = degpart(W, 0)
    w0 = [Fr(int(c.p), int(c.q)) for e, c in W0.terms() if e[0] == 0][0]
    assert (2 * I * (K0 * g0.conj() - K0.conj() * g0)) == Gq(w0)
    for n in (3, 4, 5):
        R = degpart(hlap(chi), n - 2)
        P = particular(-R, n - 2)
        chiP = chi + P
        Z = ctx.constant(0)
        trial = {}
        for nm, (a, b) in (('0', (Z, Z)), ('1', (ONE, Z)), ('i', (Z, ONE))):
            F, G, H, W = fields(chiP + harm(n, a, b))
            E = trunc(W - wprof(F, G, w0))
            trial[nm] = zcoef(E, 0, n - 2)
        alpha = [x - y for x, y in zip(trial['1'], trial['0'])]
        cn = sdiv([-x for x in trial['0']], alpha)
        chi = chiP + harm(n, spoly([x.re for x in cn]), spoly([x.im for x in cn]))
    F, G, H, W = fields(chi)
    EH = trunc(H - compose(trunc(F - ONE), G, HNUM, 4))
    EW = trunc(W - wprof(F, G, w0))
    out = {'K': K, 'g': g}
    out['L4_W11'] = zcoef(EW, 1, 1)
    out['L5_W12'] = zcoef(EW, 1, 2)
    out['L5_W21'] = zcoef(EW, 2, 1)
    for a in range(3):
        out[f'H2_{a}{2 - a}'] = zcoef(EH, a, 2 - a)
    for a in range(4):
        out[f'L4_H{a}{3 - a}'] = zcoef(EH, a, 3 - a)
    return out


# ---------------- driver
rng = random.Random(SEED)


def rq(lo=-9, hi=9):
    while True:
        n = rng.randint(lo, hi)
        if n:
            return Fr(n, rng.randint(1, 4))


CN = ('hF', 'hFF', 'omF', 'lFF', 'lGG')


def setup(gam, bet, rho, cs):
    x0 = [Gq(1), Gq(1), Gq(0, gam), Gq(0, -gam), Gq(0, bet), Gq(0, -bet), Gq(rho), Gq(rho), Gq(0)]
    consts = dict(zip(CN, cs)); consts.update(omG=Fr(0), lFG=Fr(0))
    return x0, consts


def rows_at(gam, bet, rho, cs, hfff=Fr(0), mruns=True):
    """engine rows along the X-orbit through the Fix point: {name: series}, and m-parts of W12, W21"""
    x0, consts = setup(gam, bet, rho, cs)
    orb = orbit(x0, consts)
    # reality of the orbit (independent bars must stay conjugate) and level 2 against the engine's own integration
    for a, b in (('K0', 'Kb0'), ('g0', 'gb0'), ('Q0', 'Qb0'), ('Q1', 'Qb1')):
        assert all(x.conj() == y for x, y in zip(orb[a], orb[b])), 'orbit not real: %s' % a
    assert all(x.im == 0 for x in orb['J'])
    q = {'K0': x0[0], 'g0': x0[2], 'q': orb['Q0']}
    res = {}
    for mk, (m1, m2) in ((('0', (0, 0)), ('mFFF', (1, 0)), ('mFGG', (0, 1))) if mruns else (('0', (0, 0)),)):
        par = dict(consts)
        par.update(hFFF=hfff, hFFFF=Fr(0), mFFF=Fr(m1), mFFG=Fr(0), mFGG=Fr(m2), mGGG=Fr(0))
        res[mk] = engine(q, par)
    assert all(x == y for x, y in zip(res['0']['K'], orb['K0'])) and all(x == y for x, y in zip(res['0']['g'], orb['g0']))
    if not mruns:
        return orb, res, None
    W = {}
    for nm in ('L5_W12', 'L5_W21'):
        base = res['0'][nm]
        W[nm] = {'mFFF': [x - y for x, y in zip(res['mFFF'][nm], base)],
                 'mFGG': [x - y for x, y in zip(res['mFGG'][nm], base)], None: base}
    return orb, res, W


# reductions mod p
dd = pickle.load(open(PK, 'rb'))
p = dd['p']
assert tuple(dd['names']) == ('gam', 'bet', 'rho', 'hF', 'hFF', 'omF', 'lFF', 'lGG')
Imod = int(sp.sqrt_mod(-1, p)); Imod = min(Imod, p - Imod)
nctx = nmod_mpoly_ctx.get(dd['names'], modulus=p)
LROWS = {k: [nctx.from_dict(x) for x in r] for k, r in dd['rows'].items()}
LN = {k: nctx.from_dict(f) for k, f in dd['N'].items()}


def red(x):
    if isinstance(x, Gq):
        return (red(x.re) + Imod * red(x.im)) % p
    return x.numerator % p * pow(x.denominator % p, -1, p) % p


def lane_eval(f, pt):
    return int(f(*[red(v) for v in pt])) % p


log = []


def say(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True)
    log.append(s)


def solve_affine(fun, lo=Fr(0), hi=Fr(1)):
    a, b = fun(lo), fun(hi)
    slope = b - a
    assert not slope.iszero()
    x = (Gq(0) - a) / slope
    assert x.im == 0, 'non-real root %s' % x
    return x.re


def stratum_point(j):
    gam, bet = rq(), rq()
    omF, lFF = rq(), rq()
    hF, rho, hFF, lGG = rq(), rq(), rq(), rq()
    if j >= 2:
        hF = 4 * bet * gam - gam * gam                  # KC1 = 0
    if j >= 3:
        rho = 4 * bet * bet - 2 * bet * gam             # KC2 = 0
    if j >= 4:
        def kc3(h):
            x0, consts = setup(gam, bet, rho, [hF, h, omF, lFF, lGG])
            Q2, _ = field_at(x0, consts)
            return x0[4] * Q2 - x0[6] * x0[6]
        hFF = solve_affine(kc3)
    if j >= 5:
        def kc4(l):
            x0, consts = setup(gam, bet, rho, [hF, hFF, omF, lFF, l])
            return field_at(x0, consts)[1]
        lGG = solve_affine(kc4)
    return gam, bet, rho, [hF, hFF, omF, lFF, lGG]


def kcs(gam, bet, rho, cs):
    x0, consts = setup(gam, bet, rho, cs)
    Q2, Jp = field_at(x0, consts)
    return [Gq(cs[0] + gam * gam - 4 * bet * gam), Gq(rho + 2 * bet * gam - 4 * bet * bet), x0[4] * Q2 - x0[6] * x0[6], Jp]



if '--kc' in sys.argv:
    # the lane's KC1..KC4 (dump 'KC', used by stratum.py to define the strata) against KC computed here from the field
    LKC = [nctx.from_dict(f) for f in dd['KC']]
    say('M136 referee: the lane\'s KC1..KC4 (dump) against KC from the field (r4_exact) at rational points, p = %d' % p)
    okk = True
    for j in (1, 2, 3, 4, 5):
        for trial in range(3):
            gam, bet, rho, cs = stratum_point(j)
            mine = [red(x) for x in kcs(gam, bet, rho, cs)]
            pt = (gam, bet, rho) + tuple(cs)
            lane = [lane_eval(fk, pt) for fk in LKC]
            zl = [x == 0 for x in lane]; zm = [x == 0 for x in mine]
            # ratio lane / mine (a unit: constant times gam^a bet^b) where both are nonzero
            rat = [l_ * pow(m_, -1, p) % p if m_ else None for l_, m_ in zip(lane, mine)]
            say('stratum %d trial %d: zero pattern lane %s, here %s; equal: %s; ratios lane/here %s'
                % (j, trial, zl, zm, zl == zm, rat))
            okk &= zl == zm and zl[:j - 1] == [True] * (j - 1) and (j == 5 or not zl[j - 1])
    # the ratio is a unit: at points with the same gam, bet the ratios agree
    gam, bet = rq(), rq()
    rs = []
    for trial in range(3):
        rho, cs = rq(), [rq() for _ in CN]
        mine = [red(x) for x in kcs(gam, bet, rho, cs)]
        lane = [lane_eval(fk, (gam, bet, rho) + tuple(cs)) for fk in LKC]
        rs.append(tuple(l_ * pow(m_, -1, p) % p for l_, m_ in zip(lane, mine)))
    say('generic points with equal gam, bet: ratios lane/here %s; equal: %s' % (rs, len(set(rs)) == 1))
    okk &= len(set(rs)) == 1
    say('KC CHECK OK' if okk else 'KC CHECK FAILED')
    sys.exit(0 if okk else 1)

say('M136 referee: independent level-5 W rows along X-orbits at Fix (X73 referee engine), S = %d, seed %d, p = %d'
    % (S, SEED, p))

# --- (V) validity of the s-orders: same point at S and S+3
gam, bet, rho = rq(), rq(), rq()
cs = [rq() for _ in CN]
_, Ra, Wa = rows_at(gam, bet, rho, cs)
S_save = S
S = S_save + 3
_, Rb, Wb = rows_at(gam, bet, rho, cs)
S = S_save
nval = 0
while nval <= S and all(Wa['L5_W12'][k][nval] == Wb['L5_W12'][k][nval] for k in Wa['L5_W12']):
    nval += 1
VAL = {}
for nm in Ra['0']:
    v = 0
    while v <= S and Ra['0'][nm][v] == Rb['0'][nm][v]:
        v += 1
    VAL[nm] = v
say('(V) L5_W12 s-coefficients 0..%d agree between S = %d and S = %d (%.0fs); per row (all m = 0): %s'
    % (nval - 1, S, S + 3, time.time() - t0, VAL))
NV = min(nval - 1, max(LROWS))
say('    rows compared: n = 0..%d' % NV)

# --- (0), (1), (2) at random Fix points (two of them share gam, bet: for the unit test of N)
pts = []
for i in range(NPTS):
    if i == 1:
        pts.append((pts[0][0], pts[0][1], rq(), [rq() for _ in CN]))
    else:
        pts.append((rq(), rq(), rq(), [rq() for _ in CN]))
ok_all = True
Nratio = []
for ip, (gam, bet, rho, cs) in enumerate(pts):
    orb, res, W = rows_at(gam, bet, rho, cs)
    r0 = res['0']
    lv3 = all(r0[nm][k].iszero() for nm in ('H2_20', 'H2_11', 'H2_02') for k in range(VAL[nm]))
    w11 = all(r0['L4_W11'][k].iszero() for k in range(VAL['L4_W11']))
    # level-4 H rows: affine in hFFF; common root at s^0 = Xi_4 of the engine
    _, res1, _ = rows_at(gam, bet, rho, cs, hfff=Fr(1), mruns=False)
    nH = min(VAL['L4_H%d%d' % (a, 3 - a)] for a in range(4))
    roots = set()
    xis = {}
    for a in range(4):
        nm = f'L4_H{a}{3 - a}'
        c = [x - y for x, y in zip(res1['0'][nm], r0[nm])]
        dser = r0[nm]
        if c[0].iszero():
            continue
        xi = sdiv([-x for x in dser], c)          # Xi(s) with row = c(s) (hFFF - Xi(s))
        xis[nm] = xi
        roots.add((xi[0].re, xi[0].im))
    same_xi = len(set(tuple((x.re, x.im) for x in v[:nH]) for v in xis.values())) == 1
    say('point %d: gam %s bet %s rho %s consts %s' % (ip, gam, bet, rho, dict(zip(CN, [str(c) for c in cs]))))
    say('  (0) level 3 (H-h)_2 == 0 along the orbit: %s; L4_W11 == 0 along the orbit: %s; the four L4_H rows give one '
        'Xi_4(s) (orders < %d): %s, Xi_4(0) real: %s' % (lv3, w11, nH, same_xi, all(r[1] == 0 for r in roots)))
    ok_all &= lv3 and w11 and same_xi
    xi = next(iter(xis.values()))
    pt = (gam, bet, rho) + tuple(cs)
    # (1) rows
    for nm in ('L5_W12',):
        es = []
        for n in range(NV + 1):
            eng = [W[nm][k][n] * math.factorial(n) for k in ('mFFF', 'mFGG', None)]
            lane = [lane_eval(f, pt) for f in LROWS[n]]
            engm = [red(x) for x in eng]
            found = None
            for e in range(0, 80):
                sc = pow(red(bet), e, p)
                if all(l_ == x * sc % p for l_, x in zip(lane, engm)):
                    found = e
                    break
            es.append(found)
            ok_all &= found is not None
            ok_all &= not all(x == 0 for x in engm)
        say('  (1) lane row_n == n! bet^e_n * engine row_n (all three columns) for n = 0..%d: %s; e_n = %s'
            % (NV, all(e is not None for e in es), es))
    # W21 against W12 (the lane uses W12 only; brief: dependent on Fix)
    w21c = all(W['L5_W21'][k][n] == W['L5_W12'][k][n].conj() for k in ('mFFF', 'mFGG', None) for n in range(nval))
    say('  W21 = conj(W12) entrywise along the orbit (orders < %d): %s' % (nval, w21c))
    # (2) N_2, N_4: D^n Xi at Fix = n! xi_n
    for n in (2, 4):
        if n >= nH:
            continue
        eng = red(xi[n] * math.factorial(n))
        lane = lane_eval(LN[n], pt)
        Nratio.append((ip, n, lane * pow(eng, -1, p) % p if eng else None))
    say('  (2) N_2, N_4 lane/engine ratios: %s (%.0fs)' % ([r for r in Nratio if r[0] == ip], time.time() - t0))
same01 = all(a[2] == b[2] for a in Nratio if a[0] == 0 for b in Nratio if b[0] == 1 and b[1] == a[1])
say('  (2) points 0 and 1 share gam, bet: N ratios equal (lane N = engine N times a unit gam^a bet^b c): %s' % same01)
ok_all &= same01


# --- (3) strata, exactly over Q
# --- (3) strata, exactly over Q
for j in (1, 2, 3, 4, 5):
    for trial in range(2):
        gam, bet, rho, cs = stratum_point(j)
        kc = kcs(gam, bet, rho, cs)
        zero_kc = [x.iszero() for x in kc]
        orb, res, W = rows_at(gam, bet, rho, cs)
        R = [[W['L5_W12'][k][n] for k in ('mFFF', 'mFGG', None)] for n in range(nval)]
        minor = lambda a, b: a[0] * b[1] - a[1] * b[0]
        prop = [minor(R[0], R[n]).iszero() for n in range(1, nval)]
        piv = next((n for n in range(1, nval) if not prop[n - 1]), None)
        # pure conditions E_r on rows proportional to row 0: R_r - lam R_0 has zero coefficient part
        E = []
        for n in range(1, nval):
            if prop[n - 1]:
                lam = R[n][0] / R[0][0] if not R[0][0].iszero() else R[n][1] / R[0][1]
                E.append((R[n][2] - lam * R[0][2]).iszero())
        a = sdiv(orb['g0'], orb['K0'])                  # the slope a = g/K along the orbit
        Da = [(a[k] * math.factorial(k)).iszero() for k in range(1, 6)]
        jj = min(j, 5)
        expect_piv = j if j <= 4 else None
        okp = (piv == expect_piv)
        oka = all(Da[k - 1] for k in range(1, j)) and (j == 5 or not Da[j - 1])
        say('stratum %d trial %d: KC zero %s; coefficient parts of rows 1..%d proportional to row 0: %s; first non-'
            'proportional row (pivot) %s (expected %s): %s; pure conditions E_r == 0 on the proportional rows: %s; '
            'D^k a == 0 at 0 for k = 1..5: %s: %s (%.0fs)' % (
                j, trial, zero_kc, nval - 1, prop, piv, expect_piv, okp, E, Da, oka, time.time() - t0))
        ok_all &= okp and oka and zero_kc[:j - 1] == [True] * (j - 1) and (j == 5 or not zero_kc[j - 1])
        if j == 5:
            ok_all &= all(E)
say('ALL OK' if ok_all else 'SOME CHECK FAILED', '(%.0fs)' % (time.time() - t0))
