"""Referee of M96: an independent re-derivation of M96's Lemma 1 (T1, T2, T3) from the definitions over Q, without
M40's engine, M56's Q-model, m63lib or m96lib.  Built on the M63 referee's engine (swarm/M63/review/ref_engine.py:
python-flint fmpq_mpoly, the system written from its definitions), extended to both parities and to a background with
the odd second jet (P, u11) and the odd level-3 kernel switched on to first order.

System: chi harmonic, B = grad chi, div u = 0, [u, B] = 0, u.B = 1; stage-L condition Phi_(L-4) = Delta[u.grad|B|^2]_(L-2)
(M18 Lemma 1).  Normal form (M40 theorem.md Sec. 0): Hess chi(0) = [[-P, h, 1], [h, P, 0], [1, 0, 0]],
grad u(0) = [[u11, u12, 1], [u21, -u11, 0], [-1, 0, 0]], u12 = h - g/2, u21 = 2s - h + g/2.  Level n: chi of degree n,
u of degree n-1.  "Odd" monomials of Phi_k: x^a y^b z^c with b + c even (M40's 28 odd rows).

What is checked (coordinate-free forms of M96's (T1)-(T3); the numbers in M40's basis differ by column scalings):
 (T1) the six odd level-8 kernel elements s(psi) (psi odd in y), g(Re zeta^8), kk(Im zeta^7) have stage-9 columns on
      the z-free odd rows x^5, x^3y^2, xy^4 only, of rank 3 there (invariant background, 3-jet symbolic);
 (T2) the odd level-7 element g(Re zeta^7), completed through level 8, has a zero stage-8 column and a stage-9 column
      whose z-type part is -6720 s (x^3 y - x y^3) z (i.e. along e_311 - e_131), nothing at z^>=2;
 (T3) background with (P, u11, odd level-3 kernel b0..b3) to first order.  For the even level-8 kernel elements and
      for the free level-7 direction X7 = (2h+s) g(Im zeta^7) - s s(Re zeta^7) completed through level 8: the part of
      the stage-8 and stage-9 columns linear in the odd coordinates (= the derivative of M along the direction) lies,
      on the z-type rows, only in the columns P, u11 and only along e_311 - e_131; nothing on stage 8.
      (Convention independence: another particular solution at level 8 changes these columns only by T_9 of level-8
      kernel elements, which are z-free by (T1) and H1.)
usage (repository root): swarm/sw run M96 swarm/M96/review/ref_lemma1.py        (about 10 s)
Written 2026-11-26 by the referee of M96 (Claude Opus 5.5).
"""
import sys, time
from fractions import Fraction
from math import comb
from flint import fmpq_mpoly_ctx, fmpq_mat, fmpq, Ordering

t0 = time.time()
PAR = ['h', 'g', 's'] + ['a%d' % i for i in range(4)] + ['P', 'U'] + ['b%d' % i for i in range(4)]
VARS = ['x', 'y', 'z'] + PAR
ctx = fmpq_mpoly_ctx.get(VARS, Ordering.lex)
G_ = ctx.gens()
x, y, z = G_[0], G_[1], G_[2]
h, g, s = G_[3], G_[4], G_[5]
A3 = G_[6:10]
P, U = G_[10], G_[11]
B3 = G_[12:16]
NV = len(VARS)
ODD = [VARS.index(v) for v in ['P', 'U', 'b0', 'b1', 'b2', 'b3']]
ZERO = ctx.from_dict({})
ONE = ctx.from_dict({(0,) * NV: 1})


def cst(c):
    c = Fraction(c)
    return ctx.from_dict({(0,) * NV: fmpq(c.numerator, c.denominator)}) if c else ZERO


def trunc(f, k=1):
    """drop the terms of degree > k in the odd coordinates"""
    return ctx.from_dict({e: c for e, c in f.to_dict().items() if sum(e[i] for i in ODD) <= k})


def oddpart(f, var):
    """coefficient of the odd coordinate var (degree exactly 1 in it, degree 0 in the other odd ones)"""
    i = VARS.index(var)
    out = {}
    for e, c in f.to_dict().items():
        if e[i] == 1 and sum(e[j] for j in ODD) == 1:
            e2 = list(e); e2[i] = 0
            out[tuple(e2)] = c
    return ctx.from_dict(out)


def zeroth(f):
    return ctx.from_dict({e: c for e, c in f.to_dict().items() if sum(e[i] for i in ODD) == 0})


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
    out = {}
    for e, c in f.to_dict().items():
        out.setdefault(e[:3], {})[(0, 0, 0) + tuple(e[3:])] = c
    return {m: ctx.from_dict(d) for m, d in out.items()}


