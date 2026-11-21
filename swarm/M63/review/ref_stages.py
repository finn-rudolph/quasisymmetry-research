"""Referee's independent exact check (M63 review), stages L = 9, 10, 11: the stage-L columns (z-type rows) of the
five fibre directions G, SH, SB, K (level L-2) and X0 (level L-3), computed from the definitions over Q with (h, g, s),
the invariant 3-jet and the invariant 4-jet symbolic (python-flint fmpq_mpoly; no code of M16/M21/M40/M63).
The engine is that of ref_engine.py (same functions, copied); checked: the leading-term formulas of M63 result.md
Sec. 9 item 3 at every stage, (2h+s) G - s SH = 0 on the z-type rows, nothing at z^4 and higher, the rank of the five
columns at a random rational point (and at s = 0), and at L = 9 the four stage-9 functionals of NOTES.md item 12.
usage (repository root): .venv/bin/python swarm/M63/review/ref_stages.py [L ...]      (default 9 10 11; 5 s)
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




def respond(el, n, compensate):
    """complete a level-n direction el (in the level-n symbol kernel) to a tangent direction through level n+2 (levels
    n+1, n+2 responses); compensate: kill the z-free rows of the stage-(n+2) condition by a level-(n+1) stream"""
    assert is_kernel(el, n)
    d_chi, d_u = el
    out = [el]
    for m in range(n + 1, n + 2 if not compensate else n + 3):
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
    for m in range(n, (n + 2 if not compensate else n + 3)):
        assert not rows_at(Lin(BG, d_chi, d_u), m), 'linearised level %d violated' % m
    return d_chi, d_u


def column(d):
    return {m: c for m, c in dPsi_part(d[0], d[1], 6).items() if not c.is_zero()}



# ---------------------------------------------------------------- stages L = 9, 10, 11
from math import comb as C_
LTOP = [int(a) for a in sys.argv[1:]] or [9, 10, 11]
allok = True


def chk(label, val):
    print('   %-92s %s' % (label, val), flush=True)
    return val


def poly_eq(col, want, c):
    """z^c rows of col equal the polynomial want(x, y)"""
    wd = bysp(want)
    ms = {(m[0], m[1]) for m in col if m[2] == c} | {(m[0], m[1]) for m in wd}
    return all((col.get((a, b, c), ZERO) - wd.get((a, b, 0), ZERO)).is_zero() for (a, b) in ms)


for L in LTOP:
    n = L - 2
    for m_ in (n, n + 1):
        if m_ not in LV:
            LV[m_] = Level(m_)
    print('stage %d: free directions of level %d (G, SH, SB, K) and %d (X0) (%.1fs)' % (L, n, n - 1, time.time() - t0),
          flush=True)
    ren, imn = ReIm(n)
    rem, imm = ReIm(n - 1)
    rem2, _ = ReIm(n - 2)
    dirs = {'G': respond(gel(imn), n, False), 'SH': respond(stream(ren), n, False),
            'SB': respond(stream(x ** n), n, False),
            'K': respond(add((ONE, kkel(rem)), (-(h + s), stream((x * x + y * y) * rem2))), n, False),
            'X0': respond(add((cst(2) * h + s, gel(imm)), (-s, stream(rem))), n - 1, True)}
    cols = {k: {m: c for m, c in dPsi_part(v[0], v[1], L - 4).items() if not c.is_zero()} for k, v in dirs.items()}
    invL = [m for m in mons(L - 4) if (m[1] + m[2]) % 2 == 1]
    zt = [m for m in invL if m[2] >= 1]
    print('   %d invariant rows, %d z-type' % (len(invL), len(zt)))
    allok &= chk('all columns supported on invariant monomials', all(m in invL for cc in cols.values() for m in cc))
    def dd(f, nx, ny):
        for _ in range(nx):
            f = D(f, 0)
        for _ in range(ny):
            f = D(f, 1)
        return f
    allok &= chk('G = g(Im z^n): 8 s f_xxy z (= %d s Re z^%d), nothing else on z-type rows' % (8 * n * (n - 1) * (n - 2), n - 3),
                 poly_eq(cols['G'], cst(8) * s * dd(imn, 2, 1), 1) and all(cols['G'].get(m, ZERO).is_zero() for m in zt if m[2] >= 2))
    allok &= chk('SH = s(Re z^n): 8 (2h+s) psi_xxx z, nothing else on z-type rows',
                 poly_eq(cols['SH'], cst(8) * (cst(2) * h + s) * dd(ren, 3, 0), 1) and all(cols['SH'].get(m, ZERO).is_zero() for m in zt if m[2] >= 2))
    allok &= chk('SB = s(x^n): -g n(n-1)(n-2) x^(n-3) z (= %d g x^%d z), nothing else' % (-n * (n - 1) * (n - 2), n - 3),
                 poly_eq(cols['SB'], cst(-n * (n - 1) * (n - 2)) * g * x ** (n - 3), 1) and all(cols['SB'].get(m, ZERO).is_zero() for m in zt if m[2] >= 2))
    psiB = x ** n
    allok &= chk('stream formula -8(2h+s) psi_xyy - g d_x Lap2 psi on SH and SB',
                 poly_eq(cols['SH'], cst(-8) * (cst(2) * h + s) * dd(ren, 1, 2) - g * D(dd(ren, 2, 0) + dd(ren, 0, 2), 0), 1)
                 and poly_eq(cols['SB'], cst(-8) * (cst(2) * h + s) * dd(psiB, 1, 2) - g * D(dd(psiB, 2, 0) + dd(psiB, 0, 2), 0), 1))
    F8 = {m: (cst(2) * h + s) * cols['G'].get(m, ZERO) - s * cols['SH'].get(m, ZERO) for m in zt}
    allok &= chk('(2h+s) G - s SH: zero on all z-type rows', all(v.is_zero() for v in F8.values()))
    allok &= chk('K: z^2 rows = -8 h k_xxy (k = Re z^(n-1)), nothing at z^>=3',
                 poly_eq(cols['K'], cst(-8) * h * dd(rem, 2, 1), 2) and all(cols['K'].get(m, ZERO).is_zero() for m in zt if m[2] >= 3))
    allok &= chk('X0: z^3 rows = (8/3) h s f_xxxy (f = Im z^(n-1)), nothing at z^>=4',
                 poly_eq(cols['X0'], cst(Fraction(8, 3)) * h * s * dd(imm, 3, 1), 3) and all(cols['X0'].get(m, ZERO).is_zero() for m in zt if m[2] >= 4))
    # rank of the free block on the z-type rows and of A: exact over Q(h,g,s,jet) by evaluation at a random rational point
    import random
    rnd = random.Random(L)
    vals = [fmpq(rnd.randint(-9, 9) or 1, rnd.randint(1, 7)) for _ in range(NV - 3)]
    def ev(p_):
        return p_.compose(x, y, z, *[ctx.from_dict({(0,) * NV: v}) for v in vals]).to_dict().get((0,) * NV, fmpq(0))
    Mz = fmpq_mat(len(zt), 5)
    for j, k in enumerate(['G', 'SH', 'SB', 'K', 'X0']):
        for i, m in enumerate(zt):
            Mz[i, j] = ev(cols[k].get(m, ZERO))
    print('   rank of the free block on the %d z-type rows at a random rational point (hgs != 0): %d -> cokernel %d'
          % (len(zt), Mz.rank(), len(zt) - Mz.rank()))
    allok &= (Mz.rank() == 4)
    # the same at s = 0 (h, g random)
    vals0 = list(vals); vals0[2] = fmpq(0)
    def ev0(p_):
        return p_.compose(x, y, z, *[ctx.from_dict({(0,) * NV: v}) for v in vals0]).to_dict().get((0,) * NV, fmpq(0))
    Mz0 = fmpq_mat(len(zt), 5)
    for j, k in enumerate(['G', 'SH', 'SB', 'K', 'X0']):
        for i, m in enumerate(zt):
            Mz0[i, j] = ev0(cols[k].get(m, ZERO))
    print('   at s = 0 (h, g, jet random): rank %d' % Mz0.rank())
    if L == 9:
        # the lane's stage-9 functionals (NOTES item 12): [z^5], [y z^4], [x^2z^3] + [y^2z^3], [x^2yz^2] + 3[y^3z^2] - 12(h+2s)[x^2z^3]
        cc = lambda k, m: cols[k].get(m, ZERO)
        hs2 = h + cst(2) * s
        lam = {'[z^5]': {(0, 0, 5): ONE}, '[yz^4]': {(0, 1, 4): ONE}, '[x^2z^3]+[y^2z^3]': {(2, 0, 3): ONE, (0, 2, 3): ONE},
               '[x^2yz^2]+3[y^3z^2]-12(h+2s)[x^2z^3]': {(2, 1, 2): ONE, (0, 3, 2): cst(3), (2, 0, 3): cst(-12) * hs2}}
        for ln, lm in lam.items():
            allok &= chk('stage-9 functional %s kills all five columns' % ln,
                         all(sum((w * cc(k, m) for m, w in lm.items()), ZERO).is_zero() for k in cols))
    if L == 11:
        print('   X0 z^3 entries: %s' % {m: str(cols['X0'].get(m, ZERO)) for m in zt if m[2] == 3})
print('ALL STAGE CHECKS PASS' if allok else 'SOME STAGE CHECK FAILED', '(%.1fs)' % (time.time() - t0))
