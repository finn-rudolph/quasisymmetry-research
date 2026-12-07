"""M145 referee: an independent engine for C3 and the twelve level-4/5 rows, in REAL Bishop coordinates.

Written from the definitions (statements/N_closed_axis.md and the conventions of swarm/X64/lane/polys/README.md). It
shares no code with M145's checker or with M126/X64/X73, and uses another formulation from the metric on. Differences
from the lane's engine (complex tube operators over Q(i), Laurent in K):
- real fibre coordinates (x, y) and REAL jets: k = (k1, k2), gamma = Dk = k' + M k = (g1, g2),
  M = [[mr, mi], [mi, -mr]] with q_2 = <M xi, xi>/2, derivatives mr_j, mi_j, and rho = 1/(k1^2 + k2^2);
- the metric of x = gamma(s) + x e1 + y e2 with e_j' = -k_j T is a^2 ds^2 + dx^2 + dy^2, a = 1 - k1 x - k2 y;
  Laplacian (1/a)[d_s(f_s/a) + d_x(a f_x) + d_y(a f_y)]; grad f.grad g = f_s g_s/a^2 + f_x g_x + f_y g_y;
  W = det(grad F, grad G, grad chi) = (1/a) * (3x3 Jacobian determinant in (s, x, y));
- level 2 is DERIVED here: with gamma' free, R_1 = 0 iff gamma' = hF k - M gamma; then used as the derivation;
- Laplace: particular solution by an ansatz (x^2+y^2) p and a rational linear solve; multipole Re((a+ib)(x-iy)^n),
  (a, b) solved from the real 2x2 system of the Zb^(n-2) coefficient of S_{n-2};
- h's G-derivatives from (D) by a sympy ansatz (series identity), not by a recursion;
- only at the end: K = k1 + i k2, g = g1 + i g2, Q_j = (mr_j + i mi_j)/2, u ub = rho, Z = x + i y, rows = monomial
  coefficients in Z, Zb (README), Laurent reduction K u = Kb ub = 1; then compared with the files;
- intermediate results in the canonical normal form modulo rho (k1^2 + k2^2) = 1 (flint division by that polynomial,
  lex order with k1 first). Run: 40 s, 341 MB (transcript indep_real.txt; controls indep_real_neg.txt).
Usage: swarm/sw run M145 swarm/M145/review/indep_real.py [--neg hFFGG|Qconj]
  controls: hFFGG (h_FFGG from (D) plus 1), Qconj (convert with Q = (mr - i mi)/2 instead of (mr + i mi)/2)
"""
import sys, time, json, hashlib, math, resource
from fractions import Fraction
from pathlib import Path
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq

T0 = time.time()
ROOT = Path(__file__).resolve().parents[3]
NEG = sys.argv[sys.argv.index('--neg') + 1] if '--neg' in sys.argv else None
FAIL = []


def log(*a):
    print(f'[{time.time() - T0:6.1f}s]', *a, flush=True)


def check(ok, msg):
    log(('ok   ' if ok else 'FAIL ') + msg)
    if not ok:
        FAIL.append(msg)
    return ok


MAXN, NQ = 5, 10
CONSTS = ['hF', 'hFF', 'hFFF', 'hFFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG', 'mFFF', 'mFFG', 'mFGG', 'mGGG']
MULT = ['a3', 'b3', 'a4', 'b4', 'a5', 'b5']
RN = ['k1', 'k2', 'g1', 'g2', 'rho', 'g1d', 'g2d'] + [f'mr{j}' for j in range(NQ)] + [f'mi{j}' for j in range(NQ)] \
    + CONSTS + MULT + ['DA']
rc = fmpq_mpoly_ctx.get(tuple(RN), 'lex')   # lex, k1 first: leading term of rho(k1^2+k2^2)-1 is k1^2 rho
RV = dict(zip(RN, rc.gens()))
RIX = {n: j for j, n in enumerate(RN)}
R0, R1 = rc.constant(0), rc.constant(1)
k1, k2, g1, g2, rho = (RV[n] for n in ('k1', 'k2', 'g1', 'g2', 'rho'))
m0, n0, hF = RV['mr0'], RV['mi0'], RV['hF']
NORMG = rho * k1 ** 2 + rho * k2 ** 2 - 1      # rho = 1/(k1^2 + k2^2); a principal ideal: {NORMG} is a Groebner basis
IK1, IRHO = RIX['k1'], RIX['rho']


