"""M71 item 2: the dictionary as x-series identities, and the algebra around it (no code shared with M25 / M31).

Part A (symbolic, pure algebra):
  A1. M25 Sec. 2.2's formulas (c_1 = 1) V00 = -(1/2)(L + Lb)(L^2 - 4 L Lb - 2 Lb^2 + L' + 2 Lb' - 24 Gb),
      Om00 = (1/4)(L + Lb)(3 L^2 - 3 Lb^2 - L' + Lb' + 24 G - 24 Gb), with L = k + i h and G = gamma_3 from Lemma 3 (b),
      equal -2 g k (a + i) and 2 i k g (realvars.py's images; M25's proof of Lemma 3 (a), (b)).
  A2. U := c_1 (u_c)'' with u_c = (1 - i a)/c_1 equals -i a'' + 2 i lambda a' + (lambda^2 - lambda')(1 - i a) (M27 Sec. 0)
      and (1 - i a) m''/m for m'/m = -i a'/(1 - i a) - lambda (M27 (1.1)), as x-series with all jets symbolic (to x^4).
  A3. The same formulas, symbolically, against the Cartesian engine: Sec. 2.2's V00 (in lambda, gamma_3 jets) equals the
      Cartesian F_x (G_y + i G_z)(0) for the c-parametrisation (c_1 = exp int lambda, c_3 = gamma_3 c_1^2/conj c_1 with
      gamma_3 FREE: real jets G3r_j, G3i_j), i.e. Sec. 2.2 is checked without using Lemma 3 (b).
Part B (exact rationals, end-to-end): qexp's parametrisation at an axis-type point (k(0) = 1, a(0) = 0, c_1(0) = 1,
  m(0) = 1; parameters h0, g0, s0; random a_n, s_j, n_j) BUILT HERE from its definition (M31 theorem.md Sec. 1.1:
  c_1 = (1 - i a)/m, (E0) solved for g, 24 gamma_3 = ..., c_3 = gamma_3 c_1^2 / conj(c_1)), then the line data of the
  resulting chi recomputed from the geometric definitions (u = N/W): a, s (strain), u_y + i u_z = m, W = 2 k g b^6,
  as x-series to order NX - 4 (NX = 14: orders 0..10). Also at a general point (a(0) != 0, k(0) random).
Usage: python swarm/M71/series_dict.py [NX] [seeds]
"""
import sys, time, random
sys.path.insert(0, 'swarm/M71')
from fractions import Fraction as Fr
from math import factorial, comb
from m71eng import Eng, Ser, fq, a_coef
from flint import fmpq_mpoly_ctx, Ordering, fmpq

t0 = time.time()
ALL = []


def report(name, ok, info=''):
    ALL.append(bool(ok))
    print(('PASS ' if ok else 'FAIL ') + name + ((' ' + info) if info else '') + '  [%.1f s]' % (time.time() - t0), flush=True)


# ====================================================================== Part A1: Sec. 2.2 -> realvars images (algebra)
NJ = 4
E = Eng(['k%d' % j for j in range(NJ + 2)] + ['h%d' % j for j in range(NJ + 2)] + ['a%d' % j for j in range(NJ + 1)]
        + ['g%d' % j for j in range(NJ + 1)] + ['G3r%d' % j for j in range(NJ + 1)] + ['G3i%d' % j for j in range(NJ + 1)])
V = E.v
S = Ser(E, NJ)


def cm(p, q):
    return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])


k0, h0, k1, h1, a0, g0 = V('k0'), V('h0'), V('k1'), V('h1'), V('a0'), V('g0')
L, Lb, Lp, Lbp = (k0, h0), (k0, -h0), (k1, h1), (k1, -h1)
Gam = ((-5 * k0 ** 2 - 3 * h0 ** 2 + 3 * k1 - 2 * g0 * a0) * fq(Fr(1, 24)), (2 * g0 - 6 * k0 * h0 + h1) * fq(Fr(1, 24)))
Gamb = (Gam[0], -Gam[1])


def cadd(*ps):
    return (sum((p[0] for p in ps), E.zero), sum((p[1] for p in ps), E.zero))


def csc(c, p):
    return (p[0] * c, p[1] * c)