def deg_part(f, d):
    return ctx.from_dict({e: c for e, c in f.to_dict().items() if e[0] + e[1] + e[2] == d})


def mon(m):
    return ctx.from_dict({tuple(m) + (0,) * (NV - 3): 1})


def mons(d):
    return [(a, b, d - a - b) for a in range(d, -1, -1) for b in range(d - a, -1, -1)]


def is_inv(nm, m):
    """invariant unknowns: chi, u_x with b + c odd; u_y, u_z with b + c even"""
    odd_bc = (m[1] + m[2]) % 2 == 1
    return odd_bc if nm in ('chi', 'u0') else not odd_bc


def Lin(bg, d_chi, d_u):
    chi, u = bg
    B = grad(chi)
    dB = grad(d_chi)
    br = [p - q + r - t for p, q, r, t in zip(adv(d_u, B), adv(B, d_u), adv(u, dB), adv(dB, u))]
    return {'lap': lap(d_chi), 'div': D(d_u[0], 0) + D(d_u[1], 1) + D(d_u[2], 2),
            'br0': br[0], 'br1': br[1], 'br2': br[2], 'dot': dot(d_u, B) + dot(u, dB)}


def resid(chi, u):
    B = grad(chi)
    br = [p - q for p, q in zip(adv(u, B), adv(B, u))]
    return {'lap': lap(chi), 'div': D(u[0], 0) + D(u[1], 1) + D(u[2], 2), 'br0': br[0], 'br1': br[1], 'br2': br[2],
            'dot': dot(u, B) - ONE}


def rows_at(res, n):
    out = {}
    for nm, f in res.items():
        d = n - 1 if nm == 'dot' else n - 2
        for m, c in bysp(deg_part(f, d)).items():
            if not c.is_zero():
                out[(nm, m)] = c
    return out


BG1 = (z, [ZERO, ZERO, ONE])


class Level:
    """the level-n symbol on ALL unknowns (both parities): rref once; solve with polynomial right-hand sides"""

    def __init__(self, n):
        self.n = n
        self.unk = [('chi', m) for m in mons(n)] + [(c, m) for c in ('u0', 'u1', 'u2') for m in mons(n - 1)]
        cols, rowkeys = [], {}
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
        self.piv, self.left = [], []
        for i in range(nr):
            j = next((j for j in range(nc + nr) if R[i, j] != 0), None)
            if j is None:
                continue
            (self.piv if j < nc else self.left).append((i, j) if j < nc else i)
        self.R, self.nr, self.nc = R, nr, nc
        pivcols = {j for i, j in self.piv}
        self.free = [j for j in range(nc) if j not in pivcols]

    def solve(self, rhs):
        for k in rhs:
            assert k in self.rowkeys, ('row outside the symbol rows', k)
        vec = [ZERO] * self.nr
        for k, c in rhs.items():
            vec[self.rowkeys[k]] = c
        nc, nr, R = self.nc, self.nr, self.R

        def comb_(i):
            acc = ZERO
            for k in range(nr):
                e = R[i, nc + k]
                if e != 0 and not vec[k].is_zero():
                    acc = acc + vec[k] * ctx.from_dict({(0,) * NV: e})
            return acc
        for i in self.left:
            assert comb_(i).is_zero(), 'inconsistent level-%d system' % self.n
        xs = [ZERO] * nc
        for i, j in self.piv:
            xs[j] = comb_(i)
        return self.assemble(xs)

    def assemble(self, xs):
        d_chi, d_u = ZERO, [ZERO] * 3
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
        """params: {free column index: parameter polynomial}"""
        nc, R = self.nc, self.R
        xs = [ZERO] * nc
        for j, t in params.items():
            xs[j] = xs[j] + t
            for i, jp in self.piv:
                e = R[i, j]
                if e != 0:
                    xs[jp] = xs[jp] - t * ctx.from_dict({(0,) * NV: e})
        return self.assemble(xs)


def ReIm(n):
    re, im = ZERO, ZERO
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


def stream(psi):
    return ZERO, [D(psi, 1), -D(psi, 0), ZERO]


def gel(f):
    return f, [ZERO] * 3


def kkel(k):
    return z * k, [z * D(k, 0), z * D(k, 1), -k]