def nf(p):
    """canonical normal form modulo rho (k1^2 + k2^2) = 1 (no monomial divisible by k1^2 rho)"""
    dg = p.degrees()
    if dg[IK1] < 2 or dg[IRHO] < 1:
        return p
    r = divmod(p, NORMG)[1]
    return r

# ---------------- derivation along the axis (real jets)
dk1 = g1 - (m0 * k1 + n0 * k2)          # k' = gamma - M k  (definition of gamma = Dk)
dk2 = g2 - (n0 * k1 - m0 * k2)
BASE = {'k1': dk1, 'k2': dk2, 'rho': -2 * rho ** 2 * (k1 * dk1 + k2 * dk2)}
for j in range(NQ - 1):
    BASE[f'mr{j}'] = RV[f'mr{j + 1}']
    BASE[f'mi{j}'] = RV[f'mi{j + 1}']
for mn in MULT + ['g1d', 'g2d']:
    BASE[mn] = RV['DA']                  # marker: derivative of an unsolved quantity
FREEG = dict(BASE, g1=RV['g1d'], g2=RV['g2d'])
L2 = dict(BASE, g1=hF * k1 - (m0 * g1 + n0 * g2), g2=hF * k2 - (n0 * g1 - m0 * g2))   # checked below from R_1 = 0
RULES = None


def D(p):
    out = R0
    for v, r in RULES.items():
        dp = p.derivative(RIX[v])
        if not dp.is_zero():
            out += dp * r
    out = nf(out)
    dg = p.degrees()
    assert dg[RIX[f'mr{NQ - 1}']] == 0 and dg[RIX[f'mi{NQ - 1}']] == 0, 'raise NQ'
    return out


# ---------------- real fibre series {(i, j): coeff of x^i y^j}
def sadd(*As):
    out = {}
    for A in As:
        for k, v in A.items():
            out[k] = out[k] + v if k in out else v
    return {k: v for k, v in out.items() if not v.is_zero()}


def sneg(A):
    return {k: -v for k, v in A.items()}


def ssc(A, c):
    out = {k: nf(v * c) for k, v in A.items()}
    return {k: v for k, v in out.items() if not v.is_zero()}


def smul(A, B, N):
    out = {}
    for (i1, j1), a in A.items():
        for (i2, j2), b in B.items():
            if i1 + i2 + j1 + j2 > N:
                continue
            k = (i1 + i2, j1 + j2)
            out[k] = out[k] + a * b if k in out else a * b
    out = {k: nf(v) for k, v in out.items()}
    return {k: v for k, v in out.items() if not v.is_zero()}


def sdx(A):
    return {(i - 1, j): v * i for (i, j), v in A.items() if i}


def sdy(A):
    return {(i, j - 1): v * j for (i, j), v in A.items() if j}


def sds(A):
    return {k: w for k, w in ((k, D(v)) for k, v in A.items()) if not w.is_zero()}


def spart(A, d):
    return {k: v for k, v in A.items() if sum(k) == d}


def strunc(A, N):
    return {k: v for k, v in A.items() if sum(k) <= N}


def shas(A, *names):
    js = [RIX[n] for n in names]
    return any(e[j] for v in A.values() for e in v.monoms() for j in js)


ONE = {(0, 0): R1}
XK = {(1, 0): k1, (0, 1): k2}            # k1 x + k2 y = <k, xi>
AA = sadd(ONE, sneg(XK))                 # a = 1 - <k, xi>


def inv_a(N):
    out, p = dict(ONE), dict(ONE)
    for _ in range(N):
        p = smul(p, XK, N)
        out = sadd(out, p)
    return out


def jac_det(f, g, h, N, ia):
    """(1/a) * det [[f_s, f_x, f_y], [g_s, g_x, g_y], [h_s, h_x, h_y]] to degree N; h_s supplied with h"""
    fs, fx, fy = f
    gs, gx, gy = g
    hs, hx, hy = h
    t1 = smul(fs, sadd(smul(gx, hy, N), sneg(smul(gy, hx, N))), N)
    t2 = smul(fx, sadd(smul(gs, hy, N), sneg(smul(gy, hs, N))), N)
    t3 = smul(fy, sadd(smul(gs, hx, N), sneg(smul(gx, hs, N))), N)
    return smul(ia, sadd(t1, sneg(t2), t3), N)


