# Last updated 2026-11-27 15:42 by the referee of X55 (Claude Opus 5.5)
"""Referee of X55: independent re-check of the projected ranks at M36's two certified stage-9 jets.

Own engine, written from the guide's Definition 4.1 (not M36's jetsys or cert9): unknowns chi (degree 1..9) and
u (degree 0..8), all 765 equations
    [Lap chi]_d, [div u]_d, [[u, grad chi]_i]_d (d <= 7),   [u.grad chi - 1]_d (d <= 8),
the axis-type normal form (B(0) = u(0) = e_z, chi_yz = 0, chi_xz = 1), and its own row choice.

Logic. M36 Theorems 4, 4' (ACCEPTED) give a root y* of the stage-9 system within 1e-40 lam^(lev-1) of the stored jet
(cert9's scaled box) and, with M36 Prop. 3, that the stage-9 set near y* is a 26-dimensional analytic manifold T.
This script encloses the full 765 x 706 Jacobian J on a box of radius 1.01e-40 lam^8 around the stored jet (it
contains cert9's box), picks 680 rows R and the 26 parameter columns F, and solves J[R, C] U = -J[R, F] in ball
arithmetic (C = the other 680 columns). Success proves J[R, C] invertible at y*, so rank J(y*) >= 680; with
dim T = 26 this gives T_y* = ker J(y*) = graph of U over the parameters. The second jet (P, T, u11, u12, u21) and
(d, W, x) (d = det Hess_perp psi from grad psi = B x u, W = B.(grad F x grad G), F = |B|^2, G = B.grad F, x = P + u11)
are differentiated along that graph by forward-mode arithmetic from their definitions, and 3 x 3 minors are enclosed.

usage: ref_rank.py jet.json frozen.json|own     (frozen.json: labels of the 26 parameters, e.g. cert9's)
"""
import itertools
import json
import sys
import time

import numpy as np
import scipy.linalg as sla
from flint import arb, arb_mat, ctx

ctx.prec = 320
L = 9
E = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
t0 = time.time()


def monos(dmin, dmax):
    return [m for d in range(dmin, dmax + 1) for m in itertools.product(range(d + 1), repeat=3) if sum(m) == d]


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def sub(a, b):
    c = (a[0] - b[0], a[1] - b[1], a[2] - b[2])
    return c if min(c) >= 0 else None


def deriv(p, k):
    out = {}
    for m, c in p.items():
        if m[k]:
            out[sub(m, E[k])] = c * m[k]
    return out


def mul(p, q, dmax):
    out = {}
    for a, ca in p.items():
        for b, cb in q.items():
            m = add(a, b)
            if sum(m) <= dmax:
                out[m] = out[m] + ca * cb if m in out else ca * cb
    return out


# ------------------------------------------------------------------ the jet and the normal form
src, fz = sys.argv[1], sys.argv[2]
D = json.load(open(src))
assert D['L'] == L
key = lambda s: tuple(int(v) for v in s.split(','))
cols = [('chi', m) for m in monos(1, L)] + [('u', c, m) for c in range(3) for m in monos(0, L - 1)]
FIXED = {('chi', (1, 0, 0)): 0, ('chi', (0, 1, 0)): 0, ('chi', (0, 0, 1)): 1, ('chi', (0, 1, 1)): 0,
         ('chi', (1, 0, 1)): 1, ('u', 0, (0, 0, 0)): 0, ('u', 1, (0, 0, 0)): 0, ('u', 2, (0, 0, 0)): 1}
val = {}
for k_, v in D['chi'].items():
    val[('chi', key(k_))] = v
for c in range(3):
    for k_, v in D['u'][c].items():
        val[('u', c, key(k_))] = v
assert set(val) == set(cols) and len(cols) == 714
free = [c for c in cols if c not in FIXED]
assert len(free) == 706
lev = lambda c: sum(c[-1]) + (0 if c[0] == 'chi' else 1)
# dilation scale lam as in M36 (a definition: log-linear fit of the largest coefficient per level)
Xf = {c: float(FIXED[c]) if c in FIXED else float(val[c]) for c in cols}
prof = [max(abs(Xf[c]) for c in cols if lev(c) == n) for n in range(2, L + 1)]
lam = float(np.exp(np.polyfit(np.arange(2, L + 1) - 1, np.log(prof), 1)[0]))
R = 1.01e-40 * lam ** 8
print('lam = %.10f, box radius %.3e on all 706 free coefficients' % (lam, R))


