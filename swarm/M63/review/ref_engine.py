"""Referee's independent exact check (M63 review): the stage-10 columns of the five free directions of an invariant
stage-9 fibre, computed from the definitions over Q with (h, g, s), the invariant 3-jet AND the invariant 4-jet
symbolic (python-flint fmpq_mpoly; no code of M16/M21/M40/M63).

System: chi harmonic, B = grad chi, div u = 0, [u, B] = (u.grad)B - (B.grad)u = 0, u.B = 1.
Stage-L condition on Z_(L-1) (M18 Lemma 1): Phi_(L-4) = Delta [u.grad |B|^2]_(L-2).
Background: invariant jet through level 4 in axis-type normal form: chi = z + h x y + x z + chi3 + chi4,
u = e_z + (u12 y + z, u21 x, -x) + u2 + u3, u12 = h - g/2, u21 = 2s - h + g/2; levels 3, 4 = particular + kernel
with symbolic kernel coordinates a0..a3 (level 3), c0..c4 (level 4).
Direction X0: level 7 part F7 = (2h+s) g(Im z^7) - s s(Re z^7); level-8 part = particular solution of the linearised
level-8 equations + a level-8 stream that kills the z-free rows of the linearised stage-9 condition; level-9 part =
particular solution of the linearised level-9 equations (consistency asserted).  Then the column D Phi_6[X0].
Also G, SH, SB, K, F8 (level 8; level-9 response) for comparison.
usage (repository root): .venv/bin/python swarm/M63/review/ref_engine.py      (2 s)
Written 2026-11-21 by the referee of M63 (Claude Opus 5.5).
"""
import sys, time
from fractions import Fraction
from flint import fmpq_mpoly_ctx, fmpq_mat, fmpq, Ordering

t0 = time.time()
PAR = ['h', 'g', 's'] + ['a%d' % i for i in range(4)] + ['c%d' % i for i in range(5)]
VARS = ['x', 'y', 'z'] + PAR
ctx = fmpq_mpoly_ctx.get(VARS, Ordering.lex)
G_ = ctx.gens()
x, y, z = G_[0], G_[1], G_[2]
h, g, s = G_[3], G_[4], G_[5]
A3 = G_[6:10]
C4 = G_[10:15]
NV = len(VARS)
ZERO = ctx.from_dict({})
ONE = ctx.from_dict({(0,) * NV: 1})


def cst(c):
    c = Fraction(c)
    return ctx.from_dict({(0,) * NV: fmpq(c.numerator, c.denominator)}) if c else ZERO


def D(f, i):
    return f.derivative(i)


def grad(f):
    return [D(f, 0), D(f, 1), D(f, 2)]


def lap(f):
    return D(D(f, 0), 0) + D(D(f, 1), 1) + D(D(f, 2), 2)


def adv(a, b):
    return [a[0] * D(b[i], 0) + a[1] * D(b[i], 1) + a[2] * D(b[i], 2) for i in range(3)]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def bysp(f):
    """dict (a,b,c) -> coefficient polynomial in the parameters"""
    out = {}
    for e, c in f.to_dict().items():
        m = e[:3]
        pe = (0, 0, 0) + tuple(e[3:])
        out.setdefault(m, {})[pe] = c
    return {m: ctx.from_dict(d) for m, d in out.items()}


def deg_part(f, d):
    return ctx.from_dict({e: c for e, c in f.to_dict().items() if e[0] + e[1] + e[2] == d})


def mon(m):
    return ctx.from_dict({tuple(m) + (0,) * (NV - 3): 1})


def mons(d):
    return [(a, b, d - a - b) for a in range(d, -1, -1) for b in range(d - a, -1, -1)]


def inv_mons(d, odd):
    """invariant monomials: chi, u_x: b + c odd; u_y, u_z: b + c even"""
    return [m for m in mons(d) if ((m[1] + m[2]) % 2 == 1) == odd]