LpLb = cadd(L, Lb)
Q = cadd(cm(L, L), csc(-4, cm(L, Lb)), csc(-2, cm(Lb, Lb)), Lp, csc(2, Lbp), csc(-24, Gamb))
V00 = csc(fq(Fr(-1, 2)), cm(LpLb, Q))
R = cadd(csc(3, cm(L, L)), csc(-3, cm(Lb, Lb)), csc(-1, Lp), Lbp, csc(24, Gam), csc(-24, Gamb))
Om00 = csc(fq(Fr(1, 4)), cm(LpLb, R))
report('A1: Sec. 2.2 V00 with gamma_3 from Lemma 3 (b) = -2 g k (a + i)',
       (V00[0] + 2 * g0 * k0 * a0).is_zero() and (V00[1] + 2 * g0 * k0).is_zero())
report('A1: Sec. 2.2 Om00 with gamma_3 from Lemma 3 (b) = 2 i k g', Om00[0].is_zero() and (Om00[1] - 2 * k0 * g0).is_zero())
# negative control: change the 24 Gb coefficient to 23
Qbad = cadd(cm(L, L), csc(-4, cm(L, Lb)), csc(-2, cm(Lb, Lb)), Lp, csc(2, Lbp), csc(-23, Gamb))
Vbad = csc(fq(Fr(-1, 2)), cm(LpLb, Qbad))
report('A1 negative control (24 -> 23 in V00) detected', not ((Vbad[0] + 2 * g0 * k0 * a0).is_zero() and (Vbad[1] + 2 * g0 * k0).is_zero()))

# ====================================================================== Part A2: U, (1.1) as series identities
lam = (S.from_jets([V('k%d' % j) for j in range(NJ + 1)]), S.from_jets([V('h%d' % j) for j in range(NJ + 1)]))
lamp = (S.from_jets([V('k%d' % j) for j in range(1, NJ + 2)]), S.from_jets([V('h%d' % j) for j in range(1, NJ + 2)]))
a = S.from_jets([V('a%d' % j) for j in range(NJ + 1)])
# c_1 = exp(int lambda) to x^NJ; u_c = (1 - i a)/c_1;  U := c_1 (u_c)''  -- needs series to NJ + 2: use a longer ring
S2 = Ser(E, NJ + 2)
lam2 = (S2.from_jets([V('k%d' % j) for j in range(NJ + 2)]), S2.from_jets([V('h%d' % j) for j in range(NJ + 2)]))
a2 = S2.from_jets([V('a%d' % j) for j in range(NJ + 1)])        # a^(NJ+1), a^(NJ+2) set to 0: compare to x^(NJ-2) only
Lam2 = (S2.integ(lam2[0]), S2.integ(lam2[1]))
c1 = S2.cexp(Lam2)
ic1 = S2.cexp((S2.scal(-1, Lam2[0]), S2.scal(-1, Lam2[1])))
mu = (S2.const(E.one), S2.scal(-1, a2))                          # 1 - i a
uc = S2.cmul(mu, ic1)
ucpp = (S2.der(S2.der(uc[0])), S2.der(S2.der(uc[1])))
U1 = S2.cmul(c1, ucpp)
ap, app = S2.der(a2), S2.der(S2.der(a2))
lampr = (S2.der(lam2[0]), S2.der(lam2[1]))
# -i a'' + 2 i lambda a' + (lambda^2 - lambda')(1 - i a)
t1 = (S2.zero(), S2.scal(-1, app))
t2 = S2.cmul((S2.zero(), S2.scal(2, ap)), lam2)
l2 = S2.cmul(lam2, lam2)
t3 = S2.cmul((S2.sub(l2[0], lampr[0]), S2.sub(l2[1], lampr[1])), mu)
U2 = (S2.add(t1[0], t2[0], t3[0]), S2.add(t1[1], t2[1], t3[1]))
NC = NJ - 2   # orders valid after two derivatives with the truncated jets
report('A2: c_1 (u_c)\'\' = -i a\'\' + 2 i lambda a\' + (lambda^2 - lambda\')(1 - i a) (x^0..x^%d, jets symbolic)' % NC,
       all((U1[p][i] - U2[p][i]).is_zero() for p in (0, 1) for i in range(NC + 1)))