def ball(c, radius):
    if c in FIXED:
        return arb(FIXED[c])
    return arb(val[c]) + arb(0, radius) if radius is not None else arb(val[c])


def polys(radius):
    chi = {c[1]: ball(c, radius) for c in cols if c[0] == 'chi'}
    u = [{c[2]: ball(c, radius) for c in cols if c[0] == 'u' and c[1] == i} for i in range(3)]
    return chi, u


# ------------------------------------------------------------------ rows
rows = [('lap', m) for m in monos(0, L - 2)] + [('div', m) for m in monos(0, L - 2)] + \
       [('br', i, m) for i in range(3) for m in monos(0, L - 2)] + [('dot', m) for m in monos(0, L - 1)]
rowpos = {r: j for j, r in enumerate(rows)}
assert len(rows) == 765
rlev = np.array([sum(r[-1]) + (1 if r[0] == 'dot' else 2) for r in rows])


def residual(chi, u):
    res = {}
    lap = {}
    for k in range(3):
        for m, c in deriv(deriv(chi, k), k).items():
            lap[m] = lap[m] + c if m in lap else c
    div = {}
    for k in range(3):
        for m, c in deriv(u[k], k).items():
            div[m] = div[m] + c if m in div else c
    g = [deriv(chi, k) for k in range(3)]
    for m in monos(0, L - 2):
        res[('lap', m)] = lap.get(m, arb(0))
        res[('div', m)] = div.get(m, arb(0))
    for i in range(3):
        br = {}
        for k in range(3):
            for m, c in mul(u[k], deriv(g[i], k), L - 2).items():
                br[m] = br[m] + c if m in br else c
            for m, c in mul(g[k], deriv(u[i], k), L - 2).items():
                br[m] = br[m] - c if m in br else -c
        for m in monos(0, L - 2):
            res[('br', i, m)] = br.get(m, arb(0))
    dot = {}
    for k in range(3):
        for m, c in mul(u[k], g[k], L - 1).items():
            dot[m] = dot[m] + c if m in dot else c
    dot[(0, 0, 0)] = dot.get((0, 0, 0), arb(0)) - 1
    for m in monos(0, L - 1):
        res[('dot', m)] = dot.get(m, arb(0))
    return res


chi0, u0 = polys(None)
res0 = residual(chi0, u0)
print('own engine, residual at the stored jet: max |R| = %.3e over %d equations (%.0f s)'
      % (max(float(abs(v).upper()) for v in res0.values()), len(res0), time.time() - t0), flush=True)


# ------------------------------------------------------------------ Jacobian on the box (exact derivative of a bilinear system)
def jacobian(chi, u):
    g = [deriv(chi, k) for k in range(3)]
    gg = [[deriv(g[i], k) for k in range(3)] for i in range(3)]
    du = [[deriv(u[i], k) for k in range(3)] for i in range(3)]
    J = {}

    def acc(r, j, v):
        if r in rowpos:
            J[(rowpos[r], j)] = J[(rowpos[r], j)] + v if (rowpos[r], j) in J else v
    for j, c in enumerate(free):
        if c[0] == 'chi':
            m = c[1]
            xm = {m: arb(1)}
            for k in range(3):
                q = deriv(deriv(xm, k), k)
                for mm, v in q.items():
                    acc(('lap', mm), j, v)
            dx = [deriv(xm, k) for k in range(3)]
            for i in range(3):
                for k in range(3):
                    for mm, v in mul(u[k], deriv(dx[i], k), L - 2).items():
                        acc(('br', i, mm), j, v)
                    for mm, v in mul(dx[k], du[i][k], L - 2).items():
                        acc(('br', i, mm), j, -v)
            for k in range(3):
                for mm, v in mul(u[k], dx[k], L - 1).items():
                    acc(('dot', mm), j, v)
        else:
            ci, m = c[1], c[2]
            xm = {m: arb(1)}
            for mm, v in deriv(xm, ci).items():
                acc(('div', mm), j, v)
            for i in range(3):
                for mm, v in mul(xm, gg[i][ci], L - 2).items():      # x^m d_ci d_i chi
                    acc(('br', i, mm), j, v)
            for k in range(3):                                       # - (grad chi . grad x^m), component ci only
                for mm, v in mul(g[k], deriv(xm, k), L - 2).items():
                    acc(('br', ci, mm), j, -v)
            for mm, v in mul(xm, g[ci], L - 1).items():
                acc(('dot', mm), j, v)
    return J


