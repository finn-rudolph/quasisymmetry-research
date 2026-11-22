# Last updated 2026-11-22 01:25 by M66 (Claude Fable 5.2)
"""M66 symbolic engine G1: named fibre directions at GENERAL axis-type jets, everything symbolic.

Generalises the M63 referee's `swarm/M63/review/ref_engine.py` (same method, python-flint fmpq_mpoly over Q) from the
half-turn-invariant sector to the general axis-type 2-jet (P, h, u11, u12, u21) with the general 3-jet and 4-jet
symbolic.  System (M18): chi harmonic, B = grad chi, div u = 0, [u, B] = 0, u.B = 1;
Phi_k = [Delta(u.grad|grad chi|^2)]_k (stage k+4 condition on stage-(k+3) jets).

Normal form (M36): chi = z - P x^2/2 + P y^2/2 + h x y + x z + ..., u = (u11 x + u12 y + z, u21 x - u11 y, 1 - x) + ...
Named symbol-kernel elements at level n (M63 Sec. 2; zeta = x + i y):
    s(psi) = (0, (psi_y, -psi_x, 0)), psi in P_n(x, y);  g(f) = (f, 0), f in H_n(x, y);
    kk(k) = (z k, (z k_x, z k_y, -k)), k in H_(n-1)(x, y).
Background coordinates: level 3: stream psi = t0 Re z^3 + t1 Im z^3 + t2 x^3 + [t3 y^3: fixed by Phi_0 = 0],
g(t4 Re z^3 + t5 Im z^3), kk(t6 Re z^2 + t7 Im z^2);  level 4: stream w0 Re z^4 + w1 Im z^4 + w2 x^4 + w3 x y^3
+ w4 y^4, g(w5 Re z^4 + w6 Im z^4), kk(w7 Re z^3 + w8 Im z^3); each on top of the rref particular solution.

Import and call build(maxlevel) to get an Engine; see a1_columns.py for use.
"""
import time
from fractions import Fraction
from math import comb
from flint import fmpq_mpoly_ctx, fmpq_mat, fmpq, Ordering

J2 = ['P', 'h', 'u11', 'u12', 'u21']
T3 = ['t%d' % i for i in range(8)]
W4 = ['w%d' % i for i in range(9)]
EXTRA = ['e%d' % i for i in range(8)]          # spare symbols for direction coefficients
VARS = ['x', 'y', 'z'] + J2 + T3 + W4 + EXTRA
ctx = fmpq_mpoly_ctx.get(VARS, Ordering.lex)
GEN = dict(zip(VARS, ctx.gens()))
x, y, z = GEN['x'], GEN['y'], GEN['z']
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


def lap2(f):
    return D(D(f, 0), 0) + D(D(f, 1), 1)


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


def trunc(f, d):
    return ctx.from_dict({e: c for e, c in f.to_dict().items() if e[0] + e[1] + e[2] <= d})


def mon(m):
    return ctx.from_dict({tuple(m) + (0,) * (NV - 3): 1})


def mons(d):
    return [(a, b, d - a - b) for a in range(d, -1, -1) for b in range(d - a, -1, -1)]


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
    c = ZERO
    w = [ZERO] * 3
    for wt, (a, b) in els:
        c = c + wt * a
        w = [w[i] + wt * b[i] for i in range(3)]
    return c, w


def residual(chi, u):
    B = grad(chi)
    br = [p - q for p, q in zip(adv(u, B), adv(B, u))]
    return {'lap': lap(chi), 'div': D(u[0], 0) + D(u[1], 1) + D(u[2], 2), 'br0': br[0], 'br1': br[1], 'br2': br[2],
            'dot': dot(u, B) - ONE}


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


def is_kernel(el, n):
    return not rows_at(Lin(BG1, el[0], el[1]), n)


