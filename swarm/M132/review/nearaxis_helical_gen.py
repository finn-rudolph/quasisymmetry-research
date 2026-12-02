"""Referee of M132: an independent derivation of the level-<=4 near-axis conditions on the helical-axis family.

Written from the definitions only (M126 result.md Sec. 1 (S1)-(S2), Sec. 4.1 coordinates; the formulas below were
re-derived by hand by the referee, see REVIEW.md), NOT from M126's code, X64's export r4_exact.json or M132's ansatz
code. No 9-dimensional field X, no J, no Xi_4: the potential chi is built directly and the conditions
H = h(F, G), W = w(F, G) are imposed order by order.

Coordinates: Bishop frame along the axis, x = gamma(s) + y1 e1 + y2 e2, zeta = y1 + i y2, K = kappa1 + i kappa2,
metric h^2 ds^2 + |dzeta|^2, h = 1 - Re(conj(K) zeta).
  grad f . grad k = f_s k_s / h^2 + 2 (f_z k_zb + f_zb k_z)
  h Lap f = d_s(f_s / h) + 4 h f_{z zb} - K f_z - Kb f_zb
  det(grad f1, grad f2, grad f3) = (1/h) d(f1, f2, f3)/d(y1, y2, s),  {f, k} = f_y1 k_y2 - f_y2 k_y1 = 2i (f_zb k_z - f_z k_zb)
chi = s + chi_2 + chi_3 + chi_4, chi_n = P_n + (c_n zb^n + cb_n z^n)/2 (P_n from Laplace, divisible by z zb),
chi_2 = (Q zb^2 + Qb z^2)/2.  F = |grad chi|^2, G = B(F), H = B(G), W = det(grad F, grad G, grad chi).
Level <= 4: H - h(F, G) = O(|zeta|^4), W - w(F, G) = O(|zeta|^3), h, w Taylor polynomials at (F, G) = (1, 0):
  h(1,0) = h_G = 0, h_FG = hF omG, h_GG = omF, h_FFG = hFF omG + 2 hF lFG, h_FGG = lFF + h_FG omG + hF lGG,
  h_GGG = 2 lFG + h_GG omG  (from div B = 0 in the coordinates (chi, F, G): h_G = G d_F log w + h d_G log w),
  log w = log w0 + omF f + omG G + (lFF f^2 + 2 lFG f G + lGG G^2)/2, f = F - 1.
With FREE_H=1 the Taylor coefficients of h are free unknowns instead (to test the relations from div B = 0).

Helical family (complexified; curvature normalised to 1 by the dilation): K = E, Kb = 1/E, E = e^{i w s}.
Every coefficient of zeta^a zb^b in an object of total weight T is E^(b - a + T) times a polynomial in x, where
Q = E^2 (x + i y - i w)/2, Qb = E^-2 (x - i y + i w)/2 and x' = C - x^2, C = hF - y^2 + 2 w y (this is the general
level-2 solution with a helical axis; derivation in REVIEW.md). d/ds of E^m p(x) = E^m (i m w p + (C - x^2) p'(x)).
The sextupole c_3 = E^3 gamma3(x) and octupole c_4 = E^4 gamma4(x) are solved from the zb- and z-coefficients of
W - w at degrees 1 and 2 (placeholders first, explicit afterwards).

Output (json): every x-coefficient (real and imaginary parts, as polynomials in w, y and the constants) of the
remaining conditions: level 3 (H_2), level 4 (W_2 z zb, H_3), plus checks.
Usage: python nearaxis_helical.py OUT.json   [env FREE_H=1]

GENERALISED (nearaxis_helical_gen.py): env LEVEL=4 (default; must reproduce nearaxis_helical.py exactly) or LEVEL=5:
chi to degree 5 (P_5 from Laplace, the quintupole c_5 from the zb^3-coefficient of W - w), H - h to order 4, W - w to
order 3; h's Taylor coefficients to order 4 derived from div B = 0 (by sympy, generically), log w to order 3 with the
new constants mFFF, mFFG, mFGG, mGGG and h's new hFFFF. FREE_H is not supported here.
"""
import json, os, sys, time
from flint import fmpq_mpoly_ctx, fmpq