chiB, uB = polys(R)
Jd = jacobian(chiB, uB)
print('Jacobian on the box: %d non-zero entries (%.0f s)' % (len(Jd), time.time() - t0), flush=True)
# self-check: the system is bilinear in (chi, u) with no product of a coefficient with itself, so a unit step in one
# coordinate changes the residual by exactly that column of J; test every 7th column
nbad = 0
for j in range(0, len(free), 7):
    c = free[j]
    chi1, u1 = dict(chi0), [dict(p) for p in u0]
    if c[0] == 'chi':
        chi1[c[1]] = chi1[c[1]] + 1
    else:
        u1[c[1]][c[2]] = u1[c[1]][c[2]] + 1
    r1 = residual(chi1, u1)
    for r in rows:
        if not abs(r1[r] - res0[r] - Jd.get((rowpos[r], j), arb(0))) < 1e-30:
            nbad += 1
print('Jacobian self-check against residual differences (%d columns): %d mismatches' % (len(range(0, len(free), 7)), nbad))
if nbad:
    sys.exit(3)
nfree = len(free)
cs = np.array([lam ** (lev(c) - 1.0) for c in free])
rs = lam ** (-(rlev - 1.0))
Jm = np.zeros((765, nfree))
for (r, j), v in Jd.items():
    Jm[r, j] = float(v.mid())
Js = rs[:, None] * Jm * cs[None, :]
sv = np.linalg.svd(Js, compute_uv=False)
print('scaled float Jacobian: s_680/s_1 = %.2e, s_681/s_1 = %.2e' % (sv[679] / sv[0], sv[680] / sv[0]))

# ------------------------------------------------------------------ parameters F, rows, columns
if fz == 'own':
    _, _, piv = sla.qr(Js, pivoting=True, mode='economic')
    Fidx = sorted(int(j) for j in piv[680:])
    print('own parameter choice (last 26 pivots of QR on the scaled Jacobian)')
else:
    lab = json.load(open(fz))['frozen']
    want = [('chi', tuple(x[1])) if x[0] == 'chi' else ('u', x[1], tuple(x[2])) for x in lab]
    Fidx = sorted(free.index(w) for w in want)
    print('parameters: the 26 labels of', fz)
Cidx = [j for j in range(nfree) if j not in set(Fidx)]
_, _, rpiv = sla.qr(Js[:, Cidx].T, pivoting=True, mode='economic')
Ridx = sorted(int(r) for r in rpiv[:680])
print('rows: 680 of 765 by QR pivoting; square block cond (float, scaled) %.2e' % np.linalg.cond(Js[np.ix_(Ridx, Cidx)]))
rsa = [arb(float(rs[r])) for r in Ridx]
csa = [arb(float(c)) for c in cs]
M = arb_mat(680, 680)
Bm = arb_mat(680, 26)
cpos = {j: k for k, j in enumerate(Cidx)}
fpos = {j: k for k, j in enumerate(Fidx)}
rpos = {r: k for k, r in enumerate(Ridx)}
for (r, j), v in Jd.items():
    if r not in rpos:
        continue
    if j in cpos:
        M[rpos[r], cpos[j]] = v * rsa[rpos[r]] * csa[j]
    else:
        Bm[rpos[r], fpos[j]] = -v * rsa[rpos[r]] * csa[j]
try:
    Us = M.solve(Bm, algorithm='precond')
except ZeroDivisionError:
    print('INCONCLUSIVE: ball solve failed (block not certified invertible)')
    sys.exit(3)
print('ball solve of the 680 x 680 block: certified invertible (%.0f s)' % (time.time() - t0), flush=True)
# tangent matrix in actual units: dX_j / d(scaled parameter b_k), b_k = a_k / cs_k
Tm = {}
for j in range(nfree):
    if j in cpos:
        Tm[j] = [Us[cpos[j], k] * csa[j] for k in range(26)]
    else:
        Tm[j] = [arb(1) * csa[j] if k == fpos[j] else arb(0) for k in range(26)]