class Level:
    """the symbol at level n on ALL unknowns: rref of [Sigma | I] once, then solve with polynomial right-hand sides"""

    def __init__(self, n):
        self.n = n
        self.unk = [('chi', m) for m in mons(n)] + [('u%d' % i, m) for i in range(3) for m in mons(n - 1)]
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
        # all possible rows of level n (also those not hit by the symbol must be consistency rows)
        for nm in ('lap', 'div', 'br0', 'br1', 'br2'):
            for m in mons(n - 2):
                rowkeys.setdefault((nm, m), len(rowkeys))
        for m in mons(n - 1):
            rowkeys.setdefault(('dot', m), len(rowkeys))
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
        self.nr, self.nc = nr, nc
        self.rank = len(self.piv)
        # sparse copies of the transformation rows
        self.Trow = {}
        for i in [i for i, _ in self.piv] + self.left:
            self.Trow[i] = [(k, R[i, nc + k]) for k in range(nr) if R[i, nc + k] != 0]

    def _comb(self, i, vec):
        acc = ZERO
        for k, e in self.Trow[i]:
            if not vec[k].is_zero():
                acc = acc + vec[k] * ctx.from_dict({(0,) * NV: e})
        return acc

    def defect(self, rhs):
        """the consistency functionals applied to rhs (all zero iff Sigma X = rhs is solvable)"""
        vec = [ZERO] * self.nr
        for k, c in rhs.items():
            vec[self.rowkeys[k]] = c
        return [self._comb(i, vec) for i in self.left]

    def solve(self, rhs, check=True):
        """X with Sigma X = rhs (rhs: {(name, monomial): poly}); asserts consistency; returns (d_chi, d_u)"""
        vec = [ZERO] * self.nr
        for k, c in rhs.items():
            vec[self.rowkeys[k]] = c
        if check:
            for i in self.left:
                assert self._comb(i, vec).is_zero(), 'inconsistent level-%d system' % self.n
        d_chi = ZERO
        d_u = [ZERO] * 3
        for i, j in self.piv:
            v = self._comb(i, vec)
            if v.is_zero():
                continue
            nm, m = self.unk[j]
            if nm == 'chi':
                d_chi = d_chi + v * mon(m)
            else:
                d_u[int(nm[1])] = d_u[int(nm[1])] + v * mon(m)
        return d_chi, d_u


