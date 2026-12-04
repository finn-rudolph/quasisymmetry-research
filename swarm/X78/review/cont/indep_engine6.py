"""X78 continuation referee: X73 referee's independent near-axis engine (swarm/X73/review/indep_engine.py)
raised to level 6 (transverse degree 6, chi_6 from the pure W_4 coefficient, h to order 5 from (D) with the
quartic n of log w), compared with the nine level-six rows of swarm/X78/scratch/res_L6.json (sha256 c691f0f3...)
and, as a control, with the level-4/5 rows and C3 exactly as in the original.

Usage: SW_CORES=12 SW_MEM_GB=1 swarm/sw run X78 swarm/X78/review/cont/indep_engine6.py [seed] [S] [neg|neg5] [res_L6.json]
(about 30 s per seed, under 1 GB; 'ALL AGREE' and exit 0 on success, exit 1 if a row differs).

Original docstring: an independent near-axis engine for levels 3-5, written from the definitions.

Real Bishop tube coordinates (s, y1, y2): x = gamma(s) + y1 e1 + y2 e2, metric h^2 ds^2 + dy1^2 + dy2^2 with
h = 1 - kappa1 y1 - kappa2 y2, K = kappa1 + i kappa2.  chi = s + chi_2 + ... + chi_5 harmonic, chi_2 = Re(Q conj(zeta)^2),
the harmonic parts of chi_3, chi_4, chi_5 are fixed by the pure coefficient of (W - w(F,G))_{n-2} = 0.
F = |grad chi|^2, G = B(F), H = B(G), W = det(grad F, grad G, B).  Level 2 is imposed by integrating
K' = g - 2 conj(K) Q, g' = hF K - 2 conj(g) Q (g := K' + 2 conj(K) Q).  The Taylor coefficients of h(F, G) are
derived here from (D): h_G = G (log w)_F + h (log w)_G.  Everything is exact over Q (data with rational real and
imaginary parts); the unknown functions of s are Taylor polynomials of degree S (each s-derivative costs one order).

Then the exported rows (swarm/X73/brief/res_L45.json, M132's first referee's export of M126's engine) and X64's C3
are evaluated at the same jets and compared with this engine's coefficients.

Usage: swarm/sw run X73 swarm/X73/review/indep_engine.py [seed] [S] [neg]
"""
import sys, json, random, math, time
from fractions import Fraction as Fr
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq
import sympy as sp

ROOT = Path(__file__).resolve().parents[4]
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
S = int(sys.argv[2]) if len(sys.argv) > 2 else 18
NT = 6
NEG = sys.argv[3] if len(sys.argv) > 3 else ''   # 'neg': perturb h_FFGG (order 4); 'neg5': perturb h_FFGGG (order 5)
L6PATH = Path(sys.argv[4]) if len(sys.argv) > 4 else ROOT / 'swarm/X78/scratch/res_L6.json'
rng = random.Random(seed)
t0 = time.time()


def rq(lo=-9, hi=9):
    while True:
        n = rng.randint(lo, hi)
        if n:
            return Fr(n, rng.randint(1, 5))


# ---------- Gaussian rationals and 1-D complex series in s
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


def smul(a, b, n=None):
    n = S if n is None else n
    return [sum((a[i] * b[k - i] for i in range(k + 1)), Gq()) for k in range(n + 1)]


def sdiv(a, b):
    out = []
    b0inv = b[0].inv()
    for k in range(S + 1):
        acc = a[k] - sum((out[i] * b[k - i] for i in range(k)), Gq())
        out.append(acc * b0inv)
    return out


# ---------- data
par = {n: rq() for n in ('hF', 'hFF', 'hFFF', 'hFFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG',
                         'mFFF', 'mFFG', 'mFGG', 'mGGG', 'hFFFFF', 'nFFFF', 'nFFFG', 'nFFGG', 'nFGGG', 'nGGGG')}