class Tube:
    def __init__(s, q, N, needH=True):
        s.q, s.N = q, N
        s.ia = inv_a(N)
        s.ia2 = smul(s.ia, s.ia, N)
        s.chis = sadd(ONE, sds(q))
        s.chix, s.chiy = sdx(q), sdy(q)
        s.F = sadd(smul(smul(s.chis, s.chis, N), s.ia2, N), smul(s.chix, s.chix, N), smul(s.chiy, s.chiy, N))
        s.G = s.bgrad(s.F, N)
        s.H = s.bgrad(s.G, N) if needH else None
        s.W = s.det(s.F, s.G, N - 1)

    def bgrad(s, f, N):
        return sadd(smul(smul(s.chis, s.ia2, N), sds(f), N), smul(s.chix, sdx(f), N), smul(s.chiy, sdy(f), N))

    def det(s, f, g, N):
        return jac_det((sds(f), sdx(f), sdy(f)), (sds(g), sdx(g), sdy(g)), (s.chis, s.chix, s.chiy), N, s.ia)


def laplace(q, N):
    """a * Lap(s + q) = d_s(chi_s / a) + a (q_xx + q_yy) - k1 q_x - k2 q_y, to degree N"""
    chis = sadd(ONE, sds(q))
    t1 = sds(smul(chis, inv_a(N + 1), N))
    lapv = sadd(sdx(sdx(q)), sdy(sdy(q)))
    t2 = smul(AA, lapv, N)
    t3 = sneg(sadd(smul({(0, 0): k1}, sdx(q), N), smul({(0, 0): k2}, sdy(q), N)))
    return strunc(sadd(t1, t2, t3), N)


# ---------------- (D): h's G-derivatives by a series ansatz (sympy)
fS, GS = sp.symbols('f G')
cs = {n: sp.Symbol(n) for n in CONSTS}
Lser = {(1, 0): 'omF', (0, 1): 'omG', (2, 0): 'lFF', (1, 1): 'lFG', (0, 2): 'lGG',
        (3, 0): 'mFFF', (2, 1): 'mFFG', (1, 2): 'mFGG', (0, 3): 'mGGG'}
h_a0 = {1: 'hF', 2: 'hFF', 3: 'hFFF', 4: 'hFFFF'}
unk = {(a, b): sp.Symbol(f'u_{a}_{b}') for b in range(1, 5) for a in range(0, 5 - b)}
Lx = sum(cs[n] * fS ** a * GS ** b / (math.factorial(a) * math.factorial(b)) for (a, b), n in Lser.items())
hx = sum(cs[n] * fS ** a / math.factorial(a) for a, n in h_a0.items()) + \
    sum(u * fS ** a * GS ** b / (math.factorial(a) * math.factorial(b)) for (a, b), u in unk.items())
eq = sp.expand(sp.diff(hx, GS) - GS * sp.diff(Lx, fS) - hx * sp.diff(Lx, GS))
peq = sp.Poly(eq, fS, GS)
eqs = [peq.coeff_monomial(fS ** i * GS ** j) for i in range(4) for j in range(4 - i)]
sol = sp.solve(eqs, list(unk.values()), dict=True)
assert len(sol) == 1
sol = sol[0]
HC = {(a, 0): cs[n] for a, n in h_a0.items()}
for k, u in unk.items():
    HC[k] = sp.expand(sol[u])
if NEG == 'hFFGG':
    HC[(2, 2)] = HC[(2, 2)] + 1
for (a, b) in sorted(HC, key=lambda k: (sum(k), k)):
    if b:
        log(f'(D) h_({a},{b}) =', HC[(a, b)])


def to_r(expr):
    p = sp.Poly(sp.expand(expr), *[cs[n] for n in CONSTS])
    out = R0
    for mon, c in p.terms():
        t = rc.constant(fmpq(int(sp.numer(c)), int(sp.denom(c))))
        for n, e in zip(CONSTS, mon):
            if e:
                t = t * RV[n] ** e
        out += t
    return out


HR = {k: to_r(v) for k, v in HC.items() if v != 0}
LR = {k: RV[v] for k, v in Lser.items()}
HGR = {(a, b - 1): v for (a, b), v in HR.items() if b}
LGR = {(a, b - 1): v for (a, b), v in LR.items() if b}