class Engine:
    """background through level 4 (general axis-type normal form, all coordinates symbolic) and direction tools"""

    def __init__(self, maxlevel=9, verbose=True, sub3=None, sub4=None, j2=None):
        """sub3 / sub4: optional lists of 8 / 9 polynomials replacing the level-3 / level-4 coordinates (t3 ignored);
        j2: optional list of 5 polynomials replacing (P, h, u11, u12, u21)"""
        t0 = time.time()
        self.say = print if verbose else (lambda *a, **k: None)
        P, h, u11, u12, u21 = j2 if j2 is not None else [GEN[v] for v in J2]
        self.j2 = (P, h, u11, u12, u21)
        t = list(sub3) if sub3 is not None else [GEN[v] for v in T3]
        w = list(sub4) if sub4 is not None else [GEN[v] for v in W4]
        half = cst(Fraction(1, 2))
        chi = z - half * P * x * x + half * P * y * y + h * x * y + x * z
        u = [u11 * x + u12 * y + z, u21 * x - u11 * y, ONE - x]
        for n in (1, 2):
            assert not rows_at(residual(chi, u), n), '2-jet fails'
        self.LV = {}
        for n in range(3, maxlevel + 1):
            self.LV[n] = Level(n)
        self.say('symbols of levels 3..%d factored (%.1fs)' % (maxlevel, time.time() - t0))
        # ---- level 3
        rhs = {k: -c for k, c in rows_at(residual(chi, u), 3).items()}
        pc, pu = self.LV[3].solve(rhs)
        re3, im3 = ReIm(3)
        re2, im2 = ReIm(2)
        k3 = add((ONE, stream(t[0] * re3 + t[1] * im3 + t[2] * x ** 3)), (ONE, gel(t[4] * re3 + t[5] * im3)),
                 (ONE, kkel(t[6] * re2 + t[7] * im2)))
        chi3 = chi + pc + k3[0]
        u3 = [u[i] + pu[i] + k3[1][i] for i in range(3)]
        # Phi_0 = 0 fixes the y^3 stream coordinate: Phi_0 = A + 12 t3
        A = self.phi((chi3, u3), 0).get((0, 0, 0), ZERO)
        sc, su = stream(y ** 3)
        coef = self.dphi((chi3, u3), sc, su, 0).get((0, 0, 0), ZERO)
        assert coef.is_constant() and not coef.is_zero()
        t3 = -A * cst(1 / Fraction(str(coef.to_dict()[(0,) * NV])))
        self.t3 = t3
        chi3 = chi3 + t3 * sc
        u3 = [u3[i] + t3 * su[i] for i in range(3)]
        assert not rows_at(residual(chi3, u3), 3)
        assert all(c.is_zero() for c in self.phi((chi3, u3), 0).values()), 'Phi_0 != 0'
        self.say('level 3 done; Phi_0 = 0 solved for the y^3 stream coordinate (pivot %s) (%.1fs)'
                 % (coef, time.time() - t0))
        # ---- level 4
        rhs = {k: -c for k, c in rows_at(residual(chi3, u3), 4).items()}
        pc, pu = self.LV[4].solve(rhs)
        re4, im4 = ReIm(4)
        k4 = add((ONE, stream(w[0] * re4 + w[1] * im4 + w[2] * x ** 4 + w[3] * x * y ** 3 + w[4] * y ** 4)),
                 (ONE, gel(w[5] * re4 + w[6] * im4)), (ONE, kkel(w[7] * re3 + w[8] * im3)))
        chi4 = chi3 + pc + k4[0]
        u4 = [u3[i] + pu[i] + k4[1][i] for i in range(3)]
        res = residual(chi4, u4)
        for n in (1, 2, 3, 4):
            assert not rows_at(res, n), 'background fails at level %d' % n
        self.bg = (chi4, u4)
        self.bg3 = (chi3, u3)
        self.B = grad(chi4)
        self.F = dot(self.B, self.B)
        self.gF = grad(self.F)
        self.say('background through level 4: all equations of levels <= 4 hold identically (%.1fs)'
                 % (time.time() - t0))

    # ---- Phi and its differential
    @staticmethod
    def phi(bg, k):
        chi, u = bg
        B = grad(chi)
        F = dot(B, B)
        return bysp(lap(deg_part(dot(u, grad(F)), k + 2)))

    @staticmethod
    def dphi(bg, d_chi, d_u, k):
        chi, u = bg
        B = grad(chi)
        F = dot(B, B)
        e = dot(d_u, grad(F)) + dot(u, grad(cst(2) * dot(B, grad(d_chi))))
        return bysp(lap(deg_part(e, k + 2)))

    def dPsi(self, d, k):
        """[D Psi(bg)[d]]_k = Delta [d_u . grad F + u . grad(2 B . grad d_chi)]_(k+2) as {monomial: poly}"""
        e = dot(d[1], self.gF) + dot(self.bg[1], grad(cst(2) * dot(self.B, grad(d[0]))))
        return {m: c for m, c in bysp(lap(deg_part(e, k + 2))).items() if not c.is_zero()}

    def respond(self, el, n, upto, streams=None):
        """complete a level-n direction el (in the level-n symbol kernel) by particular solutions of the linearised
        equations of levels n+1..upto.  streams: {level m: (d_chi, d_u)} kernel elements added after level m is
        solved (compensations).  Consistency of every level is asserted."""
        assert is_kernel(el, n)
        d_chi, d_u = el
        for m in range(n + 1, upto + 1):
            rhs = {k: -c for k, c in rows_at(Lin(self.bg, d_chi, d_u), m).items()}
            pc, pu = self.LV[m].solve(rhs)
            d_chi = d_chi + pc
            d_u = [d_u[i] + pu[i] for i in range(3)]
            if streams and m in streams:
                sc, su = streams[m]
                assert is_kernel((sc, su), m)
                d_chi = d_chi + sc
                d_u = [d_u[i] + su[i] for i in range(3)]
        for m in range(n, upto + 1):
            assert not rows_at(Lin(self.bg, d_chi, d_u), m), 'linearised level %d violated' % m
        return d_chi, d_u

    def obstruction(self, el, n, m):
        """the consistency defect of the linearised level-m system for a direction completed through level m-1"""
        d_chi, d_u = el
        rhs = {k: -c for k, c in rows_at(Lin(self.bg, d_chi, d_u), m).items()}
        return self.LV[m].defect(rhs)


def solve_stream(target, n):
    """psi in span{x^(n-j) y^j, j >= 3} with 2 d_y Lap_2 psi = target (target: {monomial (a,b,0): poly}), exactly;
    the map is a bijection from that span onto P_(n-3)(x, y).  Returns psi (polynomial)."""
    cand = [(n - j, j, 0) for j in range(3, n + 1)]
    keys = {(n - 3 - b, b, 0): b for b in range(0, n - 2)}
    nr = len(keys)
    Mx = fmpq_mat(nr, len(cand) + nr)
    for j, mm in enumerate(cand):
        T_ = bysp(cst(2) * D(lap2(mon(mm)), 1))
        for k, c in T_.items():
            Mx[keys[k], j] = c.to_dict()[(0,) * NV]
    for i in range(nr):
        Mx[i, len(cand) + i] = 1
    R, rk = Mx.rref()
    assert rk == nr
    vec = [ZERO] * nr
    for k, c in target.items():
        assert k in keys, ('target not z-free of degree n-3', k)
        vec[keys[k]] = c
    psi = ZERO
    for i in range(nr):
        j = next(j for j in range(len(cand) + nr) if R[i, j] != 0)
        assert j < len(cand)
        acc = ZERO
        for k in range(nr):
            e = R[i, len(cand) + k]
            if e != 0 and not vec[k].is_zero():
                acc = acc + vec[k] * ctx.from_dict({(0,) * NV: e})
        psi = psi + acc * mon(cand[j])
    return psi


