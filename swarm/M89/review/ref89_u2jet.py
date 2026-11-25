"""M89 (referee reading of swarm/M64/review/ref_u2jet_sym.py; fact e78f3c05, case s0 != 0): an independent engine for
the 2-jet dictionary with (h0, g0, s0) and every line unknown symbolic (sparse polynomials, sympy.polys.rings).

Independent of qexp, e50 and the M64 referee's scripts (no code shared; sympy only).  Formulas from M25 `theorem.md`
Sec. 2.1 (harmonic expansion), Lemma 3 (b) (gamma_3), (E0); M27 `theorem.md` Sec. 1 (c_1 = (1 - i a)/m).  The
constants a1 = a'(0), p = m'(0) are solved from the normal form k(0) = 1, h(0) = h0, g(0) = g0 (not copied).
chi (M31 frame, l = x-axis, w = y + i z) to total degree 5; u = N/W to degree 2 as W0^3 u = N (W0^2 - W0 W1 + W1^2 -
W0 W2) (W = W0 + W1 + W2 by degree).  Checks:
  (0) Delta chi = 0 to degree 3;  (1) u_y + i u_z = m on l to order X^2 (M31 frame);
  (2) M40's normal form with the frame map (x, y, z)_40 = (x, -z, y)_31: B(0) = u(0) = e_z, Hess chi(0) =
      [[0, h0, 1], [h0, 0, 0], [1, 0, 0]], grad u(0) = [[0, h0 - g0/2, 1], [2 s0 - h0 + g0/2, 0, 0], [-1, 0, 0]]
      ((grad u)_ij = d_j u_i), W(0) = 2 g0;
  (3) q = d_x^2 u_z(0) = 2 nr2, r = d_x^2 u_y(0) = -2 ni2 (M40 frame);  (4) [x y] u_x = 2 s1 + 2 ni2 - 2 s0.
Controls: argument `flip` uses the frame map (x, z, y)_31 (wrong orientation: (2), (3) must fail); env NEG=1 flips the
sign of -2 g a in 24 gamma_3 ((1) must fail).
usage (from the repository root): python swarm/M89/review/ref89_u2jet.py [good|flip]
"""
import os
import sys
import time
from math import factorial
import sympy as sp
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

t0 = time.time()
FRAME = sys.argv[1] if len(sys.argv) > 1 else 'good'
NEG = os.environ.get('NEG') == '1'
K = 4                                         # X-order of c_1 (chi to degree 5)
DEG = 5
names = (['h0', 'g0', 's0', 'a1', 'pr', 'pim'] + ['a%d' % n for n in range(2, K + 1)]
         + ['nr%d' % n for n in range(2, K + 1)] + ['ni%d' % n for n in range(2, K + 1)]
         + ['s%d' % n for n in range(1, K)] + ['c5r', 'c5i'])
R, *gens = ring(','.join(names), QQ)
G = dict(zip(names, gens))
ZERO, ONE = R(0), R(1)

# ---------------------------------------------------------------- complex X-series: lists of (re, im) ring elements
def cs(re, im=None, n=K):
    re = list(re) + [ZERO] * (n + 1 - len(re))
    im = list(im or []) + [ZERO] * (n + 1 - len(im or []))
    return [(re[i], im[i]) for i in range(n + 1)]


def cmul(A, B, n):
    out = []
    for d in range(n + 1):
        r_, i_ = ZERO, ZERO
        for i in range(d + 1):
            if i < len(A) and d - i < len(B):
                (ar, ai), (br, bi) = A[i], B[d - i]
                r_ += ar * br - ai * bi
                i_ += ar * bi + ai * br
        out.append((r_, i_))
    return out


def cadd(A, B, cb=1):
    n = max(len(A), len(B))
    A = A + [(ZERO, ZERO)] * (n - len(A)); B = B + [(ZERO, ZERO)] * (n - len(B))
    return [(A[i][0] + cb * B[i][0], A[i][1] + cb * B[i][1]) for i in range(n)]


def cscale(A, c):                              # c a complex number (cr, ci) of ring elements
    return cmul(A, [c], len(A) - 1)


def cinv(A, n):
    """1/A for A[0] = 1"""
    assert A[0] == (ONE, ZERO)
    out = [(ONE, ZERO)]
    for mdeg in range(1, n + 1):
        r_, i_ = ZERO, ZERO
        for j in range(1, mdeg + 1):
            if j < len(A):
                (ar, ai), (br, bi) = A[j], out[mdeg - j]
                r_ += ar * br - ai * bi
                i_ += ar * bi + ai * br
        out.append((-r_, -i_))
    return out