K0 = Gq(rq(), rq())
g0 = Gq(rq(), rq())
q = [Gq(rq(), rq()) for _ in range(S + 1)]          # Q(s) = sum q_j s^j
K = [K0] + [Gq() for _ in range(S)]
g = [g0] + [Gq() for _ in range(S)]
for j in range(S):
    Kc = [x.conj() for x in K]
    gc = [x.conj() for x in g]
    K[j + 1] = (g[j] - 2 * sum((Kc[i] * q[j - i] for i in range(j + 1)), Gq())) / (j + 1)
    g[j + 1] = (par['hF'] * K[j] - 2 * sum((gc[i] * q[j - i] for i in range(j + 1)), Gq())) / (j + 1)

ctx = fmpq_mpoly_ctx.get(('s', 'y1', 'y2'))
s, y1, y2 = ctx.gens()
ONE = ctx.constant(1)


def trunc(p, nt=NT):
    return ctx.from_dict({e: c for e, c in p.terms() if e[0] <= S and e[1] + e[2] <= nt})


def mul(a, b):
    return trunc(a * b)


def spoly(coeffs):           # real series -> mpoly in s
    return ctx.from_dict({(j, 0, 0): fmpq(c.numerator, c.denominator) for j, c in enumerate(coeffs) if c})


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


def Ds(p):
    return trunc(p.derivative(0))


def D1(p):
    return p.derivative(1)


def D2(p):
    return p.derivative(2)


def degpart(p, d):
    return ctx.from_dict({e: c for e, c in p.terms() if e[1] + e[2] == d})


def hlap(chi):               # h * Laplacian(chi)
    return trunc(Ds(mul(Ds(chi), hinv)) + D1(mul(hh, D1(chi))) + D2(mul(hh, D2(chi))))


def harm(n, a, b):           # Re((a + i b) conj(zeta)^n), a, b mpolys in s
    out = ctx.constant(0)
    for kk in range(n + 1):
        r = [a, b, -a, -b][kk % 4]
        out = out + math.comb(n, kk) * r * y1 ** (n - kk) * y2 ** kk
    return out


def zcoef(p, a, b):
    """coefficient of zeta^a conj(zeta)^b of the degree-(a+b) part of the real polynomial p, as a complex series in s"""
    m = a + b
    out = [Gq() for _ in range(S + 1)]
    for e, c in p.terms():
        si, i, j = int(e[0]), int(e[1]), int(e[2])
        if i + j != m:
            continue
        # y1^i y2^j = 2^-m (zeta+zb)^i (-i)^j (zeta - zb)^j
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


# particular solution of Lap_perp P = R (R homogeneous of degree m), P divisible by y1^2+y2^2
def lap_inverse(m):
    ys1, ys2 = sp.symbols('ys1 ys2')
    basis = [ys1 ** i * ys2 ** (m - i) for i in range(m + 1)]
    cols = []
    for bm in basis:
        e = sp.expand(sp.diff((ys1 ** 2 + ys2 ** 2) * bm, ys1, 2) + sp.diff((ys1 ** 2 + ys2 ** 2) * bm, ys2, 2))
        cols.append([sp.Poly(e, ys1, ys2).coeff_monomial(ys1 ** i * ys2 ** (m - i)) for i in range(m + 1)])
    M = sp.Matrix(cols).T
    return M.inv()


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


# ---------- profiles: h's Taylor coefficients from (D)
fs, Gs = sp.symbols('f G')
Lsym = {(1, 0): 'omF', (0, 1): 'omG', (2, 0): 'lFF', (1, 1): 'lFG', (0, 2): 'lGG',
        (3, 0): 'mFFF', (2, 1): 'mFFG', (1, 2): 'mFGG', (0, 3): 'mGGG',
        (4, 0): 'nFFFF', (3, 1): 'nFFFG', (2, 2): 'nFFGG', (1, 3): 'nFGGG', (0, 4): 'nGGGG'}
Lser = sum(sp.Symbol(nm) * fs ** a * Gs ** b / (math.factorial(a) * math.factorial(b)) for (a, b), nm in Lsym.items())
Hc = {(1, 0): sp.Symbol('hF'), (2, 0): sp.Symbol('hFF'), (3, 0): sp.Symbol('hFFF'), (4, 0): sp.Symbol('hFFFF'), (5, 0): sp.Symbol('hFFFFF'),
      (0, 0): sp.Integer(0)}