# ---------------------------------------------------------------- the linearised operator at a background
def Lin(bg, d_chi, d_u):
    chi, u = bg
    B = grad(chi)
    dB = grad(d_chi)
    br = [p - q + r - t for p, q, r, t in zip(adv(d_u, B), adv(B, d_u), adv(u, dB), adv(dB, u))]
    return {'lap': lap(d_chi), 'div': D(d_u[0], 0) + D(d_u[1], 1) + D(d_u[2], 2),
            'br0': br[0], 'br1': br[1], 'br2': br[2], 'dot': dot(d_u, B) + dot(u, dB)}


def rows_at(res, n):
    """the level-n rows of a residual dict: lap/div/br at degree n-2, dot at degree n-1 -> {(name, monomial): poly}"""
    out = {}
    for nm, f in res.items():
        d = n - 1 if nm == 'dot' else n - 2
        for m, c in bysp(deg_part(f, d)).items():
            if not c.is_zero():
                out[(nm, m)] = c
    return out


BG1 = (z, [ZERO, ZERO, ONE])          # level 1 only: the symbol


class Level:
    """the symbol at level n restricted to invariant unknowns: rref once, then solve with polynomial right-hand sides"""

    def __init__(self, n):
        self.n = n
        self.unk = [('chi', m) for m in inv_mons(n, True)] + [('u0', m) for m in inv_mons(n - 1, True)] \
            + [('u1', m) for m in inv_mons(n - 1, False)] + [('u2', m) for m in inv_mons(n - 1, False)]
        cols = []
        rowkeys = {}
        for nm, m in self.unk:
            if nm == 'chi':
                r = rows_at(Lin(BG1, mon(m), [ZERO] * 3), n)
            else:
                du = [ZERO] * 3
                du[int(nm[1])] = mon(m)
                r = rows_at(Lin(BG1, ZERO, du), n)
            for k, c in r.items():
                assert c.is_constant()
                rowkeys.setdefault(k, len(rowkeys))
            cols.append(r)
        self.rowkeys = rowkeys
        nr, nc = len(rowkeys), len(self.unk)
        Mx = fmpq_mat(nr, nc + nr)
        for j, r in enumerate(cols):
            for k, c in r.items():
                Mx[rowkeys[k], j] = c.to_dict()[(0,) * NV]
        for i in range(nr):
            Mx[i, nc + i] = 1
        R, rk = Mx.rref()
        self.piv = []
        self.left = []          # left-kernel rows (consistency conditions)
        for i in range(nr):
            j = next((j for j in range(nc + nr) if R[i, j] != 0), None)
            if j is None:
                continue
            if j < nc:
                self.piv.append((i, j))
            else:
                self.left.append(i)
        self.R, self.nr, self.nc = R, nr, nc
        self.rank = len(self.piv)
        # kernel basis (free columns)
        pivcols = {j for i, j in self.piv}
        self.free = [j for j in range(nc) if j not in pivcols]

    def solve(self, rhs):
        """X with Sigma X = rhs (rhs: {(name, monomial): poly}); asserts consistency; returns (d_chi, d_u)"""
        for k in rhs:
            assert k in self.rowkeys, ('row outside the symbol rows', k)
        vec = [ZERO] * self.nr
        for k, c in rhs.items():
            vec[self.rowkeys[k]] = c
        nc, nr, R = self.nc, self.nr, self.R

        def comb(i):
            acc = ZERO
            for k in range(nr):
                e = R[i, nc + k]
                if e != 0 and not vec[k].is_zero():
                    acc = acc + vec[k] * ctx.from_dict({(0,) * NV: e})
            return acc
        for i in self.left:
            assert comb(i).is_zero(), 'inconsistent level-%d system' % self.n
        xs = [ZERO] * nc
        for i, j in self.piv:
            xs[j] = comb(i)
        return self.assemble(xs)

    def assemble(self, xs):
        d_chi = ZERO
        d_u = [ZERO] * 3
        for (nm, m), v in zip(self.unk, xs):
            if v.is_zero():
                continue
            if nm == 'chi':
                d_chi = d_chi + v * mon(m)
            else:
                i = int(nm[1])
                d_u[i] = d_u[i] + v * mon(m)
        return d_chi, d_u

    def kernel(self, params):
        """general kernel element with the given parameter polynomials as free coordinates"""
        assert len(params) == len(self.free), (len(params), len(self.free))
        nc, R = self.nc, self.R
        xs = [ZERO] * nc
        for t, j in zip(params, self.free):
            xs[j] = xs[j] + t
            for i, jp in self.piv:
                e = R[i, j]
                if e != 0:
                    xs[jp] = xs[jp] - t * ctx.from_dict({(0,) * NV: e})
        return self.assemble(xs)