def cder(A):
    return [(A[i][0] * i, A[i][1] * i) for i in range(1, len(A))]


def cconj(A):
    return [(r_, -i_) for r_, i_ in A]


def re_(A):
    return [r_ for r_, _ in A]


def im_(A):
    return [i_ for _, i_ in A]


def real(L_):
    return [(v, ZERO) for v in L_]


a = cs([ZERO, G['a1']] + [G['a%d' % n] for n in range(2, K + 1)])
m = cs([ONE, G['pr']] + [G['nr%d' % n] for n in range(2, K + 1)], [ZERO, G['pim']] + [G['ni%d' % n] for n in range(2, K + 1)])
s = cs([G['s0']] + [G['s%d' % n] for n in range(1, K)])
one_m_ia = cs([ONE], [ZERO] + [-v for v in re_(a)[1:]])          # 1 - i a
c1 = cmul(one_m_ia, cinv(m, K), K)
lam = cmul(cder(c1), cinv(c1, K), K - 1)
k, h = real(re_(lam)), real(im_(lam))
N3 = K - 2
ka = cmul(k, a[:K], K - 1)
rhs = cadd(cadd(cscale(cder(ka), (R(2), ZERO)), cscale(cmul(k, h, N3), (R(4), ZERO))),
           cadd(cscale(cmul(cadd(cmul(k, k, N3), cmul(h, h, N3)), a, N3), (R(-4), ZERO)),
                cscale(cmul(k, s, N3), (R(-4), ZERO))))[:N3 + 1]
g = cmul(rhs, cinv(cadd([(ONE, ZERO)], cmul(a, a, N3)), N3), N3)
# normal form: k(0) = 1, h(0) = h0, g(0) = g0 -> solve for (pr, pim, a1)  (linear)
S = {nm: sp.Symbol(nm) for nm in names}
eqs = [k[0][0].as_expr() - 1, h[0][0].as_expr() - S['h0'], g[0][0].as_expr() - S['g0']]
sol = sp.solve(eqs, [S['pr'], S['pim'], S['a1']], dict=True)
assert len(sol) == 1, sol
sol = sol[0]
print('normal form solved: a1 =', sol[S['a1']], '; p =', sol[S['pr']], '+ i (', sol[S['pim']], ')')
ok_nf = (sp.simplify(sol[S['a1']] - (S['g0'] / 2 - 2 * S['h0'] + 2 * S['s0'])) == 0 and sol[S['pr']] == -1
         and sp.simplify(sol[S['pim']] - (S['h0'] - S['g0'] / 2 - 2 * S['s0'])) == 0)
print('  equal to the qexp docstring values (a1 = g0/2 - 2 h0 + 2 s0, p = -1 + i (h0 - g0/2 - 2 s0)):', ok_nf)
SUBS = [(G['a1'], R.from_expr(sol[S['a1']])), (G['pr'], R.from_expr(sol[S['pr']])),
        (G['pim'], R.from_expr(sol[S['pim']]))]


def sb(f):
    return f.compose(SUBS)


def csb(A):
    return [(sb(r_), sb(i_)) for r_, i_ in A]


a, m, c1, k, h, g = map(csb, (a, m, c1, k, h, g))
kd, hd = cder(k), cder(h)
sg = 2 if NEG else -2
re24 = cadd(cadd(cscale(cmul(k, k, N3), (R(-5), ZERO)), cscale(cmul(h, h, N3), (R(-3), ZERO))),
            cadd(cscale(kd[:N3 + 1], (R(3), ZERO)), cscale(cmul(g, a, N3), (R(sg), ZERO))))
im24 = cadd(cadd(cscale(g, (R(2), ZERO)), cscale(cmul(k, h, N3), (R(-6), ZERO))), hd[:N3 + 1])
gam3 = [(re24[i][0] * QQ(1, 24), im24[i][0] * QQ(1, 24)) for i in range(N3 + 1)]
c3 = cmul(cmul(gam3, cmul(c1, c1, N3), N3), cinv(cconj(c1[:N3 + 1]), N3), N3)
c5 = [(G['c5r'], G['c5i'])]
cm = {1: c1, 3: c3, 5: c5}

# ---------------------------------------------------------------- 3D series: dict {(i, j, l): ring element}
def padd(A, B, cb=1):
    out = dict(A)
    for kk, v in B.items():
        out[kk] = out.get(kk, ZERO) + cb * v
    return {kk: v for kk, v in out.items() if v}