for d in range(1, 6):
    hcur = sum(c * fs ** a * Gs ** b / (math.factorial(a) * math.factorial(b)) for (a, b), c in Hc.items())
    rhs = sp.expand(Gs * sp.diff(Lser, fs) + hcur * sp.diff(Lser, Gs))
    for b in range(0, d):
        a = d - 1 - b
        coef = sp.Poly(rhs, fs, Gs).coeff_monomial(fs ** a * Gs ** b)
        Hc[(a, b + 1)] = sp.expand(coef * math.factorial(a) * math.factorial(b))
HNUM0 = {k: Fr(str(sp.sympify(v).subs({sp.Symbol(n): sp.Rational(str(x)) for n, x in par.items()})))
        for k, v in Hc.items()}
HNUM = dict(HNUM0)
if NEG == 'neg':
    HNUM[(2, 2)] += 1
elif NEG == 'neg5':
    HNUM[(2, 3)] += 1
LNUM = {k: par[nm] for k, nm in Lsym.items()}


def compose(fpoly, Gpoly, coeffs, maxdeg):
    """sum coeffs[(a,b)] f^a G^b / (a! b!)"""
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
    L = compose(f, G, LNUM, 4)
    tot, Lk, fac = ONE, ONE, 1
    for kk in range(1, NT + 1):
        Lk = mul(Lk, L)
        fac *= kk
        tot = tot + Lk / fac
    return trunc(fmpq(w0.numerator, w0.denominator) * tot)


qr = spoly([x.re for x in q])
qi = spoly([x.im for x in q])
chi = s + qr * (y1 ** 2 - y2 ** 2) + 2 * qi * y1 * y2
# level 0..2 sanity
F, G, H, W = fields(chi)
W0 = degpart(W, 0)
assert all(e[0] == 0 or e[0] > S - 4 for e, c in W0.terms()), 'W on the axis is not constant'
w0 = [Fr(int(c.p), int(c.q)) for e, c in W0.terms() if e[0] == 0][0]
w0_formula = (2 * I * (K0 * g0.conj() - K0.conj() * g0))
assert w0_formula == Gq(w0), (w0_formula, w0)
H1 = degpart(trunc(H - compose(trunc(F - ONE), G, HNUM, 5)), 1)
assert all(e[0] >= S - 2 for e, c in H1.terms()), 'level 2 (H - h)_1 does not vanish'
print('seed', seed, 'S', S, 'w0', w0, '(%.1fs)' % (time.time() - t0), flush=True)

for n in (3, 4, 5, 6):
    R = degpart(hlap(chi), n - 2)
    P = particular(-R, n - 2)
    chiP = chi + P
    assert not [e for e, c in degpart(hlap(chiP), n - 2).terms() if e[0] <= S - 2], 'Laplace solve'
    Z = ctx.constant(0)
    trial = {}
    for nm, (a, b) in (('0', (Z, Z)), ('1', (ONE, Z)), ('i', (Z, ONE))):
        F, G, H, W = fields(chiP + harm(n, a, b))
        E = trunc(W - wprof(F, G, w0))
        trial[nm] = zcoef(E, 0, n - 2)
    alpha = [x - y for x, y in zip(trial['1'], trial['0'])]
    beta = [x - y for x, y in zip(trial['i'], trial['0'])]
    valid = S - 3 * n
    assert all((beta[k] - I * alpha[k]).iszero() for k in range(valid)), 'c_n enters non-holomorphically'
    cn = sdiv([-x for x in trial['0']], alpha)
    chi = chiP + harm(n, spoly([x.re for x in cn]), spoly([x.im for x in cn]))
    print(f'c{n}: coefficient alpha(0) = {alpha[0]}, /(i conj(K)^2) = {alpha[0] / (I * K0.conj() * K0.conj())}'
          f'  (Lemma 4.2: -2 n(n-1) = {-2 * n * (n - 1)})  (%.1fs)' % (time.time() - t0), flush=True)

F, G, H, W = fields(chi)
EH = trunc(H - compose(trunc(F - ONE), G, HNUM, 5))
EW = trunc(W - wprof(F, G, w0))
mine = {}
for (a, b) in ((0, 1), (1, 0), (0, 2), (2, 0), (0, 3), (3, 0)):
    mine[f'Wpure{a}{b}'] = zcoef(EW, a, b)[0]