# m := u_c (so m'/m = -i a'/(1 - i a) - lambda); U = (1 - i a) m''/m  <=>  U m = (1 - i a) m''
m = uc
mpp = ucpp
lhs = S2.cmul(U1, m)
rhs = S2.cmul(mu, mpp)
report('A2: U m = (1 - i a) m\'\' with m = u_c (M27 (1.1)) (x^0..x^%d)' % NC,
       all((lhs[p][i] - rhs[p][i]).is_zero() for p in (0, 1) for i in range(NC + 1)))
# m'/m = -i a'/(1 - i a) - lambda  <=>  m' (1 - i a) = (-i a' - lambda (1 - i a)) m
mp = (S2.der(m[0]), S2.der(m[1]))
l3 = S2.cmul(mp, mu)
r3 = S2.cmul(S2.cadd((S2.zero(), S2.scal(-1, ap)), S2.cmul((S2.scal(-1, lam2[0]), S2.scal(-1, lam2[1])), mu)), m)
report('A2: m\'/m = -i a\'/(1 - i a) - lambda for m = u_c (x^0..x^%d)' % (NJ,),
       all((l3[p][i] - r3[p][i]).is_zero() for p in (0, 1) for i in range(NJ + 1)))

# ====================================================================== Part A3: Sec. 2.2's V00, Om00 against the Cartesian engine
E3 = Eng(['k%d' % j for j in range(4)] + ['h%d' % j for j in range(4)] + ['G3r%d' % j for j in range(3)] + ['G3i%d' % j for j in range(3)])
S3 = Ser(E3, 3)
lam3 = (S3.from_jets([E3.v('k%d' % j) for j in range(3)]), S3.from_jets([E3.v('h%d' % j) for j in range(3)]))
Lam3 = (S3.integ(lam3[0]), S3.integ(lam3[1]))
c13 = S3.cexp(Lam3)
gam3 = (S3.from_jets([E3.v('G3r%d' % j) for j in range(3)]), S3.from_jets([E3.v('G3i%d' % j) for j in range(3)]))
Ex = S3.cexp((Lam3[0][:4], S3.scal(3, Lam3[1][:4])))
c33 = S3.cmul(gam3, Ex)
# only the 3-jet is needed for F_x, G at 0: chi to total degree 3 (c_1 to x^2, c_3(0))
chi = E3.chi({1: list(zip(c13[0][:3], c13[1][:3])), 3: [(c33[0][0], c33[1][0])]}, 3)
B = E3.ggrad(chi)
F = E3.gdot(B, B, 2)
G = E3.gdot(B, E3.ggrad(F), 1)
Fx = E3.at(F, (1, 0, 0))
Gy, Gz = E3.at(G, (0, 1, 0)), E3.at(G, (0, 0, 1))
Vc = (Fx * Gy, Fx * Gz)
K0, H0, K1, H1 = E3.v('k0'), E3.v('h0'), E3.v('k1'), E3.v('h1')
Gr, Gi = E3.v('G3r0'), E3.v('G3i0')


def cm3(p, q):
    return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])


LL, LLb = (K0, H0), (K0, -H0)
Qc = (K0 ** 2 - H0 ** 2 - 4 * (K0 ** 2 + H0 ** 2) - 2 * (K0 ** 2 - H0 ** 2) + K1 + 2 * K1 - 24 * Gr,
      2 * K0 * H0 - 0 + 4 * K0 * H0 + H1 - 2 * H1 + 24 * Gi)
# L^2 = (k^2 - h^2, 2kh); L Lb = k^2 + h^2; Lb^2 = (k^2 - h^2, -2kh); L' + 2 Lb' = (3 k1, -h1); -24 Gb = (-24 Gr, 24 Gi)
V22 = (-(2 * K0) * Qc[0] * fq(Fr(1, 2)), -(2 * K0) * Qc[1] * fq(Fr(1, 2)))
report('A3: Sec. 2.2 V00 (gamma_3 free) = Cartesian F_x (G_y + i G_z)(0) at c_1(0) = 1',
       (V22[0] - Vc[0]).is_zero() and (V22[1] - Vc[1]).is_zero())