def compose(f, G, coeffs, N):
    fp, Gp = [ONE], [ONE]
    for _ in range(N):
        fp.append(smul(fp[-1], f, N))
        Gp.append(smul(Gp[-1], G, N))
    out = {}
    for (a, b), c in coeffs.items():
        if a + b <= N:
            out = sadd(out, ssc(smul(fp[a], Gp[b], N), c * fmpq(1, math.factorial(a) * math.factorial(b))))
    return out


def sexp(L, N):
    out, p = dict(ONE), dict(ONE)
    for k in range(1, N + 1):
        p = ssc(smul(p, L, N), fmpq(1, k))
        out = sadd(out, p)
    return out


def profiles(T):
    N = T.N
    f = sadd(T.F, sneg(ONE))
    assert (0, 0) not in f and (0, 0) not in T.G
    T.w0 = T.W.get((0, 0), R0)
    T.hFG = compose(f, T.G, HR, N)
    T.wFG = ssc(sexp(compose(f, T.G, LR, N - 1), N - 1), T.w0)
    T.R = sadd(T.H, sneg(T.hFG)) if T.H is not None else None
    T.S = sadd(T.W, sneg(T.wFG))
    T.hG = compose(f, T.G, HGR, N - 1)
    T.wG = smul(T.wFG, compose(f, T.G, LGR, N - 1), N - 1)
    return T


# ---------------- Z, Zb coefficients of a real homogeneous part: x = (Z+Zb)/2, y = (Z-Zb)/(2i)
Zs, Zbs = sp.symbols('Z Zb')
TAU = {}


def tau(m):
    if m not in TAU:
        tab = {}
        for i in range(m + 1):
            j = m - i
            pe = sp.Poly(sp.expand(((Zs + Zbs) / 2) ** i * ((Zs - Zbs) / (2 * sp.I)) ** j), Zs, Zbs)
            for (a, b), c in pe.terms():
                re, im = sp.re(c), sp.im(c)
                tab[(i, j, a, b)] = (Fraction(int(sp.numer(re)), int(sp.denom(re))),
                                     Fraction(int(sp.numer(im)), int(sp.denom(im))))
        TAU[m] = tab
    return TAU[m]


def zcoef(A, a, b):
    """[Z^a Zb^b] of the degree-(a+b) part of the real series A, as (real part, imaginary part) in the real ring"""
    m = a + b
    re, im = R0, R0
    for (i, j, aa, bb), (tr, ti) in tau(m).items():
        if (aa, bb) != (a, b) or (i, j) not in A:
            continue
        c = A[(i, j)]
        if tr:
            re += c * fmpq(tr.numerator, tr.denominator)
        if ti:
            im += c * fmpq(ti.numerator, ti.denominator)
    return re, im


# ---------------- harmonic parts and the Laplace solve
def harm(n, a, b):
    """Re((a + i b)(x - i y)^n) = a Re(...) - b Im(...)"""
    out = {}
    for kk in range(n + 1):
        c = math.comb(n, kk)
        ph = [1, -1j, -1, 1j][kk % 4]       # (-i)^kk
        if ph.imag == 0:
            out[(n - kk, kk)] = a * int(ph.real * c)
        else:
            out[(n - kk, kk)] = b * int(-ph.imag * c)
    return {k: v for k, v in out.items() if not v.is_zero()}


def lap_solve(rhs, d):
    """the solution q = (x^2+y^2) p of Delta_v q = rhs (rhs homogeneous of degree d), by a rational linear solve"""
    X, Y = sp.symbols('X Y')
    ts = sp.symbols(f't0:{d + 1}')
    p = sum(t * X ** i * Y ** (d - i) for i, t in enumerate(ts))
    qq = sp.expand((X ** 2 + Y ** 2) * p)
    lq = sp.Poly(sp.diff(qq, X, 2) + sp.diff(qq, Y, 2), X, Y)
    M = sp.Matrix([[lq.coeff_monomial(X ** i * Y ** (d - i)).coeff(t) for t in ts] for i in range(d + 1)])
    Mi = M.inv()
    tvals = []
    for r in range(d + 1):
        acc = R0
        for i in range(d + 1):
            c = Mi[r, i]
            if c != 0 and (i, d - i) in rhs:
                acc += rhs[(i, d - i)] * fmpq(int(sp.numer(c)), int(sp.denom(c)))
        tvals.append(acc)
    pser = {(i, d - i): t for i, t in enumerate(tvals) if not t.is_zero()}
    return smul({(2, 0): R1, (0, 2): R1}, pser, d + 2)