# ---------------------------------------------------------------- background through level 4
u12 = h - cst(Fraction(1, 2)) * g
u21 = cst(2) * s - h + cst(Fraction(1, 2)) * g
chi = z + h * x * y + x * z
u = [u12 * y + z, u21 * x, ONE - x]
LV = {}
for n, prm in ((3, A3), (4, C4)):
    LV[n] = Level(n)
    # the background's own level-n residual: evaluate the equations themselves (not linearised)
    B = grad(chi)
    br = [p - q for p, q in zip(adv(u, B), adv(B, u))]
    res = {'lap': lap(chi), 'div': D(u[0], 0) + D(u[1], 1) + D(u[2], 2), 'br0': br[0], 'br1': br[1], 'br2': br[2],
           'dot': dot(u, B) - ONE}
    rhs = {k: -c for k, c in rows_at(res, n).items()}
    pc, pu = LV[n].solve(rhs)
    kc, ku = LV[n].kernel(list(prm))
    chi = chi + pc + kc
    u = [u[i] + pu[i] + ku[i] for i in range(3)]
    print('level %d: %d invariant unknowns, rank %d, kernel %d (%.1fs)' % (n, LV[n].nc, LV[n].rank, len(LV[n].free),
                                                                       time.time() - t0), flush=True)
# check: all equations of levels <= 4 hold identically
B = grad(chi)
br = [p - q for p, q in zip(adv(u, B), adv(B, u))]
res = {'lap': lap(chi), 'div': D(u[0], 0) + D(u[1], 1) + D(u[2], 2), 'br0': br[0], 'br1': br[1], 'br2': br[2],
       'dot': dot(u, B) - ONE}
for n in (1, 2, 3, 4):
    assert not rows_at(res, n), 'background fails at level %d' % n
BG = (chi, u)
print('background through level 4: all equations of levels <= 4 hold identically (%.1fs)' % (time.time() - t0), flush=True)
cf = bysp(chi)
cu = [bysp(c) for c in u]
q_ = cst(2) * cu[2].get((2, 0, 0), ZERO)
uy_x2 = cu[1].get((2, 0, 0), ZERO)
ux_xy = cu[0].get((1, 1, 0), ZERO)
chi_x2y = cf.get((2, 1, 0), ZERO)
print('q = 2[x^2]u_z = %s;  [x^2]u_y = %s;  [xy]u_x = %s;  [x^2y]chi = %s' % (q_, uy_x2, ux_xy, chi_x2y), flush=True)

F = dot(B, B)


def dPsi_part(d_chi, d_u, k):
    """[D Psi(bg)[d]]_k = Delta [d_u . grad F + u . grad(2 B . grad d_chi)]_(k+2)"""
    e = dot(d_u, grad(F)) + dot(u, grad(cst(2) * dot(B, grad(d_chi))))
    return bysp(lap(deg_part(e, k + 2)))


def stream(psi):
    return ZERO, [D(psi, 1), -D(psi, 0), ZERO]


def gel(f):
    return f, [ZERO] * 3


def kkel(k):
    return z * k, [z * D(k, 0), z * D(k, 1), -k]


def add(*els):
    c = ZERO
    w = [ZERO] * 3
    for wt, (a, b) in els:
        c = c + wt * a
        w = [w[i] + wt * b[i] for i in range(3)]
    return c, w


def ReIm(n):
    re, im = ZERO, ZERO
    from math import comb
    for j in range(n + 1):
        t = cst(comb(n, j)) * x ** (n - j) * y ** j
        if j % 4 == 0:
            re = re + t
        elif j % 4 == 1:
            im = im + t
        elif j % 4 == 2:
            re = re - t
        else:
            im = im - t
    return re, im