t0 = time.time()
FREE_H = False
LEVEL = int(os.environ.get('LEVEL', '4'))
assert LEVEL in (4, 5)
BASE = ['x', 'w', 'y', 'hF', 'hFF', 'hFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG']
if LEVEL == 5:
    BASE += ['hFFFF', 'mFFF', 'mFFG', 'mFGG', 'mGGG']
HFREE = ['hG', 'hFG', 'hGG', 'hFFG', 'hFGG', 'hGGG'] if FREE_H else []
PH = []
PHN = ('c3', 'cb3', 'c4', 'cb4') + (('c5', 'cb5') if LEVEL == 5 else ())
for nm in PHN:
    for part in 'ri':
        for d in range(4):
            PH.append('%s%s%d' % (nm, part, d))
VARS = BASE + HFREE + PH
R = fmpq_mpoly_ctx.get(VARS, 'degrevlex')
GEN = dict(zip(VARS, R.gens()))
IDX = {v: k for k, v in enumerate(VARS)}
x, w, y = GEN['x'], GEN['w'], GEN['y']
hF, hFF, hFFF = GEN['hF'], GEN['hFF'], GEN['hFFF']
omF, omG, lFF, lFG, lGG = (GEN[k] for k in ('omF', 'omG', 'lFF', 'lFG', 'lGG'))
ZP = R.constant(0)
ONEP = R.constant(1)
C = hF - y * y + 2 * w * y
XD = C - x * x
NMAX = LEVEL - 1  # truncation degree of derived series (chi itself is built to degree LEVEL)


class Cx:
    __slots__ = ('re', 'im')

    def __init__(self, re, im=None):
        self.re = re
        self.im = ZP if im is None else im

    def __add__(a, b):
        return Cx(a.re + b.re, a.im + b.im)

    def __sub__(a, b):
        return Cx(a.re - b.re, a.im - b.im)

    def __neg__(a):
        return Cx(-a.re, -a.im)

    def __mul__(a, b):
        if isinstance(b, Cx):
            return Cx(a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re)
        return Cx(a.re * b, a.im * b)

    def iszero(a):
        return a.re == 0 and a.im == 0

    def compose(a, subs):
        return Cx(a.re.compose(*subs), a.im.compose(*subs))


CI = Cx(ZP, ONEP)
CONE = Cx(ONEP)


def cnum(r, i=0):
    return Cx(R.constant(fmpq(r)), R.constant(fmpq(i)))


# placeholder derivative chain: c3r0 -> c3r1 -> ...
PHNEXT = {}
for nm in PHN:
    for part in 'ri':
        for d in range(3):
            PHNEXT[IDX['%s%s%d' % (nm, part, d)]] = GEN['%s%s%d' % (nm, part, d + 1)]
PHLAST = [IDX['%s%s3' % (nm, part)] for nm in PHN for part in 'ri']


def dpoly(p):
    """d/ds of a polynomial coefficient (no weight part): x' = C - x^2, placeholders by the chain."""
    r = p.derivative(0) * XD
    for k, nxt in PHNEXT.items():
        dk = p.derivative(k)
        if dk != 0:
            r = r + dk * nxt
    for k in PHLAST:
        if p.derivative(k) != 0:
            raise RuntimeError('placeholder differentiated too often')
    return r


def Dc(c, m):
    """d/ds of E^m c(x):  E^m (i m w c + dc/ds)"""
    return Cx(dpoly(c.re) - m * w * c.im, dpoly(c.im) + m * w * c.re)