# ================= level 2 derived (free gamma')
RULES = FREEG
q2 = harm(2, RV['mr0'] * fmpq(1, 2), RV['mi0'] * fmpq(1, 2))   # Re((mr + i mi)/2 (x - iy)^2) = <M xi, xi>/2
check(q2 == {(2, 0): RV['mr0'] * fmpq(1, 2), (1, 1): RV['mi0'], (0, 2): -RV['mr0'] * fmpq(1, 2)},
      'q_2 = <M xi, xi>/2 = (mr (x^2 - y^2) + 2 mi x y)/2 = Re(Q Zb^2), Q = (mr + i mi)/2')
T = Tube(q2, 1)
check(T.F == {(0, 0): R1, (1, 0): 2 * k1, (0, 1): 2 * k2} and T.G == {(1, 0): 2 * g1, (0, 1): 2 * g2},
      'F = 1 + 2<k, xi>, G = 2<gamma, xi> + O(2), with gamma := k\' + M k')
H1 = spart(T.H, 1)
assert (0, 0) not in T.H
R1x = H1.get((1, 0), R0) - hF * 2 * k1
R1y = H1.get((0, 1), R0) - hF * 2 * k2
check(R1x == 2 * (RV['g1d'] - L2['g1']) and R1y == 2 * (RV['g2d'] - L2['g2']),
      'R_1 = H_1 - h_F F_1 (h(1,0) = 0, h_G(1,0) = 0) = 2<gamma\' + M gamma - h_F k, xi>: level 2 is gamma\' = h_F k - M gamma')
W0 = T.W[(0, 0)]
check(W0 == 4 * (k1 * g2 - k2 * g1), 'W_0 = 4 (k1 g2 - k2 g1) = 4 omega(k, gamma)')
RULES = L2
check(D(W0).is_zero(), 'D W_0 = 0 under level 2')

# ================= build chi degree by degree
q = {2: q2}
free5 = None
for n in range(3, MAXN + 1):
    qs = sadd(*q.values())
    E = laplace(qs, n - 2)
    check(not any(sum(k) < n - 2 for k in E), f'n={n}: Laplace holds below degree {n - 2}')
    Pn = lap_solve(sneg(spart(E, n - 2)), n - 2)
    a_, b_ = RV[f'a{n}'], RV[f'b{n}']
    qn = sadd(Pn, harm(n, a_, b_))
    E2 = laplace(sadd(qs, qn), n - 2)
    check(not E2, f'n={n}: Laplace holds through degree {n - 2} with q_{n} = P_{n} + Re((a+ib)(x-iy)^{n})')
    T = profiles(Tube(sadd(qs, qn), n - 1, needH=(n == MAXN)))
    S = spart(T.S, n - 2)
    re, im = zcoef(S, 0, n - 2)
    al = [[re.derivative(RIX[f'a{n}']), re.derivative(RIX[f'b{n}'])],
          [im.derivative(RIX[f'a{n}']), im.derivative(RIX[f'b{n}'])]]
    A0 = re - al[0][0] * a_ - al[0][1] * b_
    B0 = im - al[1][0] * a_ - al[1][1] * b_
    assert not any(shas({(0, 0): p}, f'a{n}', f'b{n}', 'DA') for p in (A0, B0)), 'pure part not affine in (a, b)'
    det = al[0][0] * al[1][1] - al[0][1] * al[1][0]
    piv = (2 * n * (n - 1)) ** 2
    check(det == piv * (k1 ** 2 + k2 ** 2) ** 2,
          f'n={n}: the Zb^{n - 2} coefficient of S_{n - 2} is affine in c_{n} = a + ib with determinant '
          f'({2 * n * (n - 1)})^2 |K|^4')
    # the complex pivot: coefficient of c_n should be -2n(n-1) i Kb^2, i.e. (al00 + i al10) = -2n(n-1) i (k1 - i k2)^2
    # -2n(n-1) i Kb^2 = -2n(n-1) i (k1^2 - k2^2 - 2 i k1 k2) = -2n(n-1) [2 k1 k2 + i (k1^2 - k2^2)]
    check(al[0][0] == -2 * n * (n - 1) * 2 * k1 * k2 and al[1][0] == -2 * n * (n - 1) * (k1 ** 2 - k2 ** 2),
          f'n={n}: the pivot is -{2 * n * (n - 1)} i Kb^2 (M126 Lemma 4.2)')
    for a in range(1, n - 2):
        mre, mim = zcoef(S, a, n - 2 - a)
        check(not shas({(0, 0): mre, (1, 1): mim}, f'a{n}', f'b{n}', 'DA'), f'n={n}: [Z^{a} Zb^{n - 2 - a}] S_{n - 2} has no c_{n}')
    if n == MAXN:
        free5 = T
    asol = nf(-(al[1][1] * A0 - al[0][1] * B0) * rho ** 2 * fmpq(1, piv))
    bsol = nf(-(-al[1][0] * A0 + al[0][0] * B0) * rho ** 2 * fmpq(1, piv))
    q[n] = sadd(Pn, harm(n, asol, bsol))
    log(f'n={n}: P_{n} {sum(len(v) for v in Pn.values())} terms, a_{n} {len(asol)}, b_{n} {len(bsol)} terms (real form)')