def is_kernel(el, n):
    return not rows_at(Lin(BG1, el[0], el[1]), n)


LV[8] = Level(8)
LV[9] = Level(9)
print('levels 8, 9: symbols factored (%.1fs)' % (time.time() - t0), flush=True)


def respond(el, n, compensate):
    """complete a level-n direction el (in the level-n symbol kernel) to a tangent direction through level n+2 (levels
    n+1, n+2 responses); compensate: kill the z-free rows of the stage-(n+2) condition by a level-(n+1) stream"""
    assert is_kernel(el, n)
    d_chi, d_u = el
    out = [el]
    for m in range(n + 1, 10):
        rhs = {k: -c for k, c in rows_at(Lin(BG, d_chi, d_u), m).items()}
        pc, pu = LV[m].solve(rhs)
        d_chi = d_chi + pc
        d_u = [d_u[i] + pu[i] for i in range(3)]
        if m == n + 1 and compensate:
            # stage-(n+2) condition (degree n-2) of the direction so far; its z-free part is killed by a stream psi
            # at level n+1: T(s(psi)) = 2 d_y Lap_2 psi (M18 Remark 2 at B0 = u0 = e_z; checked below)
            ph = dPsi_part(d_chi, d_u, n - 2)
            ztype = {mm: c for mm, c in ph.items() if mm[2] > 0 and not c.is_zero()}
            assert not ztype, ('stage-%d z-type rows of the direction do not vanish' % (n + 2), list(ztype))
            # solve 2 d_y Lap_2 psi = -R with psi = sum of t_j x^(n+1-j) y^j, j even, via linear algebra over the
            # parameter polynomial ring (constant matrix)
            R_ = {mm: c for mm, c in ph.items() if not c.is_zero()}
            cand = [(n + 1 - j, j, 0) for j in range(0, n + 2, 2)]
            colsT = []
            keys = {}
            for mm in cand:
                ps = mon(mm)
                T_ = bysp(cst(2) * D(D(D(ps, 0), 0) + D(D(ps, 1), 1), 1))
                for k, c in T_.items():
                    keys.setdefault(k, len(keys))
                colsT.append(T_)
            for k in R_:
                keys.setdefault(k, len(keys))
            nr_, nc_ = len(keys), len(cand)
            Mx = fmpq_mat(nr_, nc_ + nr_)
            for j, T_ in enumerate(colsT):
                for k, c in T_.items():
                    Mx[keys[k], j] = c.to_dict()[(0,) * NV]
            for i in range(nr_):
                Mx[i, nc_ + i] = 1
            Rr, rk = Mx.rref()
            vec = [ZERO] * nr_
            for k, c in R_.items():
                vec[keys[k]] = -c
            psi = ZERO
            for i in range(nr_):
                j = next((j for j in range(nc_ + nr_) if Rr[i, j] != 0), None)
                if j is None:
                    continue
                acc = ZERO
                for k in range(nr_):
                    e = Rr[i, nc_ + k]
                    if e != 0 and not vec[k].is_zero():
                        acc = acc + vec[k] * ctx.from_dict({(0,) * NV: e})
                if j >= nc_:
                    assert acc.is_zero(), 'stream compensation impossible'
                else:
                    psi = psi + acc * mon(cand[j])
            sc, su = stream(psi)
            assert is_kernel((sc, su), n + 1)
            d_chi = d_chi + sc
            d_u = [d_u[i] + su[i] for i in range(3)]
            ph2 = dPsi_part(d_chi, d_u, n - 2)
            assert all(c.is_zero() for c in ph2.values()), 'stage-(n+2) column not killed'
    # check every linearised equation of levels n..9 for the completed direction
    for m in range(n, 10):
        assert not rows_at(Lin(BG, d_chi, d_u), m), 'linearised level %d violated' % m
    return d_chi, d_u


def column(d):
    return {m: c for m, c in dPsi_part(d[0], d[1], 6).items() if not c.is_zero()}


