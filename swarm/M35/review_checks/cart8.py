"""Referee check (independent of the lane's verification scripts): the pointwise engine pcross/pline at an axis-type
point, WITH pressure, up to LEVEL 8 (the level used by (AX_p) at stages 9-10), against a Cartesian reconstruction.

Random rational adapted data (h0, g0, s0, p0, l0, a_n, s_n, nr_n, ni_n, p_n, l_n) -> the engine's normal coefficients
(X-series over Q) -> gauge factors exp(d int k + i (p - q - e) int h) -> real polynomial fields B(x,y,z), psi(x,y,z) of
total degree NT -> residuals of (S) computed here with python-flint mpoly in Cartesian coordinates:
    R1 = F curl B + P(psi) (B + grad psi x B) + l(psi) F B,  R2 = div B,  R3 = B.grad psi,  Qn = (B + grad psi x B).grad F.
Checks: (a) R2, R3, R1_x vanish through total degree NT-2; R1_perp through normal degree 2;
(b) the coefficient of x^r w^p wbar^q of Qn equals the Taylor coefficient of exp(3 int k + i (p-q) int h) * (engine's
condition series) for levels 4, 6, 8 (r + p + q <= NT - 2);
(c) dictionary: v = c(psi) (B + grad psi x B)/F, c = exp(int_0^psi l): on the line, v_y + i v_z = m_v(x) and
-b S_v(e_x, e_perp)/c = s^(x) (the adapted series of pcross) to x-order 4."""
import sys, random
from fractions import Fraction as Fr
from flint import fmpq, fmpq_series, fmpq_mpoly_ctx, Ordering, ctx as fctx
import sympy as sp
from pcross import SerBase, XS
from pline import LineSystem

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
NT = int(sys.argv[2]) if len(sys.argv) > 2 else 9
rng = random.Random(seed)
def rq():
    return Fr(rng.randint(-5, 5) or 1, rng.randint(1, 4))
T = NT + 6
NLEV = NT
par = dict(h0=rq(), g0=rq(), s0=rq(), p0=rq(), l0=rq())
NPR = T // 2 + 5
vals = {}
for n in range(2, T + 1):
    vals['a%d' % n] = rq(); vals['nr%d' % n] = rq(); vals['ni%d' % n] = rq()
for n in range(1, T):
    vals['s%d' % n] = rq()
for n in range(1, NPR + 1):
    vals['p%d' % n] = rq(); vals['l%d' % n] = rq()
print('seed', seed, 'parameters', {k: str(v) for k, v in par.items()})