qs = sadd(*q.values())
E = laplace(qs, MAXN - 2)
check(not E, f'Laplace holds through degree {MAXN - 2} for chi = s + q_2 + ... + q_{MAXN}')
T = profiles(Tube(qs, MAXN - 1))
F, G, H, W, R, S = T.F, T.G, T.H, T.W, T.R, T.S
log('real fields (terms):', {nm: sum(len(v) for v in A.values()) for nm, A in
                             (('F', F), ('G', G), ('H', H), ('W', W), ('R', R), ('S', S))})
check(not any(sum(k) < 2 for k in R) and not any(sum(k) < 1 for k in S), 'R_0 = R_1 = 0, S_0 = 0')
for d_, a in ((1, 0), (1, 1), (2, 0), (2, 2)):
    re, im = zcoef(spart(S, d_), a, d_ - a)
    check(re.is_zero() and im.is_zero(), f'pure part [Z^{a} Zb^{d_ - a}] S_{d_} = 0 after the solve')
re3a = zcoef(spart(S, 3), 0, 3)
check(re3a[0].is_zero() and re3a[1].is_zero(), 'W03 = 0 (and W30 by reality) after the quintupole')

# ---------------- transport identity (independent check of the lane's (4)) on this engine's series
for m in range(0, MAXN - 1):
    N = m
    lhs = T.bgrad(S, N)
    rhs1 = smul(T.hG, S, N)
    rhs2 = jac_det((sds(F), sdx(F), sdy(F)), (sds(R), sdx(R), sdy(R)), (T.chis, T.chix, T.chiy), N, T.ia)
    rhs3 = sneg(smul(T.wG, R, N))
    tt = spart(sadd(lhs, sneg(rhs1), sneg(rhs2), sneg(rhs3)), m)
    check(not tt, f'transport identity B.grad S = h_G S + det(grad F, grad R, B) - w_G R at degree {m} (real engine)')

# ---------------- rows in real form
rowsR = {'C3': zcoef(spart(R, 2), 1, 1), 'L4_W11': zcoef(spart(S, 2), 1, 1),
         'L5_W12': zcoef(spart(S, 3), 1, 2), 'L5_W21': zcoef(spart(S, 3), 2, 1)}
for a in range(4):
    rowsR[f'L4_H{a}{3 - a}'] = zcoef(spart(R, 3), a, 3 - a)
for a in range(5):
    rowsR[f'L5_H{a}{4 - a}'] = zcoef(spart(R, 4), a, 4 - a)
check(rowsR['C3'][1].is_zero() and rowsR['L4_W11'][1].is_zero(), '[Z Zb] R_2 and [Z Zb] S_2 are real')
# (17): quintupole
Rf, Sf = free5.R, free5.S
q5free = {'L5_W12': zcoef(spart(Sf, 3), 1, 2), 'L5_W21': zcoef(spart(Sf, 3), 2, 1), 'L5_H22': zcoef(spart(Rf, 4), 2, 2)}
check(all(not shas({(0, 0): v[0], (1, 1): v[1]}, 'a5', 'b5', 'DA') for v in q5free.values()),
      'W12, W21, H22 built with the quintupole free contain neither c_5 nor c_5\'')