maxrad = max(float(Us[i, k].rad()) for i in range(680) for k in range(26))
print('max radius of the scaled tangent entries: %.2e' % maxrad)


# ------------------------------------------------------------------ forward-mode arithmetic on the tangent space
class Dl:
    __slots__ = ('v', 'g')

    def __init__(self, v, g):
        self.v, self.g = v, g

    def __add__(s, o):
        o = o if isinstance(o, Dl) else Dl(arb(o), [arb(0)] * 26)
        return Dl(s.v + o.v, [a + b for a, b in zip(s.g, o.g)])
    __radd__ = __add__

    def __neg__(s):
        return Dl(-s.v, [-a for a in s.g])

    def __sub__(s, o):
        return s + (-o if isinstance(o, Dl) else Dl(arb(-o), [arb(0)] * 26))

    def __mul__(s, o):
        if not isinstance(o, Dl):
            return Dl(s.v * o, [a * o for a in s.g])
        return Dl(s.v * o.v, [s.v * b + o.v * a for a, b in zip(s.g, o.g)])
    __rmul__ = __mul__


def coord(c):
    if c in FIXED:
        return Dl(arb(FIXED[c]), [arb(0)] * 26)
    j = free.index(c)
    return Dl(ball(c, R), Tm[j])


def dpoly(p, dmax):
    return {m: c for m, c in p.items() if sum(m) <= dmax}


def dmul(p, q, dmax):
    out = {}
    for a, ca in p.items():
        for b, cb in q.items():
            m = add(a, b)
            if sum(m) <= dmax:
                out[m] = out[m] + ca * cb if m in out else ca * cb
    return out


def dderiv(p, k):
    return {sub(m, E[k]): c * m[k] for m, c in p.items() if m[k]}


chiD = {c[1]: coord(c) for c in cols if c[0] == 'chi' and sum(c[1]) <= 3}
uD = [{c[2]: coord(c) for c in cols if c[0] == 'u' and c[1] == i and sum(c[2]) <= 2} for i in range(3)]
B = [dderiv(chiD, k) for k in range(3)]                          # degree <= 2
F = {}
for k in range(3):
    for m, c in dmul(B[k], B[k], 2).items():
        F[m] = F[m] + c if m in F else c
gF = [dderiv(F, k) for k in range(3)]                           # degree <= 1
G = {}
for k in range(3):
    for m, c in dmul(B[k], gF[k], 1).items():
        G[m] = G[m] + c if m in G else c
at0 = lambda p: p.get((0, 0, 0), Dl(arb(0), [arb(0)] * 26))
b0 = [at0(B[k]) for k in range(3)]
nF = [at0(gF[k]) for k in range(3)]
nG = [at0(dderiv(G, k)) for k in range(3)]
cr = [nF[1] * nG[2] - nF[2] * nG[1], nF[2] * nG[0] - nF[0] * nG[2], nF[0] * nG[1] - nF[1] * nG[0]]
W = b0[0] * cr[0] + b0[1] * cr[1] + b0[2] * cr[2]
# grad psi = B x u to degree 1; Hess_perp psi = d/dx, d/dy of its x, y components at 0
Bl = [dpoly(B[k], 1) for k in range(3)]
ul = [dpoly(uD[k], 1) for k in range(3)]
X = [{}, {}, {}]
for i, (a, b) in enumerate([(1, 2), (2, 0), (0, 1)]):
    p1, p2 = dmul(Bl[a], ul[b], 1), dmul(Bl[b], ul[a], 1)
    X[i] = {m: p1.get(m, Dl(arb(0), [arb(0)] * 26)) - p2.get(m, Dl(arb(0), [arb(0)] * 26)) for m in set(p1) | set(p2)}
Qxx = X[0].get((1, 0, 0), Dl(arb(0), [arb(0)] * 26))
Qxy = X[0].get((0, 1, 0), Dl(arb(0), [arb(0)] * 26))
Qyx = X[1].get((1, 0, 0), Dl(arb(0), [arb(0)] * 26))
Qyy = X[1].get((0, 1, 0), Dl(arb(0), [arb(0)] * 26))
dQ = Qxx * Qyy - Qxy * Qyx
P = coord(('chi', (0, 2, 0))) * 2
T = coord(('chi', (1, 1, 0))) * (-1)
u11, u12, u21 = coord(('u', 0, (1, 0, 0))), coord(('u', 0, (0, 1, 0))), coord(('u', 1, (1, 0, 0)))
x = P + u11
print('from the definitions: W(0) = %s, det Hess_perp psi = %s, Q_xy - Q_yx = %s'
      % (W.v.str(15), dQ.v.str(15), (Qxy.v - Qyx.v).str(3)))