def add(*els):
    c, w = ZERO, [ZERO] * 3
    for wt, (a, b) in els:
        c = c + wt * a
        w = [w[i] + wt * b[i] for i in range(3)]
    return c, w


def is_kernel(el, n):
    return not rows_at(Lin(BG1, el[0], el[1]), n)


# ---------------------------------------------------------------- background: 2-jet with P, u11; level 3 all parities
u12 = h - cst(Fraction(1, 2)) * g
u21 = cst(2) * s - h + cst(Fraction(1, 2)) * g
chi = z + h * x * y + x * z - cst(Fraction(1, 2)) * P * x * x + cst(Fraction(1, 2)) * P * y * y
u = [U * x + u12 * y + z, u21 * x - U * y, ONE - x]
for n in (1, 2):
    assert not rows_at(resid(chi, u), n), 'the 2-jet fails at level %d' % n
L3 = Level(3)
pc, pu = L3.solve({k: -c for k, c in rows_at(resid(chi, u), 3).items()})
inv_free = [j for j in L3.free if is_inv(*L3.unk[j])]
odd_free = [j for j in L3.free if not is_inv(*L3.unk[j])]
assert len(inv_free) == 4 and len(odd_free) == 4, (inv_free, odd_free)
kc, ku = L3.kernel({**{j: a for j, a in zip(inv_free, A3)}, **{j: b for j, b in zip(odd_free, B3)}})
chi = trunc(chi + pc + kc)
u = [trunc(u[i] + pu[i] + ku[i]) for i in range(3)]
ok_bg = all(all(trunc(c).is_zero() for c in rows_at(resid(chi, u), n).values()) for n in (1, 2, 3))
print('background: 2-jet with P, u11; level 3 = particular + kernel (4 invariant a0..a3, 4 odd b0..b3); equations of '
      'levels <= 3 hold to first order in the odd coordinates: %s (%.1fs)' % (ok_bg, time.time() - t0), flush=True)
BG = (chi, u)
Bv = grad(chi)
Fv = trunc(dot(Bv, Bv))
L8 = Level(8)
print('level-8 symbol factored: %d unknowns, %d rows, kernel %d (%.1fs)' % (L8.nc, L8.nr, len(L8.free), time.time() - t0),
      flush=True)


def dPsi(d_chi, d_u, k):
    """[D Psi(BG)[d]]_k = Delta[d_u . grad F + u . grad(2 B . grad d_chi)]_(k+2), to first order in the odd coordinates"""
    e = dot(d_u, grad(Fv)) + dot(u, grad(cst(2) * dot(Bv, grad(d_chi))))
    return {m: trunc(c) for m, c in bysp(lap(trunc(deg_part(e, k + 2)))).items()}


def complete7(el):
    """complete a level-7 kernel direction through level 8 (particular solution of the linearised level-8 equations)"""
    assert is_kernel(el, 7)
    d_chi, d_u = el
    pc, pu = L8.solve({k: trunc(-c) for k, c in rows_at(Lin(BG, d_chi, d_u), 8).items()})
    d_chi, d_u = trunc(d_chi + pc), [trunc(d_u[i] + pu[i]) for i in range(3)]
    for m in (7, 8):
        assert all(trunc(c).is_zero() for c in rows_at(Lin(BG, d_chi, d_u), m).values()), 'level %d' % m
    return d_chi, d_u


ODD5 = [m for m in mons(5) if (m[1] + m[2]) % 2 == 0]          # the nine odd stage-9 rows
ODD4 = [m for m in mons(4) if (m[1] + m[2]) % 2 == 0]          # the nine odd stage-8 rows
ZFREE = [(5, 0, 0), (3, 2, 0), (1, 4, 0)]
ZTYPE = [m for m in ODD5 if m[2] > 0]
lab = lambda m: '%d%d%d' % m
allok = ok_bg


def chk(label, val):
    global allok
    print('%-100s %s' % (label, val), flush=True)
    allok &= bool(val)


# ---------------------------------------------------------------- (T1)
re8, im8 = ReIm(8)
re7, im7 = ReIm(7)
odd8 = {'s(x^7y)': stream(x ** 7 * y), 's(x^5y^3)': stream(x ** 5 * y ** 3), 's(x^3y^5)': stream(x ** 3 * y ** 5),
        's(xy^7)': stream(x * y ** 7), 'g(Re zeta^8)': gel(re8), 'kk(Im zeta^7)': kkel(im7)}