def pmul(A, B, n):
    out = {}
    for (i1, j1, l1), v1 in A.items():
        d1 = i1 + j1 + l1
        for (i2, j2, l2), v2 in B.items():
            if d1 + i2 + j2 + l2 <= n:
                kk = (i1 + i2, j1 + j2, l1 + l2)
                out[kk] = out.get(kk, ZERO) + v1 * v2
    return {kk: v for kk, v in out.items() if v}


def pd(A, ax):
    out = {}
    for kk, v in A.items():
        if kk[ax]:
            k2 = list(kk); k2[ax] -= 1
            out[tuple(k2)] = v * kk[ax]
    return out


def ptr(A, n):
    return {kk: v for kk, v in A.items() if sum(kk) <= n}


# (y + i z)^m and |w|^2 as complex polynomials in (y, z): dicts {(0, j, l): (re, im)}
def wpow(mm):
    out = {}
    for l in range(mm + 1):
        c = sp.binomial(mm, l)
        ph = [(1, 0), (0, 1), (-1, 0), (0, -1)][l % 4]
        out[(0, mm - l, l)] = (R(int(c) * ph[0]), R(int(c) * ph[1]))
    return out


def r2pow(j):
    out = {(0, 0, 0): ONE}
    for _ in range(j):
        out = pmul(out, {(0, 2, 0): ONE, (0, 0, 2): ONE}, 99)
    return out