y = T + u12
print('formula checks: W + 4 (T + u12) = %s, d + (T+u12)(T+u21) + (P+u11)^2 = %s'
      % ((W.v + 4 * y.v).str(3), (dQ.v + y.v * (T.v + u21.v) + x.v ** 2).str(3)))


def minor3(rowsD, names, colsel=None):
    Mf = np.array([[float(g.mid()) for g in r.g] for r in rowsD])
    if colsel is None:
        rr = sla.qr(Mf.T, pivoting=True)[2][:3]
        cc = sla.qr(Mf[rr], pivoting=True)[2][:3]
    else:
        rr, cc = colsel
    det = arb_mat([[rowsD[i].g[j] for j in cc] for i in rr]).det()
    sv_ = np.linalg.svd(Mf / np.abs(Mf).max(), compute_uv=False)
    return [names[i] for i in rr], [int(c) for c in cc], det, sv_


qn = ['P', 'T', 'u11', 'u12', 'u21']
qD = [P, T, u11, u12, u21]
Flab = [free[j] for j in Fidx]
rr, cc, det, sv_ = minor3(qD, qn)
print('second jet: rows %s, parameter columns %s, minor %s' % (rr, [Flab[c] for c in cc], det.str(12)))
print('  normalised singular values of the 5 x 26 derivative: %s' % ' '.join('%.2e' % s for s in sv_))
print('  CERTIFIED rank >= 3' if abs(det) > 0 else '  INCONCLUSIVE')
ok1 = abs(det) > 0
cval = dQ.v ** 3 / W.v ** 2
dc = Dl(cval, [cval * (3 * a / dQ.v - 2 * b / W.v) for a, b in zip(dQ.g, W.g)])
inv = [dc, x, W]
rr, cc, det2, sv2 = minor3(inv, ['c', 'x', 'W'])
print('(c, x, W): rows %s, parameter columns %s, minor %s' % (rr, [Flab[c] for c in cc], det2.str(12)))
print('  normalised singular values of the 3 x 26 derivative: %s' % ' '.join('%.2e' % s for s in sv2))
ok2 = abs(det2) > 0
print('  CERTIFIED (c, x, W) rank 3, hence (c, x~, y~) rank 3 (y = -W/4 at kappa = 1)' if ok2 else '  INCONCLUSIVE')
# compare with X55's (c, x, y) minor at its columns: y = T + u12
# X55's columns are M36 column indices (jetsys order: chi by degree 1..9, then u_0, u_1, u_2 by degree 0..8,
# inside a degree by decreasing x-, then y-exponent); argv[3] = those indices, argv[4] = X55's row names, in order
yD = T + u12
cx = Dl(cval, [cval * (3 * a / dQ.v - 2 * b / yD.v) for a, b in zip(dQ.g, yD.g)])
if len(sys.argv) > 3:
    m36mon = lambda a, b: [(i, j, d - i - j) for d in range(a, b + 1) for i in range(d, -1, -1) for j in range(d - i, -1, -1)]
    m36cols = [('chi', m) for m in m36mon(1, L)] + [('u', c_, m) for c_ in range(3) for m in m36mon(0, L - 1)]
    want = [m36cols[i] for i in json.loads(sys.argv[3])]
    ccx = [Flab.index(w) for w in want]
    rows_q = [qn.index(n) for n in json.loads(sys.argv[4])]
    dq = arb_mat([[qD[i].g[j] for j in ccx] for i in rows_q]).det()
    dcxy = arb_mat([[r.g[j] for j in ccx] for r in (cx, x, yD)]).det()
    print('at X55\'s columns %s: second-jet minor rows %s = %s; (c, x, y) minor = %s'
          % (want, json.loads(sys.argv[4]), dq.str(14), dcxy.str(14)))
print('done (%.0f s)' % (time.time() - t0))
sys.exit(0 if ok1 and ok2 else 3)