class S:
    """sum c_ab zeta^a zb^b, total weight T; c_ab carries the implicit factor E^(b - a + T)."""
    __slots__ = ('d', 'T')

    def __init__(self, d, T):
        self.d = {k: v for k, v in d.items() if not v.iszero()}
        self.T = T

    def __add__(a, b):
        assert a.T == b.T, (a.T, b.T)
        d = dict(a.d)
        for k, v in b.d.items():
            d[k] = d[k] + v if k in d else v
        return S(d, a.T)

    def __neg__(a):
        return S({k: -v for k, v in a.d.items()}, a.T)

    def __sub__(a, b):
        return a + (-b)

    def __mul__(a, b):
        if not isinstance(b, S):
            return S({k: v * b for k, v in a.d.items()}, a.T)
        d = {}
        for (a1, b1), v1 in a.d.items():
            for (a2, b2), v2 in b.d.items():
                k = (a1 + a2, b1 + b2)
                if k[0] + k[1] > NMAX:
                    continue
                t = v1 * v2
                d[k] = d[k] + t if k in d else t
        return S(d, a.T + b.T)

    def trunc(a, n):
        return S({k: v for k, v in a.d.items() if k[0] + k[1] <= n}, a.T)

    def dz(a):
        return S({(i - 1, j): v * fmpq(i) for (i, j), v in a.d.items() if i > 0}, a.T - 1)

    def dzb(a):
        return S({(i, j - 1): v * fmpq(j) for (i, j), v in a.d.items() if j > 0}, a.T + 1)

    def ds(a):
        return S({(i, j): Dc(v, j - i + a.T) for (i, j), v in a.d.items()}, a.T)

    def deg(a, n):
        return {k: v for k, v in a.d.items() if k[0] + k[1] == n}

    def compose(a, subs):
        return S({k: v.compose(subs) for k, v in a.d.items()}, a.T)


def const(c, T=0):
    return S({(0, 0): c}, T)


ONE = const(CONE)
K = const(CONE, 1)       # E
Kb = const(CONE, -1)     # 1/E
Z = S({(1, 0): CONE}, 1)
ZB = S({(0, 1): CONE}, -1)
q = Cx(x * fmpq(1, 2), (y - w) * fmpq(1, 2))       # Q = E^2 q
qb = Cx(x * fmpq(1, 2), (w - y) * fmpq(1, 2))      # Qb = E^-2 qb
half = fmpq(1, 2)
rho = (Kb * Z + K * ZB) * half
h = ONE - rho
hinv = ONE
_rp = ONE
for _k in range(NMAX):
    _rp = _rp * rho
    hinv = hinv + _rp
hinv2 = hinv * hinv


def ph(nm):
    return Cx(GEN[nm + 'r0'], GEN[nm + 'i0'])


def chi_part(n, cn, cbn):
    """(c_n zb^n + cb_n z^n)/2; c_n = E^n cn(x)"""
    d = {}
    if cn is not None:
        d[(0, n)] = cn * half
    if cbn is not None:
        d[(n, 0)] = cbn * half
    return S(d, 0)


def with_trunc(n, f):
    global NMAX
    old = NMAX
    NMAX = n
    try:
        return f()
    finally:
        NMAX = old


def laplace_parts(chi):
    """h Lap chi = d_s(chi_s / h) + 4 h chi_{z zb} - K chi_z - Kb chi_zb (chi = s + chi_rest)"""
    chis = ONE + chi.ds()
    return (chis * hinv).ds() + h * chi.dz().dzb() * fmpq(4) - K * chi.dz() - Kb * chi.dzb()


def solve_P(chi, n):
    """P_n with 4 d_z d_zb P_n = -(degree n-2 part of h Lap chi), chi containing no P_n yet"""
    L = with_trunc(n, lambda: laplace_parts(chi))
    d = {}
    for (i, j), v in L.deg(n - 2).items():
        a, b = i + 1, j + 1
        d[(a, b)] = v * fmpq(-1, 4 * a * b)
    return S(d, 0)


def FGHW(chi):
    chis = ONE + chi.ds()
    chz, chzb = chi.dz(), chi.dzb()
    F = chis * chis * hinv2 + chz * chzb * fmpq(4)

    def B(f):
        return chis * f.ds() * hinv2 + (chz * f.dzb() + chzb * f.dz()) * fmpq(2)

    G = B(F)
    H = B(G)

    def br(f, k):
        return (f.dzb() * k.dz() - f.dz() * k.dzb()) * CI * fmpq(2)

    W = hinv * (F.ds() * br(G, chi) - G.ds() * br(F, chi) + chis * br(F, G))
    return F, G, H, W