print('\n(T1) stage-9 columns of the six odd level-8 kernel elements (invariant background: odd coordinates set to 0)')
rowsT1 = []
for nm, el in odd8.items():
    assert is_kernel(el, 8), nm
    col = {m: zeroth(c) for m, c in dPsi(*el, 5).items()}
    col = {m: c for m, c in col.items() if not c.is_zero()}
    print('   %-14s %s' % (nm, {lab(m): str(c) for m, c in col.items()}))
    chk('   %s: only odd monomials, and only the z-free ones x^5, x^3y^2, xy^4' % nm,
        all(m in ZFREE for m in col))
    rowsT1.append([col.get(m, ZERO) for m in ZFREE])
# rank on the z-free rows: the four stream columns are constant
Mst = fmpq_mat(3, 4, [rowsT1[j][i].to_dict().get((0,) * NV, 0) if rowsT1[j][i].is_constant() else 0
                      for i in range(3) for j in range(4)])
chk('(T1) the four stream columns are constants of rank 3 on (x^5, x^3y^2, xy^4)',
    all(rowsT1[j][i].is_constant() for i in range(3) for j in range(4)) and Mst.rank() == 3)
k_ = im7
want = bysp(cst(8) * (h + s) * D(D(k_, 0), 1))
chk('(T1) kk(Im zeta^7) -> 8(h+s) k_xy = 336 (h+s) Re zeta^5 (H1 at n = 8, odd)',
    all((zeroth(dPsi(*kkel(im7), 5).get(m, ZERO)) - want.get(m, ZERO)).is_zero() for m in ODD5))

# ---------------------------------------------------------------- (T2)
print('\n(T2) odd level-7 element g(Re zeta^7), completed through level 8 (invariant background)')
X = complete7(gel(re7))
c8 = {m: zeroth(c) for m, c in dPsi(*X, 4).items()}
c9 = {m: zeroth(c) for m, c in dPsi(*X, 5).items()}
c8 = {m: c for m, c in c8.items() if not c.is_zero()}
c9 = {m: c for m, c in c9.items() if not c.is_zero()}
print('   stage 8: %s' % {lab(m): str(c) for m, c in c8.items()})
print('   stage 9: %s' % {lab(m): str(c) for m, c in c9.items()})
chk('(T2) stage-8 column zero', not c8)
chk('(T2) stage-9 column: odd monomials only; z-type part = -6720 s (x^3yz - xy^3z), nothing at z^>=2',
    all(m in ODD5 for m in c9) and (c9.get((3, 1, 1), ZERO) + cst(6720) * s).is_zero()
    and (c9.get((1, 3, 1), ZERO) - cst(6720) * s).is_zero() and all(m[2] <= 1 for m in c9))

TW = complete7(add((cst(2) * h + s, gel(re7)), (s, stream(im7))))
tw8 = [m for m, c in dPsi(*TW, 4).items() if not zeroth(c).is_zero()]
tw9 = [m for m, c in dPsi(*TW, 5).items() if not zeroth(c).is_zero() and m[2] > 0]
chk('(U12 reading, result.md Sec. 5) the odd twin (2h+s) g(Re zeta^7) + s s(Im zeta^7) of X0: stage-8 column zero, '
    'stage-9 column z-free (so, compensated at level 8, a direction that enters no odd condition)', not tw8 and not tw9)

# ---------------------------------------------------------------- (T3)
print('\n(T3) derivative of the odd stage-8/9 columns along the even level-7/8 directions (first order in P, u11, b0..b3)')
oddvars = ['P', 'U', 'b0', 'b1', 'b2', 'b3']


def dM(el_completed):
    """{odd variable: {odd row (stage, monomial): coefficient}} for the part of the column linear in that variable"""
    out = {}
    for st, k, rows in ((8, 4, ODD4), (9, 5, ODD5)):
        col = dPsi(*el_completed, k)
        for v in oddvars:
            for m in rows:
                c = oddpart(col.get(m, ZERO), v)
                if not c.is_zero():
                    out.setdefault(v, {})[(st, m)] = c
    return out


def show(nm, d):
    for v, rr in d.items():
        print('   %-12s d/d%-3s: %s' % (nm, v, {'%d:%s' % (st, lab(m)): str(c) for (st, m), c in rr.items()}))


def in_Z(d, allowed_cols):
    """every column on stage-9 rows only; on z-type rows only rows 311, 131 with opposite entries; only allowed cols"""
    for v, rr in d.items():
        if any(st != 9 for (st, m) in rr):
            return False
        zt = {m: c for (st, m), c in rr.items() if m[2] > 0}
        if zt and v not in allowed_cols:
            return False
        if any(m not in ((3, 1, 1), (1, 3, 1)) for m in zt):
            return False
        if not (zt.get((3, 1, 1), ZERO) + zt.get((1, 3, 1), ZERO)).is_zero():
            return False
    return True