mine['L4_W11'] = zcoef(EW, 1, 1)[0]
for a in range(3):
    mine[f'H2_{a}{2 - a}'] = zcoef(EH, a, 2 - a)[0]
for a in range(4):
    mine[f'L4_H{a}{3 - a}'] = zcoef(EH, a, 3 - a)[0]
mine['L5_W12'] = zcoef(EW, 1, 2)[0]
mine['L5_W21'] = zcoef(EW, 2, 1)[0]
for a in range(5):
    mine[f'L5_H{a}{4 - a}'] = zcoef(EH, a, 4 - a)[0]
for (a, b) in ((0, 4), (4, 0)):
    mine[f'Wpure{a}{b}'] = zcoef(EW, a, b)[0]
for (a, b) in ((1, 3), (2, 2), (3, 1)):
    mine[f'L6_W{a}{b}'] = zcoef(EW, a, b)[0]
for a in range(6):
    mine[f'L6_H{a}{5 - a}'] = zcoef(EH, a, 5 - a)[0]

# ---------- the exported rows at the same jets
env = dict(par)
env.update(K0=K0, Kb0=K0.conj(), g0=g0, gb0=g0.conj(), u0=K0.inv(), ub0=K0.conj().inv(), I=I)
for j in range(S + 1):
    env[f'Q{j}'] = q[j] * math.factorial(j)
    env[f'Qb{j}'] = q[j].conj() * math.factorial(j)


def evalrow(terms):
    tot = Gq()
    for n_, d_, mono in terms:
        t = Gq(Fr(n_, d_))
        for v, e in mono:
            x = env[v]
            for _ in range(e):
                t = t * x
        tot = tot + t
    return tot


rows = json.loads((ROOT / 'swarm/X73/brief/res_L45.json').read_text())
import hashlib
_b = L6PATH.read_bytes()
print('res_L6.json sha256', hashlib.sha256(_b).hexdigest(), flush=True)
assert hashlib.sha256(_b).hexdigest() == 'c691f0f38bc46a244079fc8483cea46d8eb4d46d28d18ae3a6bc8f06d8993cdc'
rows6 = json.loads(_b)
assert sorted(rows6) == sorted(['L6_W13', 'L6_W22', 'L6_W31'] + [f'L6_H{a}{5 - a}' for a in range(6)]), sorted(rows6)
rows.update(rows6)
src = (ROOT / 'swarm/X64/lane/polys/C3.txt').read_text().replace('^', '**')
C3 = sp.sympify(src, locals={'I': sp.I})
C3num = C3.subs({sp.Symbol(k): (sp.Rational(str(v.re)) + sp.I * sp.Rational(str(v.im))) if isinstance(v, Gq)
                 else sp.Rational(str(v)) for k, v in env.items() if k != 'I'})
C3num = sp.expand(C3num)   # X78 referee: exact already; nsimplify produced surd forms at seed 3
C3g = Gq(Fr(str(sp.re(C3num))), Fr(str(sp.im(C3num))))
ok = True
for k in ('Wpure01', 'Wpure10', 'Wpure02', 'Wpure20', 'Wpure03', 'Wpure30', 'Wpure04', 'Wpure40'):
    print(k, 'zero' if mine[k].iszero() else mine[k])
    ok &= mine[k].iszero()
# level 3: (H - h)_2 = C3 (zeta^2/(2K^2) + zeta zb/|K|^2 + zb^2/(2 Kb^2))
Kb0 = K0.conj()
pred = {'H2_20': C3g / (2 * K0 * K0), 'H2_11': C3g / (K0 * Kb0), 'H2_02': C3g / (2 * Kb0 * Kb0)}
for k, v in pred.items():
    same = (mine[k] == v)
    ok &= same
    print(k, 'X64 C3 agrees' if same else f'DIFFERS mine {mine[k]} C3-pred {v}')
for name in rows:
    theirs = evalrow(rows[name])
    same = (theirs == mine[name])
    ok &= same
    print(name, 'agrees' if same else f'DIFFERS: mine {mine[name]}  export {theirs}', flush=True)
print('ALL AGREE' if ok else 'MISMATCH', '(%.1fs)' % (time.time() - t0))
sys.exit(0 if ok else 1)