def _taylor_from_D(N):
    """h_ij (i + j <= N) from h_G = G d_F(log w) + h d_G(log w), h_00 = h_01 = 0; free: h_i0.  sympy, exact."""
    import sympy as sp
    from math import factorial as fa
    fs, Gs = sp.symbols('f_ G_')
    OMN = {(1, 0): 'omF', (0, 1): 'omG', (2, 0): 'lFF', (1, 1): 'lFG', (0, 2): 'lGG', (3, 0): 'mFFF', (2, 1): 'mFFG',
           (1, 2): 'mFGG', (0, 3): 'mGGG'}
    HN = {(1, 0): 'hF', (2, 0): 'hFF', (3, 0): 'hFFF', (4, 0): 'hFFFF'}
    om = sum(sp.Symbol(OMN[(i, j)]) * fs ** i * Gs ** j / (fa(i) * fa(j)) for (i, j) in OMN if i + j <= N - 1)
    hc = {(0, 0): sp.Integer(0), (0, 1): sp.Integer(0)}
    for (i, j), nm in HN.items():
        if i <= N:
            hc[(i, 0)] = sp.Symbol(nm)
    for tot in range(1, N + 1):
        for j in range(1, tot + 1):
            i = tot - j
            if (i, j) in hc:
                continue
            # coefficient of f^i G^(j-1) of G om_f + h om_G, using h known up to total degree tot - 1
            hpart = sum(c * fs ** a * Gs ** b / (fa(a) * fa(b)) for (a, b), c in hc.items() if a + b <= tot - 1)
            rhs = sp.expand(Gs * sp.diff(om, fs) + hpart * sp.diff(om, Gs))
            cf = sp.Poly(rhs, fs, Gs).coeff_monomial(fs ** i * Gs ** (j - 1))
            hc[(i, j)] = sp.expand(cf * fa(i) * fa(j - 1))
    return hc


def _sp2cx(e):
    import sympy as sp
    e = sp.expand(e)
    if e == 0:
        return Cx(ZP)
    syms = [sp.Symbol(v) for v in BASE]
    P = sp.Poly(e, *syms)
    d = {}
    for m, c in zip(P.monoms(), P.coeffs()):
        full = list(m) + [0] * (len(VARS) - len(BASE))
        d[tuple(full)] = fmpq(int(sp.fraction(c)[0]), int(sp.fraction(c)[1]))
    return Cx(R.from_dict(d))


HTAY = {k: _sp2cx(v) for k, v in _taylor_from_D(NMAX).items()}


def hfun_gen(f, G):
    from math import factorial as fa
    tot = None
    for (i, j), c in HTAY.items():
        if i + j == 0 or c.iszero():
            continue
        t = ONE
        for _ in range(i):
            t = t * f
        for _ in range(j):
            t = t * G
        t = t * c * fmpq(1, fa(i) * fa(j))
        tot = t if tot is None else tot + t
    return tot


def wfun_gen(f, G, w0):
    from math import factorial as fa
    OMN = {(1, 0): 'omF', (0, 1): 'omG', (2, 0): 'lFF', (1, 1): 'lFG', (0, 2): 'lGG', (3, 0): 'mFFF', (2, 1): 'mFFG',
           (1, 2): 'mFGG', (0, 3): 'mGGG'}
    L = None
    for (i, j), nm in OMN.items():
        if i + j > NMAX - 1:
            continue
        t = ONE
        for _ in range(i):
            t = t * f
        for _ in range(j):
            t = t * G
        t = t * Cx(GEN[nm]) * fmpq(1, fa(i) * fa(j))
        L = t if L is None else L + t
    tot, Lk = ONE, ONE
    for k in range(1, NMAX):
        Lk = Lk * L
        tot = tot + Lk * fmpq(1, fa(k))
    return tot * w0