dep = {}
for a in range(5):
    v = zcoef(spart(Rf, 4), a, 4 - a)
    dep[f'H{a}{4 - a}'] = [n_ for n_ in ('a5', 'b5', 'DA') if shas({(0, 0): v[0], (1, 1): v[1]}, n_)]
log('c_5 (a5, b5) and c_5\' (DA) in the H rows with q_5 free:', dep)

# ================= conversion to the file variables
CN = ['K', 'Kb', 'u', 'ub', 'g', 'gb'] + [f'Q{j}' for j in range(NQ)] + [f'Qb{j}' for j in range(NQ)] + CONSTS
cc = fmpq_mpoly_ctx.get(tuple(CN))
CV = dict(zip(CN, cc.gens()))
CIX = {n: j for j, n in enumerate(CN)}
C0 = cc.constant(0)
half = fmpq(1, 2)
SUB = {'k1': (CV['K'] + CV['Kb']) * half, 'k2': (CV['K'] - CV['Kb']) * half,       # k2 = -i (K - Kb)/2
       'g1': (CV['g'] + CV['gb']) * half, 'g2': (CV['g'] - CV['gb']) * half,       # g2 = -i (g - gb)/2
       'rho': CV['u'] * CV['ub'], 'g1d': C0, 'g2d': C0, 'DA': C0}
for j in range(NQ):
    SUB[f'mr{j}'] = CV[f'Q{j}'] + CV[f'Qb{j}']                                      # mr = Q + Qb
    SUB[f'mi{j}'] = CV[f'Q{j}'] - CV[f'Qb{j}']                                      # mi = -i (Q - Qb)
    if NEG == 'Qconj':                         # control: the conjugate dictionary Q = (mr - i mi)/2
        SUB[f'mi{j}'] = -SUB[f'mi{j}']
for n_ in CONSTS:
    SUB[n_] = CV[n_]
for n_ in MULT:
    SUB[n_] = C0
IMAG = [RIX[n_] for n_ in ['k2', 'g2'] + [f'mi{j}' for j in range(NQ)]]
SUBL = [SUB[n_] for n_ in RN]


def lnorm(p):
    d = p.to_dict()
    iK, iu, iKb, iub = CIX['K'], CIX['u'], CIX['Kb'], CIX['ub']
    out = {}
    for e, c in d.items():
        e = list(e)
        t = min(e[iK], e[iu]); e[iK] -= t; e[iu] -= t
        t = min(e[iKb], e[iub]); e[iKb] -= t; e[iub] -= t
        e = tuple(e)
        out[e] = out.get(e, 0) + c
    return cc.from_dict({e: c for e, c in out.items() if c != 0})


def conv_real(p):
    """real-ring polynomial -> (re, im) in the complex file variables"""
    assert not shas({(0, 0): p}, *MULT, 'DA', 'g1d', 'g2d')
    parts = [{}, {}, {}, {}]
    for e, c in p.to_dict().items():
        parts[sum(e[j] for j in IMAG) % 4][e] = c
    cp = [rc.from_dict(d).compose(*SUBL, ctx=cc) if d else C0 for d in parts]
    # (-i)^0 = 1, (-i)^1 = -i, (-i)^2 = -1, (-i)^3 = i
    return lnorm(cp[0] - cp[2]), lnorm(cp[3] - cp[1])


def conv(z):
    ar, ai = conv_real(z[0])
    br, bi = conv_real(z[1])
    return lnorm(ar - bi), lnorm(ai + br)          # (ar + i ai) + i (br + i bi)


mine = {k: conv(v) for k, v in rowsR.items()}
cr_, ci_ = mine['C3']
mine['C3'] = (lnorm(cr_ * CV['K'] * CV['Kb']), lnorm(ci_ * CV['K'] * CV['Kb']))     # C3 = K Kb [Z Zb] R_2
log('rows converted to K, Kb, u, ub, g, gb, Q_j, Qb_j')

# ================= the files, read only now
FILES = ('swarm/X64/lane/polys/C3.txt', 'swarm/X73/brief/res_L45.json')
for f_ in FILES:
    log('input', f_, 'sha256', hashlib.sha256((ROOT / f_).read_bytes()).hexdigest())
FMAP = {'K0': 'K', 'Kb0': 'Kb', 'u0': 'u', 'ub0': 'ub', 'g0': 'g', 'gb0': 'gb'}


def fvar(v):
    return CV[FMAP.get(v, v)]