W0 = E3.at(E3.gdot(E3.gcross(E3.ggrad(F), E3.ggrad(G), 0), B, 0), (0, 0, 0))
# Om00 = i W(0): (1/4)(2k)(... + 48 i Gi) -> Im part = (1/4)(2k)(-2*... ) computed explicitly:
Rc_im = 3 * (2 * K0 * H0) - 3 * (-2 * K0 * H0) - H1 + (-H1) + 48 * Gi     # Im(3L^2 - 3Lb^2 - L' + Lb' + 24G - 24Gb)
Rc_re = 3 * (K0 ** 2 - H0 ** 2) - 3 * (K0 ** 2 - H0 ** 2) - K1 + K1          # = 0
report('A3: Sec. 2.2 Om00 (gamma_3 free) = i W(0) (Cartesian)', Rc_re.is_zero() and ((2 * K0) * Rc_im * fq(Fr(1, 4)) - W0).is_zero())

# ====================================================================== Part B: qexp's parametrisation, exact rationals, x-series
NX = int(sys.argv[1]) if len(sys.argv) > 1 else 14
SEEDS = [int(v) for v in sys.argv[2].split(',')] if len(sys.argv) > 2 else [1, 2, 3]
EB = Eng([])
SB = Ser(EB, NX)


def Fq(v):
    return EB.one * fq(v)


def ser_from(vals):
    return [Fq(v) for v in vals] + [EB.zero] * (NX + 1 - len(vals))


def build_and_check(seed, axis, bad=None):
    rng = random.Random(seed)
    rq = lambda: Fr(rng.randint(-9, 9), rng.randint(1, 7))
    if axis:      # qexp's normalisation: k(0) = 1, a(0) = 0, m(0) = 1, c_1(0) = 1, a_1 = g0/2 - 2 h0 + 2 s0
        h0_, g0_, s0_ = rq(), rq() or Fr(3), rq()
        a1 = g0_ / 2 - 2 * h0_ + 2 * s0_
        p = (Fr(-1), h0_ - g0_ / 2 - 2 * s0_)
        aser = [Fr(0), a1] + [rq() for _ in range(NX - 1)]
        sser = [s0_] + [rq() for _ in range(NX)]
        mser = [(Fr(1), Fr(0)), p] + [(rq(), rq()) for _ in range(NX - 1)]
    else:         # general point: a(0) != 0, k(0) != 1 via m'(0); s free; m(0) = 1 - i a(0) so that c_1(0) = 1
        aser = [rq() or Fr(2)] + [rq() for _ in range(NX)]
        sser = [rq() for _ in range(NX + 1)]
        mser = [(Fr(1), -aser[0])] + [(rq(), rq()) for _ in range(NX)]
    A_ = ser_from(aser)
    Sg = ser_from(sser)
    M_ = (ser_from([z[0] for z in mser]), ser_from([z[1] for z in mser]))
    return recipe_check(EB, NX, A_, Sg, M_, fq(1 / (mser[0][0] ** 2 + mser[0][1] ** 2)), fq(1 / (1 + aser[0] ** 2)), bad)