def hfun(f, G, hc):
    t = f * hc['hF'] + G * hc['hG']
    t = t + (f * f * hc['hFF'] + f * G * hc['hFG'] * fmpq(2) + G * G * hc['hGG']) * half
    t = t + (f * f * f * hc['hFFF'] + f * f * G * hc['hFFG'] * fmpq(3) + f * G * G * hc['hFGG'] * fmpq(3)
             + G * G * G * hc['hGGG']) * fmpq(1, 6)
    return t


def wfun(f, G, w0):
    L = f * Cx(omF) + G * Cx(omG) + (f * f * Cx(lFF) + f * G * Cx(lFG) * fmpq(2) + G * G * Cx(lGG)) * half
    return (ONE + L + L * L * half) * w0


if FREE_H:
    HC = {'hF': Cx(hF), 'hFF': Cx(hFF), 'hFFF': Cx(hFFF)}
    for k in HFREE:
        HC[k] = Cx(GEN[k])
else:
    hFG = hF * omG
    hGG = omF
    HC = {'hF': Cx(hF), 'hG': Cx(ZP), 'hFF': Cx(hFF), 'hFG': Cx(hFG), 'hGG': Cx(hGG), 'hFFF': Cx(hFFF),
          'hFFG': Cx(hFF * omG + 2 * hF * lFG), 'hFGG': Cx(lFF + hFG * omG + hF * lGG),
          'hGGG': Cx(2 * lFG + hGG * omG)}


def solve_linear(eq, nm):
    """eq = alpha * ph(nm) + beta (alpha constant in x, no other placeholders) -> explicit value (Cx)"""
    r0, i0 = IDX[nm + 'r0'], IDX[nm + 'i0']
    ar, ai = eq.re.derivative(r0), eq.im.derivative(r0)       # coefficient of the real part variable
    br_, bi_ = eq.re.derivative(i0), eq.im.derivative(i0)     # coefficient of the imaginary part variable
    # eq linear: alpha*(pr + i pi) => d/dpr = alpha, d/dpi = i alpha
    alpha = Cx(ar, ai)
    assert (Cx(br_, bi_) - CI * alpha).iszero(), 'not complex-linear in the placeholder'
    for v in (ar, ai):
        assert v.is_constant(), ('placeholder coefficient not constant', str(v))
    beta = Cx(eq.re.compose(*[ZP if k in (r0, i0) else g for k, g in enumerate(R.gens())]),
              eq.im.compose(*[ZP if k in (r0, i0) else g for k, g in enumerate(R.gens())]))
    check_noph(beta, 'beta of ' + nm)
    # value = -beta / alpha
    a_r = ar.leading_coefficient() if ar != 0 else fmpq(0)
    a_i = ai.leading_coefficient() if ai != 0 else fmpq(0)
    nrm = a_r * a_r + a_i * a_i
    inv = Cx(R.constant(a_r / nrm), R.constant(-a_i / nrm))
    val = -(beta * inv)
    return alpha, val


def subs_list(vals):
    """vals: {placeholder name: Cx explicit (x-function)} -> compose list, including derivatives"""
    subs = list(R.gens())
    for nm, v in vals.items():
        cur = v
        for d in range(4):
            subs[IDX['%sr%d' % (nm, d)]] = cur.re
            subs[IDX['%si%d' % (nm, d)]] = cur.im
            cur = Cx(dpoly(cur.re), dpoly(cur.im))
    return subs


def check_noph(c, where):
    for k in range(len(BASE) + len(HFREE), len(VARS)):
        if c.re.derivative(k) != 0 or c.im.derivative(k) != 0:
            raise RuntimeError('placeholder %s left in %s' % (VARS[k], where))


# ---- chi_2, P_3
chi = S({(0, 2): q * half, (2, 0): qb * half}, 0)
P3 = solve_P(chi, 3)
print('P3:', {k: (str(v.re), str(v.im)) for k, v in P3.d.items()}, flush=True)
# check against the closed form P3 = (A z^2 zb + Ab z zb^2)/8, A = K Qb - Kb'/2 (A has weight -1: z^2 zb)
A = Cx(qb.re, qb.im) - Cx(ZP, -w) * half   # K Qb = E^-1 qb ; Kb' = -i w E^-1
Ab = Cx(q.re, q.im) - Cx(ZP, w) * half
assert (P3.d[(2, 1)] - A * fmpq(1, 8)).iszero() and (P3.d[(1, 2)] - Ab * fmpq(1, 8)).iszero()
print('P3 = (A z^2 zb + Ab z zb^2)/8 with A = K Qb - Kb\'/2: OK', flush=True)