def parse_json_row(terms):
    re, im = C0, C0
    for num, den, mon in terms:
        t, isI = cc.constant(fmpq(num, den)), 0
        for v, e in mon:
            if v == 'I':
                isI += e
            else:
                t = t * fvar(v) ** e
        assert isI in (0, 1)
        if isI:
            im += t
        else:
            re += t
    return lnorm(re), lnorm(im)


def parse_sum(txt):
    """a plain sum of products over Q (C3.txt), parsed with sympy"""
    syms = {v: sp.Symbol(v) for v in ['K0', 'Kb0', 'u0', 'ub0', 'g0', 'gb0'] + CONSTS +
            [f'Q{j}' for j in range(NQ)] + [f'Qb{j}' for j in range(NQ)]}
    ex = sp.expand(sp.sympify(txt, locals=syms))
    gens = sorted(ex.free_symbols, key=str)
    pe = sp.Poly(ex, *gens)
    out = C0
    for mon, c in pe.terms():
        assert c.is_rational
        t = cc.constant(fmpq(int(sp.numer(c)), int(sp.denom(c))))
        for s_, e in zip(gens, mon):
            if e:
                t = t * fvar(str(s_)) ** e
        out += t
    return lnorm(out), C0


files = {'C3': parse_sum((ROOT / FILES[0]).read_text())}
files.update({k: parse_json_row(v) for k, v in json.loads((ROOT / FILES[1]).read_text()).items()})
assert set(files) == set(mine), set(files) ^ set(mine)
for k in ['C3', 'L4_W11', 'L4_H03', 'L4_H12', 'L4_H21', 'L4_H30', 'L5_W12', 'L5_W21',
          'L5_H04', 'L5_H13', 'L5_H22', 'L5_H31', 'L5_H40']:
    dr, di = mine[k][0] - files[k][0], mine[k][1] - files[k][1]
    nt = len(files[k][0].coeffs()) + len(files[k][1].coeffs())
    check(dr.is_zero() and di.is_zero(), f'{k}: real engine = file, difference exactly 0 ({nt} terms in the file; '
          f'diff {len(dr.coeffs()) + len(di.coeffs())})')

# (17) with the files
for k, v in q5free.items():
    cv = conv(v)
    check((cv[0] - files[k][0]).is_zero() and (cv[1] - files[k][1]).is_zero(), f'(17) {k} with c_5 free = file')

# ================= M126 Prop. 7.1 sharpened, on the files: K H12 - 3 Kb H03 + i Q W11 divisible by C3


def clear(p):
    """multiply by K^a Kb^b to remove u, ub; return a polynomial without u, ub"""
    d = p.to_dict()
    au = max((e[CIX['u']] for e in d), default=0)
    aub = max((e[CIX['ub']] for e in d), default=0)
    p2 = lnorm(p * CV['K'] ** au * CV['Kb'] ** aub)
    assert all(e[CIX['u']] == 0 and e[CIX['ub']] == 0 for e in p2.to_dict())
    return p2


H12, H03, W11 = files['L4_H12'], files['L4_H03'], files['L4_W11']
Er = lnorm(CV['K'] * H12[0] - 3 * CV['Kb'] * H03[0] - CV['Q0'] * W11[1])           # i * (i W11i) = -W11i
Ei = lnorm(CV['K'] * H12[1] - 3 * CV['Kb'] * H03[1] + CV['Q0'] * W11[0])
c3 = files['C3'][0]
ok = True
for part in (Er, Ei):
    pc = clear(part)
    qd, rm = divmod(pc, c3)
    ok &= rm.is_zero()
check(ok, 'K H12 - 3 Kb H03 + i Q W11 is divisible by C3 (files; M126 Prop. 7.1 sharpened)')
Er2 = lnorm(CV['K'] * H12[0] - 3 * CV['Kb'] * H03[0])
Ei2 = lnorm(CV['K'] * H12[1] - 3 * CV['Kb'] * H03[1])
qd, rm = divmod(clear(Ei2), c3)
qd2, rm2 = divmod(clear(Er2), c3)
log('control: without the i Q W11 term divisible by C3:', rm.is_zero() and rm2.is_zero())

log('maxrss', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024, 'MB')
log('ALL CHECKS PASS' if not FAIL else f'{len(FAIL)} CHECKS FAIL: ' + '; '.join(FAIL))
sys.exit(0 if not FAIL else 1)