even8 = {'g(Im zeta^8)': gel(im8), 's(x^8)': stream(x ** 8), 's(x^6y^2)': stream(x ** 6 * y ** 2),
         's(x^4y^4)': stream(x ** 4 * y ** 4), 's(x^2y^6)': stream(x ** 2 * y ** 6), 's(y^8)': stream(y ** 8),
         'kk(Re zeta^7)': kkel(re7)}
for nm, el in even8.items():
    assert is_kernel(el, 8), nm
    d = dM(el)
    show(nm, d)
    if nm.startswith('kk'):
        kxx = bysp(cst(8) * D(D(re7, 0), 0))
        ok_k = (set(d) == {'P', 'U'} and all(st == 9 and m in ZFREE for v in d for (st, m) in d[v])
                and all((d['U'].get((9, m), ZERO) - kxx.get((m[0], m[1], 0), ZERO)).is_zero() for m in ZFREE)
                and all((d['P'].get((9, m), ZERO) + kxx.get((m[0], m[1], 0), ZERO)).is_zero() for m in ZFREE))
        chk('   kk(Re zeta^7): only d/dP, d/du11, z-free, = -/+ 8 k_xx = -/+ 336 Re zeta^5 (H1: 8(u11 - P) k_xx)', ok_k)
    else:
        chk('   %s: no odd derivative at all' % nm, not d)
X7 = add((cst(2) * h + s, gel(im7)), (-s, stream(re7)))
X7c = complete7(X7)
c9_0 = {m: zeroth(c) for m, c in dPsi(*X7c, 5).items()}
chk('X7 at the invariant background: zero on the z-type rows of stage 9 (it is the free direction, M63/584ee5f0)',
    all(c9_0.get((m[0], m[1], m[2]), ZERO).is_zero() for m in mons(5) if m[2] > 0 and (m[1] + m[2]) % 2 == 1))
dX = dM(X7c)
show('X7', dX)
chk('(T3) D := d M / d X7: stage-8 rows zero; on z-type rows only the columns P, u11, along e_311 - e_131',
    in_Z(dX, ('P', 'U')))
r311 = {v: str(dX.get(v, {}).get((9, (3, 1, 1)), ZERO)) for v in oddvars}
print('   row 311 of D (columns P, u11, b0..b3): %s' % r311)
print('   M96 (M40 basis, d7 = (2h+s, -7s, 105s, -105s, 7s, 0)): row 311 = -13440 s on Pp, -13440 h on q11')
chk('(T3) row 311 of D: P : u11 = s : h  (as in M96 up to the scale of the direction)',
    (dX['P'][(9, (3, 1, 1))] * h - dX['U'][(9, (3, 1, 1))] * s).is_zero())

# ---------------------------------------------------------------- negative controls
print('\nnegative controls (must be rejected)')
Xbad = complete7(add((cst(2) * h + s, gel(im7)), (-cst(2) * s, stream(re7))))
chk('control: X7 with the ratio (2h+s) : -2s is not z-type-free at the invariant background',
    not all(zeroth(c).is_zero() for m, c in dPsi(*Xbad, 5).items() if m[2] > 0 and (m[1] + m[2]) % 2 == 1))
chk('control: the test in_Z rejects D when the columns P, u11 are not allowed on z-type rows', not in_Z(dX, ()))
bad = {v: dict(rr) for v, rr in dX.items()}
bad['P'][(9, (3, 0, 2))] = s
chk('control: the test in_Z rejects D with an extra entry s on row 302', not in_Z(bad, ('P', 'U')))
bad = {v: dict(rr) for v, rr in dX.items()}
bad['U'][(9, (1, 3, 1))] = bad['U'][(9, (1, 3, 1))] + h
chk('control: the test in_Z rejects D with rows 311 + 131 = h in column u11', not in_Z(bad, ('P', 'U')))
try:
    complete7(kkel(ReIm(6)[0]))
    ctl = False
except AssertionError:
    ctl = True
chk('control: kk(Re zeta^6) (level 7, T_8 != 0) has no level-8 completion (the solver detects inconsistency)', ctl)
print('\nALL CHECKS PASS' if allok else '\nSOME CHECK FAILED', '(%.1fs)' % (time.time() - t0))
sys.exit(0 if allok else 3)