def recipe_check(EB, NX, A_, Sg, M_, inv_mm0, inv_opa0, bad=None):
    """qexp's recipe from the series a, s, m (coefficient lists over EB's ring; c_1(0) = 1 required), then the
    geometric line data of the resulting chi; returns the five identity flags and the orders checked"""
    SB = Ser(EB, NX)
    one = SB.const(EB.one)
    mu = (one, SB.scal(-1, A_))
    # c_1 = (1 - i a)/m: 1/m via conj(m)/|m|^2
    mm = SB.add(SB.mul(M_[0], M_[0]), SB.mul(M_[1], M_[1]))
    imm = SB.inv(mm, EB.one * inv_mm0)
    im_ = (SB.mul(M_[0], imm), SB.scal(-1, SB.mul(M_[1], imm)))
    c1 = SB.cmul(mu, im_)
    # lambda = c_1'/c_1
    cc = SB.add(SB.mul(c1[0], c1[0]), SB.mul(c1[1], c1[1]))
    assert (cc[0] - EB.one).is_zero()
    icc = SB.inv(cc, EB.one)
    c1p = (SB.der(c1[0]), SB.der(c1[1]))
    lam = SB.cmul(c1p, (SB.mul(c1[0], icc), SB.scal(-1, SB.mul(c1[1], icc))))
    k, h = lam
    # (E0): (1 + a^2) g = 2 (k a)' + 4 k h - 4 (k^2 + h^2) a - 4 k s
    rhs = SB.add(SB.scal(2, SB.der(SB.mul(k, A_))), SB.scal(4, SB.mul(k, h)),
                 SB.scal(-4, SB.mul(SB.add(SB.mul(k, k), SB.mul(h, h)), A_)), SB.scal(-3 if bad == 'E0' else -4, SB.mul(k, Sg)))
    opa = SB.add(one, SB.mul(A_, A_))
    g = SB.mul(rhs, SB.inv(opa, EB.one * inv_opa0))
    kp, hp = SB.der(k), SB.der(h)
    re24 = SB.add(SB.scal(-4 if bad == 'gamma3' else -5, SB.mul(k, k)), SB.scal(-3, SB.mul(h, h)), SB.scal(3, kp), SB.scal(-2, SB.mul(g, A_)))
    im24 = SB.add(SB.scal(2, g), SB.scal(-6, SB.mul(k, h)), hp)
    gam3 = (SB.scal(fq(Fr(1, 24)), re24), SB.scal(fq(Fr(1, 24)), im24))
    # c_3 = gamma_3 c_1^2 / conj(c_1) = gamma_3 c_1^3 / |c_1|^2
    c13 = SB.cmul(SB.cmul(c1, c1), c1)
    c3 = SB.cmul(gam3, (SB.mul(c13[0], icc), SB.mul(c13[1], icc)))
    # chi to normal degree 3, total degree NX (enough for B, N, W on l and the first normal derivative of N_x)
    cs = {1: list(zip(c1[0][:NX], c1[1][:NX])), 3: list(zip(c3[0][:NX - 2], c3[1][:NX - 2]))}
    chi = {}
    rho2 = EB.Y ** 2 + EB.Z ** 2
    for mm_, coeffs in cs.items():
        wr, wi = EB.re_im_wpow(mm_)
        deg = len(coeffs) - 1
        for j in range(0, 2):
            if mm_ + 2 * j > 3:
                continue
            for i in range(2 * j, deg + 1):
                cr, ci = coeffs[i]
                tot = i - 2 * j + 2 * j + mm_
                if tot > NX:
                    continue
                f = factorial(i) // factorial(i - 2 * j)
                term = (fq(a_coef(mm_, j)) * f) * EB.X ** (i - 2 * j) * rho2 ** j * (cr * wr - ci * wi)
                chi[tot] = chi[tot] + term if tot in chi else term
    Dg = NX
    B = EB.ggrad(chi)
    F = EB.gdot(B, B, Dg - 1)
    gF = EB.ggrad(F)
    G = EB.gdot(B, gF, Dg - 2)
    N = EB.gcross(gF, EB.ggrad(G), Dg - 3)
    fl = dict(B=B, N=N, W=EB.gdot(N, B, Dg - 3))
    No = NX - 4
    SO = Ser(EB, No)
    By, Bz = EB.line(fl['B'][1], No + 1), EB.line(fl['B'][2], No + 1)
    Wl = EB.line(fl['W'], No + 1)
    Ny, Nz = EB.line(fl['N'][1], No + 1), EB.line(fl['N'][2], No + 1)
    ok_c1 = all((By[i] - c1[0][i]).is_zero() and (Bz[i] + c1[1][i]).is_zero() for i in range(No + 1))
    a_tr = [A_[i] for i in range(No + 1)]
    ok_a = all((p - q).is_zero() for p, q in zip(SO.mul(a_tr, Wl), SO.sub(SO.mul(Bz, Ny), SO.mul(By, Nz))))
    mt = ([M_[0][i] for i in range(No + 1)], [M_[1][i] for i in range(No + 1)])
    ok_m = all((p - q).is_zero() for p, q in zip(Ny + Nz, SO.mul(Wl, mt[0]) + SO.mul(Wl, mt[1])))
    b2 = SO.add(SO.mul(By, By), SO.mul(Bz, Bz))
    b6 = SO.mul(b2, SO.mul(b2, b2))
    ok_W = all((p - q).is_zero() for p, q in zip(Wl, SO.scal(2, SO.mul(k[:No + 1], SO.mul(g[:No + 1], b6)))))
    # strain: 2 s W^2 = W (B_z d_y N_x - B_y d_z N_x) + B_z (N_y' W - N_y W') - B_y (N_z' W - N_z W'), to x^(No-1)
    N1 = No - 1
    S1 = Ser(EB, N1)
    dyNx = EB.line(EB.gder(fl['N'][0], 1), N1 + 1)
    dzNx = EB.line(EB.gder(fl['N'][0], 2), N1 + 1)
    dNy, dNz, dW = SO.der(Ny)[:N1 + 1], SO.der(Nz)[:N1 + 1], SO.der(Wl)[:N1 + 1]
    W1, By1, Bz1, Ny1, Nz1 = Wl[:N1 + 1], By[:N1 + 1], Bz[:N1 + 1], Ny[:N1 + 1], Nz[:N1 + 1]
    two_s_W2 = S1.add(S1.mul(W1, S1.sub(S1.mul(Bz1, dyNx), S1.mul(By1, dzNx))),
                      S1.mul(Bz1, S1.sub(S1.mul(dNy, W1), S1.mul(Ny1, dW))),
                      S1.scal(-1, S1.mul(By1, S1.sub(S1.mul(dNz, W1), S1.mul(Nz1, dW)))))
    ok_s = all((p - q).is_zero() for p, q in zip(two_s_W2, S1.scal(2, S1.mul(Sg[:N1 + 1], S1.mul(W1, W1)))))
    return ok_c1, ok_a, ok_m, ok_W, ok_s, No, N1