# ---------------------------------------------------------------- H1 at n = 9 against the formula
re8, im8 = ReIm(8)
re9, im9 = ReIm(9)
ok = True
for j in range(0, 10, 2):
    ps = mon((9 - j, j, 0))
    col = dPsi_part(*stream(ps), 6)
    want = bysp(cst(2) * D(D(D(ps, 0), 0) + D(D(ps, 1), 1), 1))
    ok &= all((col.get(m, ZERO) - want.get(m, ZERO)).is_zero() for m in set(col) | set(want))
colg = dPsi_part(*gel(im9), 6)
ok &= all(c.is_zero() for c in colg.values())
colk = dPsi_part(*kkel(re8), 6)
wantk = bysp(cst(8) * (h + s) * D(D(re8, 0), 1))
ok &= all((colk.get(m, ZERO) - wantk.get(m, ZERO)).is_zero() for m in set(colk) | set(wantk))
print('H1 at n = 9 (T(s psi) = 2 d_y Lap psi, T(g) = 0, T(kk) = 8(h+s) k_xy, background through level 4): %s (%.1fs)'
      % (ok, time.time() - t0), flush=True)

ZT = [(5, 0, 1), (3, 2, 1), (1, 4, 1), (3, 1, 2), (1, 3, 2), (3, 0, 3), (1, 2, 3), (1, 1, 4), (1, 0, 5)]
INV6 = [m for m in mons(6) if (m[1] + m[2]) % 2 == 1]
re7, im7 = ReIm(7)
re6, im6 = ReIm(6)
re5, im5 = ReIm(5)
dirs = {}
dirs['G'] = respond(gel(im8), 8, False)
dirs['SH'] = respond(stream(re8), 8, False)
dirs['SB'] = respond(stream(x ** 8), 8, False)
dirs['K'] = respond(add((ONE, kkel(re7)), (-(h + s), stream((x * x + y * y) * re6))), 8, False)
print('level-8 directions completed (%.1fs)' % (time.time() - t0), flush=True)
F7 = add((cst(2) * h + s, gel(im7)), (-s, stream(re7)))
dirs['X0'] = respond(F7, 7, True)
print('X0 completed: F7 has zero z-type stage-9 rows, stream compensation found, levels 7-9 linearised equations hold '
      '(%.1fs)' % (time.time() - t0), flush=True)
cols = {k: column(v) for k, v in dirs.items()}
for k, c in cols.items():
    bad = [m for m in c if m not in INV6]
    print('%s: monomials outside the 12 invariant ones: %s' % (k, bad))
    for m in ZT:
        print('   %s: %s' % (m, c.get(m, ZERO)))
print(flush=True)


def chk(label, val):
    print('%-70s %s' % (label, val), flush=True)
    return val


allok = True
c = {k: (lambda m, cc=cc: cc.get(m, ZERO)) for k, cc in cols.items()}
r5 = bysp(re5)
x5 = {(5, 0, 0): ONE}
for nm, want in (('G', cst(2688) * s), ('SH', cst(2688) * (cst(2) * h + s))):
    allok &= chk('%s: z^1 rows = %s Re zeta^5, nothing at z^>=2' % (nm, want),
                 all((c[nm]((a, b, 1)) - want * r5.get((a, b, 0), ZERO)).is_zero() for (a, b, cc) in ZT if cc == 1)
                 and all(c[nm](m).is_zero() for m in ZT if m[2] >= 2))
allok &= chk('SB: z^1 rows = -336 g x^5, nothing at z^>=2',
             (c['SB']((5, 0, 1)) + cst(336) * g).is_zero() and all(c['SB'](m).is_zero() for m in ZT if m != (5, 0, 1)))
F8c = {m: (cst(2) * h + s) * c['G'](m) - s * c['SH'](m) for m in ZT}
allok &= chk('F8 = (2h+s) G - s SH: zero on all nine z-type rows', all(v.is_zero() for v in F8c.values()))
allok &= chk('K: z^2 rows = 1680 h Im zeta^4 ([x^3yz^2] = 6720h, [xy^3z^2] = -6720h), nothing at z^>=3',
             (c['K']((3, 1, 2)) - cst(6720) * h).is_zero() and (c['K']((1, 3, 2)) + cst(6720) * h).is_zero()
             and all(c['K'](m).is_zero() for m in ZT if m[2] >= 3))