# ---- the adapted line data, exactly as pcross.crossing builds them, with numbers --------------------------------
SB = SerBase(['dummy'], p=None, prec=T)
z, o = SB.z, SB.o
N = SB.num
U = lambda n: N(vals[n])
h0, g0, s0, p0, l0 = [N(par[k]) for k in ('h0', 'g0', 's0', 'p0', 'l0')]
half_ = SB.scal(Fr(1, 2))
hh = h0 + (p0 + l0) * half_
a1 = g0 * half_ - hh * 2 + s0 * 2
pim = -a1 - h0
a = SB.ser([z, a1] + [U('a%d' % n) for n in range(2, T + 1)], T + 1)
sg = SB.ser([s0] + [U('s%d' % n) for n in range(1, T)], T)
mr = SB.ser([o, N(-1)] + [U('nr%d' % n) for n in range(2, T + 1)], T + 1)
mi = SB.ser([z, pim] + [U('ni%d' % n) for n in range(2, T + 1)], T + 1)
one = SB.ser([o], T + 1)
dpsi = -a.integ()
def prof(letter, c0, k):
    co = [c0] + [U('%s%d' % (letter, n)) for n in range(1, NPR + 1)]
    out = SB.ser([co[k]], T + 1)
    pw = one; f = 1
    for n in range(1, T // 2 + 2):
        pw = pw * dpsi; f *= n
        if k + n < len(co):
            out = out + pw * XS(SB, [co[k + n] * SB.scal(Fr(1, f))], T + 1)
    return out
KP = 7
lser = [prof('l', l0, k) for k in range(KP)]
Q = SB.inv(one + a * a)
da = a.der()
mm = SB.inv(mr * mr + mi * mi)
dmr, dmi = mr.der(), mi.der()
pir = (dmr * mr + dmi * mi) * mm
pii = (dmi * mr - dmr * mi) * mm
k = -(a * lser[0]) + a * da * Q - pir
h = -(da * Q) - pii
cc2 = SB.exp((a * lser[0]).integ() * (-2))
ib2 = (mr * mr + mi * mi) * Q * SB.inv(cc2)
Pser = [prof('p', p0, kk) * ib2 for kk in range(KP)]
K = k - a * Pser[0]
q = (sg - h - da * Fr(1, 2) + K * a - (one - a * a) * (Pser[0] + lser[0]) * Fr(1, 2)) * Fr(1, 2)
SB.K0, SB.k0, SB.h0, SB.a0, SB.Qv = K, k, h, a, Q
SB.KI = SB.inv(K)
SB.psi0 = dpsi
SB._vars = {'q0': q}
SB.Pk = lambda j: Pser[j]
SB.lk = lambda j: lser[j]
LS = LineSystem(SB, verbose=False, verify=False)
for n in range(1, NLEV + 1):
    LS.solve(n)

# ---- series helpers ----------------------------------------------------------------------------------------------
fctx.cap = NT + 2
def tofr(c):
    return Fr(0) if c.is_zero() else Fr(int(c.coeffs()[0].p), int(c.coeffs()[0].q))
def xs2list(s, n):
    assert s.prec >= n, ('precision', s.prec, n)
    return [tofr(s.coef(i)) for i in range(n)]
def fser(lst):
    return fmpq_series([fmpq(x.numerator, x.denominator) for x in lst])
kS = fser(xs2list(k, NT + 1)); hS = fser(xs2list(h, NT + 1))
K1, H1 = kS.integral(), hS.integral()
def gauge(d, m):
    E = (K1 * d).exp() if d else fser([Fr(1)])
    return (E * (H1 * m).cos(), E * (H1 * m).sin())
def sl(s, n):
    c = [Fr(int(x.p), int(x.q)) for x in s.coeffs()]
    return (c + [Fr(0)] * n)[:n]

# ---- Cartesian polynomial fields ----------------------------------------------------------------------------------
R = fmpq_mpoly_ctx.get(('x', 'y', 'z'), Ordering.degrevlex)
X_, Y_, Z_ = R.gens()
ZERO = R.from_dict({})
def tr(f, n):
    return R.from_dict({e: c for e, c in f.to_dict().items() if sum(e) <= n})
def cnum(x):
    return fmpq(x.numerator, x.denominator)
wpow = {}
def wpq(p, q_):
    if (p, q_) not in wpow:
        re, im = R.from_dict({(0, 0, 0): 1}), ZERO
        for _ in range(p):
            re, im = re * Y_ - im * Z_, re * Z_ + im * Y_
        for _ in range(q_):
            re, im = re * Y_ + im * Z_, -re * Z_ + im * Y_
        wpow[(p, q_)] = (re, im)
    return wpow[(p, q_)]
def field(S):
    """complex polynomial sum_{p,q} f_pq(x) c_pq(x) w^p wbar^q, total degree <= NT"""
    outr, outi = ZERO, ZERO
    for (p, q_), v in S.c.items():
        n = NT - p - q_
        if n < 0:
            continue
        fr, fi = gauge(S.d, p - q_ - S.e)
        vr, vi = fser(xs2list(v.re, n + 1)), fser(xs2list(v.im, n + 1))
        cr, ci = sl(fr * vr - fi * vi, n + 1), sl(fr * vi + fi * vr, n + 1)
        polr = R.from_dict({(r, 0, 0): cnum(c) for r, c in enumerate(cr) if c})
        poli = R.from_dict({(r, 0, 0): cnum(c) for r, c in enumerate(ci) if c})
        wr, wi = wpq(p, q_)
        outr += polr * wr - poli * wi
        outi += polr * wi + poli * wr
    return tr(outr, NT), tr(outi, NT)
br, bi = field(LS.beta)
bxr, bxi = field(LS.bx)
psr, psi_i = field(LS.psi)
assert bxi.is_zero() and psi_i.is_zero(), 'B_x or psi not real'
Bv = [bxr, br, bi]
psi = psr
D = lambda f, i: f.derivative(i)
def mul(f, g_, n=NT):
    return tr(f * g_, n)
F = tr(sum((mul(b, b) for b in Bv), ZERO), NT)
gp = [D(psi, i) for i in range(3)]
cr = lambda A, Bb: [A[1] * Bb[2] - A[2] * Bb[1], A[2] * Bb[0] - A[0] * Bb[2], A[0] * Bb[1] - A[1] * Bb[0]]
gpxB = [tr(c, NT) for c in cr(gp, Bv)]
Fu = [Bv[i] + gpxB[i] for i in range(3)]
def profpoly(letter, c0):
    co = [par[c0]] + [vals['%s%d' % (letter, n)] for n in range(1, NPR + 1)]
    out = ZERO; pw = R.from_dict({(0, 0, 0): 1}); f = 1
    for n in range(0, NT // 2 + 2):
        if n:
            pw = mul(pw, psi); f *= n
        out += pw * cnum(co[n] / f)
    return tr(out, NT)
Pp, lp = profpoly('p', 'p0'), profpoly('l', 'l0')
curlB = [D(Bv[2], 1) - D(Bv[1], 2), D(Bv[0], 2) - D(Bv[2], 0), D(Bv[1], 0) - D(Bv[0], 1)]
R1 = [tr(mul(F, curlB[i]) + mul(Pp, Fu[i]) + mul(lp, mul(F, Bv[i])), NT - 1) for i in range(3)]
R2 = D(Bv[0], 0) + D(Bv[1], 1) + D(Bv[2], 2)
R3 = tr(sum((mul(Bv[i], gp[i]) for i in range(3)), ZERO), NT - 1)
gF = [D(F, i) for i in range(3)]
Qn = tr(sum((mul(Fu[i], gF[i]) for i in range(3)), ZERO), NT - 1)
def parts(f, maxtot):
    out = {}
    for e, c in f.to_dict().items():
        if sum(e) <= maxtot:
            out.setdefault((e[0], e[1] + e[2]), []).append(c)
    return out
ok = True
c2, c3, c1x = parts(R2, NT - 2), parts(R3, NT - 2), parts(R1[0], NT - 2)
print('(a) div B, B.grad psi, R1_x: non-zero parts (x-deg, normal deg) of total degree <= %d:' % (NT - 2), sorted(c2), sorted(c3), sorted(c1x))
ok &= not c2 and not c3 and not c1x
bad = sorted(kk for kk in set(parts(R1[1], NT - 2)) | set(parts(R1[2], NT - 2)) if kk[1] <= 2)
print('    R1_perp: non-zero parts with normal degree <= 2:', bad)
ok &= not bad

# (b) Qn in (x, w, wbar) against the engine's conditions
xs, ys, zs, W, WB = sp.symbols('x y z W WB')
Qsp = sp.Integer(0)
for e, c in Qn.to_dict().items():
    Qsp += sp.Rational(int(c.p), int(c.q)) * xs ** e[0] * ys ** e[1] * zs ** e[2]
Qw = sp.Poly(sp.expand(Qsp.subs({ys: (W + WB) / 2, zs: (W - WB) / (2 * sp.I)})), xs, W, WB)
def qc(r, p, q_):
    return sp.nsimplify(Qw.coeff_monomial(xs ** r * W ** p * WB ** q_))
nchk = 0
for n in range(4, NLEV + 1, 2):
    if n > NLEV:
        continue
    m = n // 2
    for p in range(m, n):
        q_ = n - 1 - p
        rmax = NT - 2 - (n - 1)
        if rmax < 0:
            continue
        if p == n - 1:
            er, ei = [Fr(0)] * (rmax + 1), [Fr(0)] * (rmax + 1)
        else:
            er = xs2list(LS.cond['E%d_re%d%d' % (n, p, q_)], rmax + 1)
            ei = xs2list(LS.cond['E%d_im%d%d' % (n, p, q_)], rmax + 1) if p > m else [Fr(0)] * (rmax + 1)
        fr, fi = gauge(3, p - q_)
        pr_, pi_ = sl(fr * fser(er) - fi * fser(ei), rmax + 1), sl(fr * fser(ei) + fi * fser(er), rmax + 1)
        for r in range(rmax + 1):
            cart = qc(r, p, q_)
            eng = sp.Rational(pr_[r].numerator, pr_[r].denominator) + sp.I * sp.Rational(pi_[r].numerator, pi_[r].denominator)
            good = sp.simplify(cart - eng) == 0
            nchk += 1
            if not good:
                print('    MISMATCH level %d (%d,%d) x^%d: Cartesian %s, engine %s' % (n, p, q_, r, cart, eng))
            ok &= good
        print('(b) level %d, w^%d wbar^%d, x^0..x^%d: %s; engine value at X^0: %s' % (n, p, q_, rmax, 'agree', str(pr_[0]) + (' + i(%s)' % pi_[0] if pi_[0] else '')))
# odd-degree w^p wbar^q with p + q <= NT-2 not covered above must vanish (levels 2 and the w^(n-1) slots are included)
for (r, p, q_) in Qw.monoms():
    if r + p + q_ <= NT - 2 and (p + q_) % 2 == 0:
        if qc(r, p, q_) != 0:
            print('    even normal degree in Qn non-zero', (r, p, q_)); ok = False

# (c) dictionary on the line: v = c(psi) Fu / F
nl = 5
Fm1 = F - R.from_dict({(0, 0, 0): 1})
invF = R.from_dict({(0, 0, 0): 1}); pw = R.from_dict({(0, 0, 0): 1})
for j in range(1, NT + 1):
    pw = mul(pw, Fm1, NT - 1); invF += pw * ((-1) ** j)
u = [mul(Fu[i], invF, NT - 1) for i in range(3)]
# c(psi) = exp(L(psi)), L = int_0^psi l
Lpoly = ZERO; pw = R.from_dict({(0, 0, 0): 1}); f = 1
co = [par['l0']] + [vals['l%d' % n] for n in range(1, NPR + 1)]
for n in range(0, NT // 2 + 2):
    pw = mul(pw, psi, NT - 1); f *= (n + 1)
    Lpoly += pw * cnum(co[n] / f)
cpoly = R.from_dict({(0, 0, 0): 1}); pw = R.from_dict({(0, 0, 0): 1}); f = 1
for j in range(1, NT):
    pw = mul(pw, Lpoly, NT - 1); f *= j
    cpoly += pw * fmpq(1, f)
v = [mul(cpoly, u[i], NT - 1) for i in range(3)]
def online(f, n=nl):
    d_ = f.to_dict()
    return [Fr(int(d_[(r, 0, 0)].p), int(d_[(r, 0, 0)].q)) if (r, 0, 0) in d_ else Fr(0) for r in range(n)]
vy, vz = online(v[1]), online(v[2])
mv_r, mv_i = xs2list(mr, nl), xs2list(mi, nl)
okm = vy == mv_r and vz == mv_i
print('(c) v_y + i v_z on the line = m_v (x^0..x^%d): %s' % (nl - 1, 'OK' if okm else 'FAIL %s %s / %s %s' % (vy, vz, mv_r, mv_i)))
# strain S_v(e_x, e_perp) on the line; e_par = (0, By, Bz)/b, e_perp = e_x x e_par = (0, -Bz, By)/b
Sxy = [(a_ + b_) / 2 for a_, b_ in zip(online(D(v[1], 0)), online(D(v[0], 1)))]
Sxz = [(a_ + b_) / 2 for a_, b_ in zip(online(D(v[2], 0)), online(D(v[0], 2)))]
Byl, Bzl, cl = fser(online(Bv[1])), fser(online(Bv[2])), fser(online(cpoly))
# -b S(e_x, e_perp)/c = -(-Bz Sxy + By Sxz)/c
shat = sl((Bzl * fser(Sxy) - Byl * fser(Sxz)) * cl.inv(), nl)
sg_l = xs2list(sg, nl)
oks = shat == sg_l
print('    -b S_v(e_x, e_perp)/c = s^ (x^0..x^%d): %s' % (nl - 1, 'OK' if oks else 'FAIL %s / %s' % (shat, sg_l)))
print('    (%d Qn coefficients compared; E8 values at X^0: %s)' % (nchk, [str(tofr(LS.cond[c].coef(0))) for c in LS.cond if c.startswith("E%d" % (NLEV - NLEV % 2))]))
allok = ok and okm and oks and nchk > 0
print('LEVEL-%d CARTESIAN CHECK (seed %d): %s' % (NLEV, seed, 'ALL OK' if allok else 'FAILED'))