chi = {}
for mm in (1, 3, 5):
    W_ = wpow(mm)
    for j in range(0, (DEG - mm) // 2 + 1):
        amj = sp.Rational((-1) ** j * factorial(mm), 4 ** j * factorial(j) * factorial(j + mm))
        cd = cm[mm]
        for _ in range(2 * j):
            cd = cder(cd)
        R2 = r2pow(j)
        for i in range(0, DEG - mm - 2 * j + 1):
            if i >= len(cd):
                continue
            cr_, ci_ = cd[i]                       # coefficient of x^i of c_m^(2j)
            for (_, ey, ez), (wr, wi) in W_.items():
                # Re((cr + i ci)(wr + i wi)) = cr wr - ci wi
                val = cr_ * wr - ci_ * wi
                if not val:
                    continue
                for (_, ry, rz), rv in R2.items():
                    kk = (i, ey + ry, ez + rz)
                    if sum(kk) <= DEG:
                        chi[kk] = chi.get(kk, ZERO) + val * rv * QQ(int(amj.p), int(amj.q))
chi = {kk: v for kk, v in chi.items() if v}
lap = padd(padd(pd(pd(chi, 0), 0), pd(pd(chi, 1), 1)), pd(pd(chi, 2), 2))
ok0 = not ptr(lap, DEG - 2)
print('(0) Delta chi = 0 to degree 3:', ok0, ' (%.1f s)' % (time.time() - t0))
B = [pd(chi, i) for i in range(3)]                        # exact to degree 4
F = ptr(padd(padd(pmul(B[0], B[0], 4), pmul(B[1], B[1], 4)), pmul(B[2], B[2], 4)), 4)
gF = [pd(F, i) for i in range(3)]                         # exact to degree 3
Gf = padd(padd(pmul(B[0], gF[0], 3), pmul(B[1], gF[1], 3)), pmul(B[2], gF[2], 3))
gG = [pd(Gf, i) for i in range(3)]                        # exact to degree 2
Nv = [padd(pmul(gF[1], gG[2], 2), pmul(gF[2], gG[1], 2), -1), padd(pmul(gF[2], gG[0], 2), pmul(gF[0], gG[2], 2), -1),
      padd(pmul(gF[0], gG[1], 2), pmul(gF[1], gG[0], 2), -1)]
W = padd(padd(pmul(Nv[0], B[0], 2), pmul(Nv[1], B[1], 2)), pmul(Nv[2], B[2], 2))
W0 = W.get((0, 0, 0), ZERO)
print('W(0) =', W0, ' (%.1f s)' % (time.time() - t0))
assert W0 == 2 * G['g0']
W1 = {kk: v for kk, v in W.items() if sum(kk) == 1}
W2 = {kk: v for kk, v in W.items() if sum(kk) == 2}
fac = padd(padd({(0, 0, 0): W0 * W0}, {kk: -W0 * v for kk, v in W1.items()}),
           padd(pmul(W1, W1, 2), {kk: -W0 * v for kk, v in W2.items()}))
U3 = [pmul(Nv[i], fac, 2) for i in range(3)]               # W0^3 u (M31 frame), degree <= 2
W03 = W0 ** 3
co = lambda A, kk: A.get(kk, ZERO)
TS = lambda f: f.as_expr()

# (1) u_y + i u_z = m on l, orders 0..2, i.e. W0^3 [x^n] u_c = W0^3 m_n
ok1 = all(co(U3[1], (n, 0, 0)) == W03 * m[n][0] and co(U3[2], (n, 0, 0)) == W03 * m[n][1] for n in range(3))
print('(1) u_y + i u_z = m on l to order X^2 (M31 frame):', ok1)
print('    u_x = 0 on l to order 2:', all(co(U3[0], (n, 0, 0)) == ZERO for n in range(3)))

# frame map to M40
if FRAME == 'good':     # x40 = x31, y40 = -z31, z40 = y31; components (v_x, -v_z, v_y)
    mono = lambda kk: (kk[0], kk[2], kk[1]); sgnm = lambda kk: (-1) ** kk[2]
    vec = lambda V: [V[0], {kk: -v for kk, v in V[2].items()}, V[1]]
else:                   # control: x40 = x31, y40 = z31, z40 = y31
    mono = lambda kk: (kk[0], kk[2], kk[1]); sgnm = lambda kk: 1
    vec = lambda V: [V[0], V[2], V[1]]


def to40(A):            # a scalar series in M31 coordinates -> M40 coordinates (y31 = z40, z31 = -+y40)
    return {mono(kk): v * sgnm(kk) for kk, v in A.items()}


chi40 = to40(chi)
U40 = [to40(c) for c in vec(U3)]
B40 = [pd(chi40, i) for i in range(3)]
e = lambda i: tuple(1 if j == i else 0 for j in range(3))
ee = lambda i, j: tuple(int(i == l) + int(j == l) for l in range(3))
fact2 = lambda i, j: 2 if i == j else 1
Hess = [[co(chi40, ee(i, j)) * fact2(i, j) for j in range(3)] for i in range(3)]
Gu3 = [[co(U40[i], e(j)) for j in range(3)] for i in range(3)]           # W0^3 grad u(0)
h0, g0, s0 = G['h0'], G['g0'], G['s0']
Hess_nf = [[ZERO, h0, ONE], [h0, ZERO, ZERO], [ONE, ZERO, ZERO]]
Gu_nf = [[ZERO, h0 - g0 * QQ(1, 2), ONE], [2 * s0 - h0 + g0 * QQ(1, 2), ZERO, ZERO], [-ONE, ZERO, ZERO]]
ok2 = ([co(b, (0, 0, 0)) for b in B40] == [ZERO, ZERO, ONE]
       and [co(c, (0, 0, 0)) for c in U40] == [ZERO, ZERO, W03]
       and all(Hess[i][j] == Hess_nf[i][j] for i in range(3) for j in range(3))
       and all(Gu3[i][j] == W03 * Gu_nf[i][j] for i in range(3) for j in range(3)) and W0 == 2 * g0)
print('frame %s: B(0) =' % FRAME, [co(b, (0, 0, 0)) for b in B40], '; Hess chi(0) =', Hess)
print('  grad u(0) =', [[sp.factor(TS(v) / TS(W03)) for v in row] for row in Gu3])
print('(2) M40 normal form over (h0, g0, s0), W(0) = 2 g0:', ok2)
q3 = 2 * co(U40[2], (2, 0, 0)); r3 = 2 * co(U40[1], (2, 0, 0)); uxy3 = co(U40[0], (1, 1, 0))
print('  q =', sp.factor(TS(q3) / TS(W03)), '; r =', sp.factor(TS(r3) / TS(W03)),
      '; [x y] u_x =', sp.expand(TS(uxy3) / TS(W03)))
ok3 = q3 == W03 * 2 * G['nr2'] and r3 == -W03 * 2 * G['ni2']
ok4 = uxy3 == W03 * (2 * G['s1'] + 2 * G['ni2'] - 2 * s0)
print('(3) q = 2 nr2 and r = -2 ni2 (nr2 = q/2, ni2 = -r/2), (h0, g0, s0) and all line unknowns symbolic:', ok3)
print('(4) [x y] u_x = 2 s1 + 2 ni2 - 2 s0:', ok4)
print('ALL (frame %s, NEG=%d): %s   (%.1f s)' % (FRAME, NEG, ok_nf and ok0 and ok1 and ok2 and ok3 and ok4,
                                                time.time() - t0))