for axis in (True, False):
    for seed in SEEDS:
        r = build_and_check(seed, axis)
        report('B (%s, seed %d): qexp recipe -> chi -> geometric line data: B_y - iB_z = c_1, a, u_c = m, '
               'W = 2kg b^6 (x^0..x^%d), strain s (x^0..x^%d)' % ('axis-type point' if axis else 'general point', seed, r[5], r[6]),
               all(r[:5]), str(r[:5]))
for bad in ('E0', 'gamma3'):
    r = build_and_check(SEEDS[0], True, bad=bad)
    report('B negative control (%s perturbed in the recipe): some identity fails' % bad, not all(r[:5]), str(r[:5]))
# ---------------------------------------------------------------------- Part B symbolic (qexp's normalisation)
NXS = int(sys.argv[3]) if len(sys.argv) > 3 else 7
pn = ['h0', 'g0', 's0'] + ['a%d' % n for n in range(2, NXS + 1)] + ['s%d' % j for j in range(1, NXS + 1)]
pn += ['nr%d' % n for n in range(2, NXS + 1)] + ['ni%d' % n for n in range(2, NXS + 1)]
ES = Eng(pn)
vS = ES.v
a1s = vS('g0') * fq(Fr(1, 2)) - 2 * vS('h0') + 2 * vS('s0')
pims = vS('h0') - vS('g0') * fq(Fr(1, 2)) - 2 * vS('s0')
A_s = [ES.zero, a1s] + [vS('a%d' % n) for n in range(2, NXS + 1)]
S_s = [vS('s0')] + [vS('s%d' % j) for j in range(1, NXS + 1)]
M_s = ([ES.one, -ES.one] + [vS('nr%d' % n) for n in range(2, NXS + 1)], [ES.zero, pims] + [vS('ni%d' % n) for n in range(2, NXS + 1)])
r = recipe_check(ES, NXS, A_s, S_s, M_s, fq(1), fq(1))
report('B SYMBOLIC (qexp variables h0, g0, s0, a_n, s_j, nr_n, ni_n all symbolic, %d variables): B_y - iB_z = c_1, a, '
       'u_c = m, W = 2kg b^6 (x^0..x^%d), strain s (x^0..x^%d)' % (len(pn), r[5], r[6]), all(r[:5]), str(r[:5]))
r = recipe_check(ES, NXS, A_s, S_s, M_s, fq(1), fq(1), bad='E0')
report('B SYMBOLIC negative control (E0 perturbed): some identity fails', not all(r[:5]), str(r[:5]))
print('ALL OK' if all(ALL) else 'FAILED', '(%d checks)' % len(ALL), round(time.time() - t0, 1), 's')