allok &= chk('X0: [x^3 z^3] = 2240 h s', (c['X0']((3, 0, 3)) - cst(2240) * h * s).is_zero())
allok &= chk('X0: [x y^2 z^3] = -6720 h s', (c['X0']((1, 2, 3)) + cst(6720) * h * s).is_zero())
allok &= chk('X0: [x y z^4] = [x z^5] = 0', c['X0']((1, 1, 4)).is_zero() and c['X0']((1, 0, 5)).is_zero())
allok &= chk('X0: [x^3yz^2] + [xy^3z^2] = 26880 h s (h + 2s)',
             (c['X0']((3, 1, 2)) + c['X0']((1, 3, 2)) - cst(26880) * h * s * (h + cst(2) * s)).is_zero())
hs2 = h + cst(2) * s


def l5o(cc):
    return cc((3, 2, 1)) + cst(2) * cc((1, 4, 1)) - cst(2) * hs2 * (cc((3, 1, 2)) - cc((1, 3, 2)))


LAM = {'l1': lambda cc: cc((1, 0, 5)), 'l2': lambda cc: cc((1, 1, 4)),
       'l3': lambda cc: cst(3) * cc((3, 0, 3)) + cc((1, 2, 3)),
       'l4': lambda cc: cc((3, 1, 2)) + cc((1, 3, 2)) - cst(12) * hs2 * cc((3, 0, 3)), 'l5o': l5o}
for ln, lam in LAM.items():
    vals = {k: lam(c[k]) for k in ('G', 'SH', 'SB', 'K', 'X0')}
    zero4 = all(vals[k].is_zero() for k in ('G', 'SH', 'SB', 'K'))
    allok &= chk('%s kills G, SH, SB, K' % ln, zero4)
    if ln != 'l5o':
        allok &= chk('%s kills X0' % ln, vals['X0'].is_zero())
Om = (cst(-13440) * h * uy_x2 - cst(20160) * h * ux_xy + cst(53760) * s * chi_x2y
      + q_ * (cst(134400) * h * h + cst(134400) * h * s - cst(107520) * s * s)
      + cst(967680) * h ** 3 * s - cst(436800) * h * h * g * s + cst(322560) * h * h * s * s
      - cst(430080) * h * g * s * s - cst(967680) * h * s ** 3 - cst(40320) * h * s + cst(3360) * g * s)
allok &= chk('l5o(X0) = Omega (result.md Sec. 5, intrinsic form), identically', (l5o(c['X0']) - Om).is_zero())
dep4 = set()
for m in ZT:
    for k in cols:
        for e in c[k](m).to_dict():
            for i in range(10, 15):
                if e[i]:
                    dep4.add((k, m))
allok &= chk('no z-type entry of any column depends on the 4-jet', not dep4)
# ---- negative controls: wrong claims must fail
try:
    respond(add((cst(2) * h + s, gel(im7)), (-cst(2) * s, stream(re7))), 7, True)
    ctl1 = False
except AssertionError:
    ctl1 = True
allok &= chk('control: F7 with the wrong ratio (2h+s) : -2s is rejected (stage-9 z-type rows do not vanish)', ctl1)
allok &= chk('control: l5o(X0) = Omega + h s is false', not (l5o(c['X0']) - Om - h * s).is_zero())
allok &= chk('control: [x^3 z^3](X0) = 2240 h s + q h s is false',
             not (c['X0']((3, 0, 3)) - cst(2240) * h * s - q_ * h * s).is_zero())
try:
    respond(stream(x ** 6 * y ** 2), 8, False)
    ctl4 = False
except AssertionError:
    ctl4 = True
allok &= chk('control: s(x^6 y^2) (not in ker T_9) has no level-9 response', ctl4)
print('ALL CHECKS PASS' if allok else 'SOME CHECK FAILED', '(%.1fs)' % (time.time() - t0))