# ---- pass 1: c3 placeholders, W to degree 1
chi3 = chi + P3 + chi_part(3, ph('c3'), ph('cb3'))
F1, G1, H1, W1 = with_trunc(2, lambda: FGHW(chi3))
w0 = W1.deg(0)[(0, 0)]
print('W_0 =', w0.re, '+ i', w0.im, flush=True)
assert (w0 - Cx(4 * y)).iszero(), 'W on the axis is not 4y'
f1 = F1 - ONE
E1 = with_trunc(2, lambda: W1 - wfun_gen(f1, G1, w0))
a3, c3v = solve_linear(E1.d[(0, 1)], 'c3')
ab3, cb3v = solve_linear(E1.d[(1, 0)], 'cb3')
print('c3 coefficient alpha =', a3.re, a3.im, '| cb3:', ab3.re, ab3.im, flush=True)
print('gamma3(x) = ', c3v.re, ' + i (', c3v.im, ')', flush=True)
VALS = {'c3': c3v, 'cb3': cb3v}

# ---- P4 (Laplace at degree 2 with chi_3 explicit), pass 2: c4 placeholders, W to degree 2
chi3x = chi + P3 + chi_part(3, c3v, cb3v)
P4 = solve_P(chi3x, 4)
chi4 = chi3x + P4 + chi_part(4, ph('c4'), ph('cb4'))
F2, G2, H2, W2 = with_trunc(3, lambda: FGHW(chi4))
E2 = with_trunc(3, lambda: W2 - wfun_gen(F2 - ONE, G2, w0))
a4, c4v = solve_linear(E2.d[(0, 2)], 'c4')
ab4, cb4v = solve_linear(E2.d[(2, 0)], 'cb4')
print('c4 coefficient alpha =', a4.re, a4.im, '| cb4:', ab4.re, ab4.im, flush=True)
VALS.update({'c4': c4v, 'cb4': cb4v})
print('pass 2 done (%.1fs)' % (time.time() - t0), flush=True)

chi4x = chi3x + P4 + chi_part(4, c4v, cb4v)
if LEVEL == 5:
    # ---- P5 (Laplace at degree 3), pass 2b: c5 placeholders, W to degree 3
    P5 = solve_P(chi4x, 5)
    chi5 = chi4x + P5 + chi_part(5, ph('c5'), ph('cb5'))
    F3, G3, H3, W3 = with_trunc(4, lambda: FGHW(chi5))
    E3 = with_trunc(4, lambda: W3 - wfun_gen(F3 - ONE, G3, w0))
    a5, c5v = solve_linear(E3.d[(0, 3)], 'c5')
    ab5, cb5v = solve_linear(E3.d[(3, 0)], 'cb5')
    print('c5 coefficient alpha =', a5.re, a5.im, '| cb5:', ab5.re, ab5.im, flush=True)
    VALS.update({'c5': c5v, 'cb5': cb5v})
    chiX = chi4x + P5 + chi_part(5, c5v, cb5v)
else:
    chiX = chi4x

# ---- final pass: everything explicit
F, G, H, W = with_trunc(NMAX, lambda: FGHW(chiX))
f = F - ONE
EH = with_trunc(NMAX, lambda: H - hfun_gen(f, G))
EW = with_trunc(NMAX, lambda: W - wfun_gen(f, G, w0))
print('final pass done (%.1fs)' % (time.time() - t0), flush=True)

conds = {}
for (i, j), v in sorted(EH.d.items()):
    check_noph(v, 'EH')
    conds['H_%d%d' % (i, j)] = v
for (i, j), v in sorted(EW.d.items()):
    if i + j <= NMAX - 1:
        check_noph(v, 'EW')
        conds['W_%d%d' % (i, j)] = v