# ---------------------------------------------------------------- named fibre directions (added 2026-11-22 02:00)
def cre(cplx, c, re_, im_):
    """Re(cplx * c * zeta^k) with zeta^k = re_ + i im_; cplx = (a, b) polynomials, c = (cr, ci) rationals"""
    a, b = cplx
    cr, ci = c
    pr = a * cst(cr) - b * cst(ci)
    pi_ = a * cst(ci) + b * cst(cr)
    return pr * re_ - pi_ * im_


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def complex_2jet(E):
    """sigma = u11 + i s2 (strain), eta = -P + i h (Hess_perp chi), nu = -i (sigma + 2 eta), mu = sigma + eta,
    W0 = 4 (h - u12), s2 = (u12 + u21)/2"""
    P, h, u11, u12, u21 = E.j2
    s2 = cst(Fraction(1, 2)) * (u12 + u21)
    sig = (u11, s2)
    eta = (-P, h)
    nu = (cst(2) * h + s2, cst(2) * P - u11)
    mu = (u11 - P, h + s2)
    W0 = cst(4) * (h - u12)
    return {'sigma': sig, 'eta': eta, 'nu': nu, 'mu': mu, 'W0': W0, 's2': s2}


def level_dirs(E, n):
    """the seven elements of ker T_(n+1) at level n, completed through level n+1:
    G1, Gi = g(Re z^n), g(Re(i z^n));  SH1, SHi = s(Re z^n), s(Re(i z^n));  SB = s(x^n);
    K1, Ki = kk(Re z^(n-1)), kk(Re(i z^(n-1))) + stream compensation (span of x^(n-j) y^j, j >= 3)"""
    ren, imn = ReIm(n)
    rek, imk = ReIm(n - 1)
    out = {}
    for nm, el in (('G1', gel(ren)), ('Gi', gel(-imn)), ('SH1', stream(ren)), ('SHi', stream(-imn)),
                   ('SB', stream(x ** n))):
        assert not E.dPsi(el, n - 3), (nm, 'not in ker T')
        out[nm] = E.respond(el, n, n + 1)
    for nm, k in (('K1', rek), ('Ki', -imk)):
        col = E.dPsi(kkel(k), n - 3)
        assert all(m[2] == 0 for m in col)
        psi = solve_stream({m: -c for m, c in col.items()}, n)
        el = add((ONE, kkel(k)), (ONE, stream(psi)))
        assert not E.dPsi(el, n - 3)
        out[nm] = E.respond(el, n, n + 1)
    return out


def x_dirs(E, m):
    """the two level-m directions invisible at stage m+2: X(c) = g(Re(nu c z^m)) - s(Re(sigma c z^m)), c = 1, i,
    completed through level m+2 (level-(m+1) stream compensation of the z-free stage-(m+2) rows)"""
    cj = complex_2jet(E)
    rem, imm = ReIm(m)
    out = {}
    for nm, c in (('X1', (1, 0)), ('Xi', (0, 1))):
        el = add((ONE, gel(cre(cj['nu'], c, rem, imm))), (-ONE, stream(cre(cj['sigma'], c, rem, imm))))
        assert is_kernel(el, m)
        assert not E.dPsi(el, m - 3), 'X not in ker T'
        d = E.respond(el, m, m + 1)
        c2 = E.dPsi(d, m - 2)
        zt = {mm: v for mm, v in c2.items() if mm[2] > 0}
        assert not zt, ('X visible at stage m+2 on z-type rows', list(zt)[:4])
        psi = solve_stream({mm: -v for mm, v in c2.items()}, m + 1)
        d = add((ONE, d), (ONE, stream(psi)))
        assert not E.dPsi(d, m - 2)
        rhs = {k: -v for k, v in rows_at(Lin(E.bg, d[0], d[1]), m + 2).items()}
        pc, pu = E.LV[m + 2].solve(rhs)
        d = (d[0] + pc, [d[1][i] + pu[i] for i in range(3)])
        for lv in range(m, m + 3):
            assert not rows_at(Lin(E.bg, d[0], d[1]), lv)
        out[nm] = d
    return out


def zpart(col, c):
    """the z^c part of a column {monomial: poly} as a polynomial in x, y (coefficients in the parameters)"""
    out = ZERO
    for m, v in col.items():
        if m[2] == c:
            out = out + v * mon((m[0], m[1], 0))
    return out