for n in range(1, NMAX):
    for k in ('W_0%d' % n, 'W_%d0' % n):
        assert k not in conds, k + ' should vanish by construction'
assert 'W_00' not in conds
print('nonzero condition components:', sorted(conds), flush=True)


def xcoeffs(p):
    out = {}
    for m, cf in zip(p.monoms(), p.coeffs()):
        e = list(m)
        k = int(e[0])
        e[0] = 0
        out.setdefault(k, {})[tuple(e)] = cf
    return {k: R.from_dict(d) for k, d in out.items()}


res = {'vars': BASE[1:] + HFREE, 'level': LEVEL, 'conds': {}, 'c3': [str(c3v.re), str(c3v.im)], 'cb3': [str(cb3v.re), str(cb3v.im)],
       'c4': [str(c4v.re), str(c4v.im)], 'cb4': [str(cb4v.re), str(cb4v.im)], 'free_h': FREE_H}
for nm, v in conds.items():
    cr = xcoeffs(v.re) if v.re != 0 else {}
    ci = xcoeffs(v.im) if v.im != 0 else {}
    ks = sorted(set(cr) | set(ci))
    res['conds'][nm] = [[k, str(cr.get(k, ZP)), str(ci.get(k, ZP))] for k in ks]
    print('%s: x-degree %d, %d coefficients, terms %d' % (nm, max(ks), len(ks),
          sum(len(cr.get(k, ZP).coeffs()) + len(ci.get(k, ZP).coeffs()) for k in ks)), flush=True)
with open(sys.argv[1], 'w') as fh:
    json.dump(res, fh)
print('wrote %s (%.1fs)' % (sys.argv[1], time.time() - t0))

# ---- comparison with M126's DISPLAYED formulas (result.md Thm 4: the sextupole c and C_3) on the family.
# Not used above; a check of this code against M126's hand-written statements.
u_ = Cx(x, y)
ub_ = Cx(x, -y)


def dw(c, m):
    return Dc(c, m)


q1 = dw(q, 2)            # Q' = E^2 q1
qb1 = dw(qb, -2)
q2 = dw(q1, 2)           # Q'' = E^2 q2
QQ = q * qb              # |Q|^2
QQd = dw(QQ, 0)
QQdd = dw(QQd, 0)
c_m126 = ((q - q2 - q * qb * q * fmpq(8)) * fmpq(1, 3) + QQd * fmpq(4, 3) + q1 * ub_ * fmpq(1, 3)
          - QQ * u_ * fmpq(2, 3) - qb * fmpq(1, 6) + ub_ * fmpq(17, 24) - u_ * fmpq(3, 4)
          + CI * Cx(4 * y) * fmpq(1, 12) * (Cx(omF) + Cx(omG) * u_))
print('M126 sextupole formula = gamma3 (this code):', (c_m126 - c3v).iszero())
A1 = qb * u_ + q * ub_
A2 = qb * ub_ + q * u_
A3 = qb + q
gg = u_ * ub_
C3 = (QQdd * fmpq(8) + A3 * QQd * fmpq(16) - (q1 + qb1) + (qb * ub_ * q1 + q * u_ * qb1) * fmpq(4)
      + QQ * Cx(1 - hF) * fmpq(4) - QQ * A1 * fmpq(8) - (qb * qb + q * q) * fmpq(2) + A2 * fmpq(17, 2)
      - A1 * fmpq(23, 2) + gg * fmpq(4) + Cx(5 * hF - hFF)
      - Cx(omF) * (gg - A1 * fmpq(2) + A2 * fmpq(2))
      - Cx(omG) * (Cx(hF) * (u_ + ub_) - (q * ub_ * ub_ + qb * u_ * u_) * fmpq(2) + gg * A3 * fmpq(2)))
print('M126 C_3 formula = H_11 (this code):', (C3 - conds['H_11']).iszero(),
      '| H_20 = C_3/2:', (C3 * half - conds['H_20']).iszero(), '| H_02 = C_3/2:', (C3 * half - conds['H_02']).iszero())
