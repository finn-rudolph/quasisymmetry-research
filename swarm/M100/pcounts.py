"""M100: expected-dimension counts of the (AX_p) line system (pressure; vacuum as control) at an axis-type point.

The engine is qslib's reference engine `qslib.engines.pcross.crossing` (M35's pcross; pressure and vacuum), run
UNCHANGED over a dual-number coefficient ring: every unknown u is replaced by c_u + eps_u at a random point c, with
eps_u eps_v = 0, so each coefficient of the engine is (value, gradient) mod p and the conditions come out as their
values and gradients at c.  That is the Jacobian of the stage-L conditions at a random point of the coordinate space
(not on the variety), as `swarm/M100/prior/counts.py` computes it for M40's model.  The engine is patched only by
replacing `pcross.SerBase` (the coefficient base) with `DualSerBase` below; `--check` compares the Jacobian with the
derivatives of the exact polynomial conditions of the unpatched engine at the same point.

All five parameters h0, g0, s0, p0, l0 are ring variables (their columns give the parameter directions); a stratum is
a linear subspace of the parameter space: the point is taken on it and the rank "with params" uses its tangent
directions only.  Coordinates: hh = h0 + (p0 + l0)/2, c0 = p0 + l0 (M47).

usage: pcounts.py p LTOP stratum [seed] [--vac] [--s0zero] [--n2zero] [--check] [--checkslice] [--idle]
  stratum: gen | hh0 | g16 (16 hh + g0 = 0) | g32 (32 hh + g0 = 0) | s0 | c0 | p0 | g16s (16 hh + g0 + 8 s0 = 0)
           | combinations joined by '+', e.g. s0+hh0
  --s0zero: s0 = 0 and its column dropped (the stratum of parts (ii)); --n2zero: also nr2 = ni2 = 0 (part (ii-b))
  --zero=u1,u2: these unknowns = 0 (e.g. --zero=nr2 with --s0zero: chart B of (ii-a))
  --maxlevel=N: the engine solves levels <= N only (rows E_n with n <= N, to the X-orders of each stage)
  --idle: a second random point; reports the common kernel of the two coordinate Jacobians (constant idle directions)
Exact mod p, one engine (pcross), random points: CLAIM-level measurements.
"""
import sys
import os
import time
import random
from fractions import Fraction

import numpy as np
from flint import nmod_mat

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, ROOT)
from qslib.engines import pcross  # noqa: E402
from qslib.engines.pcross import XS  # noqa: E402

P = 65521
POINT = {}
VALS = []          # values of the rows at the point (last build)
PARS = ('h0', 'g0', 's0', 'p0', 'l0')


class Dual:
    """value + gradient mod P; g None means gradient zero"""
    __slots__ = ('v', 'g')

    def __init__(self, v, g=None):
        self.v, self.g = v, g

    def __add__(self, o):
        if isinstance(o, Dual):
            if self.g is None:
                g = o.g
            elif o.g is None:
                g = self.g
            else:
                g = (self.g + o.g) % P
            return Dual((self.v + o.v) % P, g)
        return Dual((self.v + int(o)) % P, self.g)

    __radd__ = __add__

    def __sub__(self, o):
        if isinstance(o, Dual):
            if o.g is None:
                g = self.g
            elif self.g is None:
                g = (-o.g) % P
            else:
                g = (self.g - o.g) % P
            return Dual((self.v - o.v) % P, g)
        return Dual((self.v - int(o)) % P, self.g)

    def __neg__(self):
        return Dual((-self.v) % P, None if self.g is None else (-self.g) % P)

    def __mul__(self, o):
        if isinstance(o, Dual):
            a, b = self.v, o.v
            if self.g is None:
                g = None if (o.g is None or a == 0) else (o.g * a) % P
            elif o.g is None:
                g = None if b == 0 else (self.g * b) % P
            else:
                g = (self.g * b + o.g * a) % P
            return Dual(a * b % P, g)
        c = int(o) % P
        if c == 0:
            return Dual(0)
        return Dual(self.v * c % P, None if self.g is None else self.g * c % P)

    __rmul__ = __mul__

    def is_zero(self):
        return self.v == 0 and (self.g is None or not self.g.any())

    def total_degree(self):
        return 0 if (self.g is None or not self.g.any()) else 1

    def __len__(self):            # only for the engine's size logs
        return 1

    def inv(self):
        i0 = pow(self.v, -1, P)
        return Dual(i0, None if self.g is None else (-self.g * (i0 * i0 % P)) % P)


class DualSerBase(pcross.SerBase):
    """pcross.SerBase with Dual coefficients at the point POINT (one gradient column per ring variable)"""
    no_temp = True

    def __init__(self, names, p=None, prec=10):
        assert p == P
        self.p = p
        self.names = list(names)
        n = len(self.names)
        self.gen = {}
        for i, nm in enumerate(self.names):
            g = np.zeros(n, dtype=np.int64)
            g[i] = 1
            self.gen[nm] = Dual(POINT[nm] % P, g)
        self.z, self.o = Dual(0), Dual(1)
        self.prec = prec
        self.zero = XS(self, [], 10 ** 6)
        self.one = XS(self, [self.o], 10 ** 6)

    def inv(self, f):
        c0 = f.coef(0)
        assert c0.v != 0, 'pivot vanishes at the point'
        i0 = c0.inv()
        n = f.prec
        b = [i0]
        for m in range(1, n):
            s = self.z
            for k in range(1, m + 1):
                if k < len(f.c) and not f.c[k].is_zero():
                    s = s + f.c[k] * b[m - k]
            b.append(-(s * i0))
        return XS(self, b, n)

    def ratio(self, f, g):
        a, b = f.coef(0), g.coef(0)
        assert b.v != 0
        c = Fraction(a.v * pow(b.v, -1, P) % P)
        assert (f - g * c).is_zero(), 'not proportional'
        return c

    def nterms(self, f):
        return len(f.c)


# Parameter coordinates of M47: (hh, g0, s0) "core" and (c0, p0) "profile"; h0 = hh - c0/2, l0 = c0 - p0.
# Directions in (h0, g0, s0, p0, l0): e_hh = d/dh0, e_g0, e_s0, e_c0 = -1/2 d/dh0 + d/dl0, e_p0 = d/dp0 - d/dl0.
EDIR = {'hh': (1, 0, 0, 0, 0), 'g0': (0, 1, 0, 0, 0), 's0': (0, 0, 1, 0, 0),
        'c0': (Fraction(-1, 2), 0, 0, 0, 1), 'p0': (0, 0, 0, 1, -1)}
CORE, PROF = ('hh', 'g0', 's0'), ('c0', 'p0')
STRATA = {     # name: linear forms vanishing on the stratum, in the core (hh, g0, s0) or profile (c0, p0) coordinates
    'gen': [],
    'hh0': [('core', (1, 0, 0))],                 # hh = 0
    'g16': [('core', (16, 1, 0))],                # 16 hh + g0 = 0
    'g32': [('core', (32, 1, 0))],                # 32 hh + g0 = 0
    'g8': [('core', (8, 1, 0))],                  # 8 hh + g0 = 0 (vacuum's 8 h0 + g0, for comparison)
    's0': [('core', (0, 0, 1))],
    'g16s': [('core', (16, 1, 8))],               # 16 hh + g0 + 8 s0 = 0 (M47 R4)
    'c0': [('prof', (1, 0))],                     # c0 = p0 + l0 = 0
    'p0': [('prof', (0, 1))],                     # p0 = 0
    'l0': [('prof', (1, -1))],                    # l0 = c0 - p0 = 0
}


def nullspace_mod(A):
    """basis (rows) of {x : A x = 0} mod P for a list-of-rows matrix A over Fractions/ints"""
    m, n = len(A), len(A[0])
    M = [[int(Fraction(x).numerator * pow(Fraction(x).denominator, -1, P)) % P for x in row] for row in A]
    piv, r = [], 0
    for c in range(n):
        k = next((i for i in range(r, m) if M[i][c]), None)
        if k is None:
            continue
        M[r], M[k] = M[k], M[r]
        iv = pow(M[r][c], -1, P)
        M[r] = [x * iv % P for x in M[r]]
        for i in range(m):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(x - f * y) % P for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * n
        v[fc] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-M[i][fc]) % P
        basis.append(v)
    return basis


def rank(A):
    A = np.asarray(A, dtype=np.int64) % P
    if A.size == 0 or A.shape[0] == 0 or A.shape[1] == 0:
        return 0
    return nmod_mat(A.shape[0], A.shape[1], [int(x) for x in A.ravel()], P).rank()


def point_on(forms, rng):
    """a random point of the parameter space on the stratum (forms as in STRATA), g0 != 0; returns the point in
    (h0, g0, s0, p0, l0) and the tangent directions split into core and profile ones (as (h0, ..., l0)-vectors)"""
    fc = [list(v) for k, v in forms if k == 'core']
    fp = [list(v) for k, v in forms if k == 'prof']
    tc = nullspace_mod(fc) if fc else [[int(i == j) for j in range(3)] for i in range(3)]
    tp = nullspace_mod(fp) if fp else [[int(i == j) for j in range(2)] for i in range(2)]
    while True:
        cc = [rng.randrange(1, P) for _ in tc]          # one coefficient per tangent vector (the point is ON the stratum)
        cp = [rng.randrange(1, P) for _ in tp]
        core = [sum(c * t[i] for c, t in zip(cc, tc)) % P for i in range(3)]
        prof = [sum(c * t[i] for c, t in zip(cp, tp)) % P for i in range(2)]
        if core[1] != 0:
            break
    for k, v in forms:                                  # assert: the point satisfies every form
        x = core if k == 'core' else prof
        assert sum(int(Fraction(a).numerator * pow(Fraction(a).denominator, -1, P)) * b for a, b in zip(v, x)) % P == 0
    hh, g0, s0 = core
    c0, p0 = prof
    half = pow(2, -1, P)
    pv = [(hh - c0 * half) % P, g0, s0, p0, (c0 - p0) % P]

    def vec(coefs, keys):
        out = [Fraction(0)] * 5
        for c, k in zip(coefs, keys):
            for i in range(5):
                out[i] += c * Fraction(EDIR[k][i])
        return [int(x.numerator * pow(x.denominator, -1, P)) % P for x in out]
    tang_core = [vec(t, CORE) for t in tc]
    tang_prof = [vec(t, PROF) for t in tp]
    return pv, (tang_core, tang_prof)


def build(LTOP, vac, s0zero, n2zero, rng, forms, zero=(), nmax=None):
    pv, tang = point_on(forms, rng)
    T = LTOP
    NPR = T // 2 + 5
    names = list(PARS) + ['a%d' % n for n in range(2, T + 1)] + ['s%d' % n for n in range(1, T)]
    names += ['nr%d' % n for n in range(2, T + 1)] + ['ni%d' % n for n in range(2, T + 1)]
    if not vac:
        names += ['p%d' % n for n in range(1, NPR + 1)] + ['l%d' % n for n in range(1, NPR + 1)]
    POINT.clear()
    for nm in names:
        POINT[nm] = rng.randrange(1, P)
    for nm, x in zip(PARS, pv):
        POINT[nm] = x
    if s0zero:
        POINT['s0'] = 0
    for nm in zero:
        POINT[nm] = 0
    par = {k: 'sym' for k in PARS}
    orig = pcross.SerBase
    pcross.SerBase = DualSerBase
    try:
        SB, LS, info = pcross.crossing(LTOP, par, p=P, nmax=nmax, vac=vac, s0zero=s0zero, n2zero=n2zero,
                                       extra_zero=tuple(zero))
    finally:
        pcross.SerBase = orig
    assert SB.names == names, 'name order differs from the engine'
    conds = pcross.conditions(SB, LS, LTOP)
    rows, labels = [], []
    VALS.clear()
    for n, nm, r, f in conds:
        rows.append(np.zeros(len(names), dtype=np.int64) if f.g is None else f.g.copy())
        labels.append((n + r + 1, n, nm, r))         # stage of the row: n + r <= L - 1
        VALS.append(f.v)
    return names, np.array(rows), labels, pv, tang


def kind(nm):
    return nm.rstrip('0123456789')


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    flags = {a for a in sys.argv[1:] if a.startswith('--')}
    global P
    P = int(args[0])
    LTOP = int(args[1])
    strat = args[2]
    seed = int(args[3]) if len(args) > 3 else 1
    vac, s0zero, n2zero = '--vac' in flags, '--s0zero' in flags or '--n2zero' in flags, '--n2zero' in flags
    zero = tuple(x for a in flags if a.startswith('--zero=') for x in a[7:].split(','))
    nmax = next((int(a[11:]) for a in flags if a.startswith('--maxlevel=')), None)   # solve levels <= nmax only
    forms = []
    for s in strat.split('+'):
        forms += STRATA[s]
    if s0zero:
        forms += STRATA['s0']
    if vac:
        forms += [('prof', (1, 0)), ('prof', (0, 1))]          # c0 = p0 = 0 (unused by the engine)
    rng = random.Random(7919 * seed + LTOP)
    t0 = time.time()
    names, J, labels, pv, tang = build(LTOP, vac, s0zero, n2zero, rng, forms, zero, nmax)
    print('M100 pcounts: p = %d, LTOP = %d%s, %s, stratum %s%s%s%s, seed %d; params (h0,g0,s0,p0,l0) = %s; '
          'tangent dim %d; built in %.1fs' % (P, LTOP, '' if nmax is None else ' (levels <= %d)' % nmax, 'VACUUM' if vac else 'pressure', strat,
                                              ' s0=0' if s0zero else '', ' n2=0' if n2zero else '', ''.join(' %s=0' % z for z in zero), seed, pv,
                                              len(tang[0]) + len(tang[1]), time.time() - t0), flush=True)
    npar = len(PARS)
    dead = set()
    if s0zero:
        dead.add('s0')
    if n2zero:
        dead |= {'nr2', 'ni2'}
    dead |= set(zero)
    ucols = [j for j, nm in enumerate(names) if j >= npar and nm not in dead]
    def pcols(tg):
        return (J[:, :npar] @ np.array(tg, dtype=np.int64).T) % P if len(tg) else np.zeros((len(J), 0), dtype=np.int64)
    Jcore, Jprof = pcols(tang[0]), pcols(tang[1])
    Jpar = np.hstack([Jcore, Jprof])
    vals1 = list(VALS)
    # a row that vanishes identically on the stratum (value 0, gradient 0 along unknowns and stratum directions) is
    # not a condition there (e.g. the stage-5 row (16 hh + g0) s1 of (ii-b) on 16 hh + g0 = 0): dropped
    live = [i for i in range(len(J)) if vals1[i] % P or J[i, ucols].any() or Jpar[i].any()]
    if len(live) < len(J):
        print('rows vanishing identically on the stratum (dropped): %s'
              % ', '.join('%s[X^%d]' % (labels[i][2], labels[i][3]) for i in range(len(J)) if i not in live))
    stage = np.array([labels[i][0] if i in live else 10 ** 6 for i in range(len(J))])
    J2 = None
    if '--idle' in flags:
        rng2 = random.Random(104729 * seed + LTOP + 17)
        names2, J2full, labels2, pv2, tang2 = build(LTOP, vac, s0zero, n2zero, rng2, forms, zero, nmax)
        assert names2 == names and labels2 == labels, 'second build differs in shape'
        J2 = J2full
    print('stage | new rows | rows R | new coords (by kind) | coords S | rank params fixed r_c | + core params | '
          '+ profile params | + all params r_P | S - r_c | R - r_c | R - r_P' + (' | idle (2 pts)' if J2 is not None else ''))
    prev = set()
    for L in range(4, LTOP + 1):
        ri = np.nonzero(stage <= L)[0]
        nnew = int((stage == L).sum())
        if len(ri) == 0:
            continue
        sub = J[np.ix_(ri, ucols)]
        occ = [ucols[k] for k in range(len(ucols)) if sub[:, k].any()]
        new = [names[j] for j in occ if names[j] not in prev]
        prev |= {names[j] for j in occ}
        byk = {}
        for nm in new:
            byk.setdefault(kind(nm), []).append(nm)
        newstr = ' '.join('%s:%s' % (k, ','.join(v[len(k):] for v in vs)) for k, vs in byk.items()) or '-'
        Ju = J[np.ix_(ri, occ)]
        rc = rank(Ju)
        rP = rank(np.hstack([Ju, Jpar[ri]]))
        rK = rank(np.hstack([Ju, Jcore[ri]]))
        rF = rank(np.hstack([Ju, Jprof[ri]]))
        extra = ''
        if J2 is not None:
            Ju2 = J2[np.ix_(ri, occ)]
            extra = ' | %d' % (len(occ) - rank(np.vstack([Ju, Ju2])))
        print('%5d | %3d | %3d | %s | %3d | %3d | %3d (+%d) | %3d (+%d) | %3d (+%d) | %3d | %3d | %3d%s'
              % (L, nnew, len(ri), newstr, len(occ), rc, rK, rK - rc, rF, rF - rc, rP, rP - rc, len(occ) - rc,
                 len(ri) - rc, len(ri) - rP, extra), flush=True)
    if '--check' in flags:
        check(LTOP, vac, s0zero, n2zero, names, J, labels, zero)
    if '--checkslice' in flags:
        check(LTOP, vac, s0zero, n2zero, names, J, labels, zero, slice_=True)
    print('total %.1fs' % (time.time() - t0))


def check(LTOP, vac, s0zero, n2zero, names, J, labels, zero=(), slice_=False):
    """the exact polynomial engine (unpatched) with all five parameters symbolic (slice_: numeric, at the point's
    values; then only the unknown columns are compared): derivatives at POINT"""
    t1 = time.time()
    if slice_:
        par = {k: Fraction(POINT[k]) for k in PARS}
        SB, LS, info = pcross.crossing(LTOP, par, p=P, vac=vac, s0zero=s0zero, n2zero=n2zero, extra_zero=tuple(zero))
        assert list(SB.names) == names[len(PARS):]
        J = J[:, len(PARS):]
        names = names[len(PARS):]
    else:
        par = {k: 'sym' for k in PARS}
        SB, LS, info = pcross.crossing(LTOP, par, p=P, vac=vac, s0zero=s0zero, n2zero=n2zero, extra_zero=tuple(zero))
        assert list(SB.names) == names
    conds = pcross.conditions(SB, LS, LTOP)
    assert [(n + r + 1, n, nm, r) for n, nm, r, f in conds] == labels, 'row labels differ'
    vals = [POINT[nm] for nm in names]
    bad = 0
    for i, (n, nm, r, f) in enumerate(conds):
        for j, v in enumerate(names):
            d = f.derivative(v)
            x = 0 if d.is_zero() else int(d(*vals)) % P
            if x != J[i, j] % P:
                bad += 1
    print('CHECK against the polynomial engine%s (stage %d, %d rows x %d cols): %s (%.1fs)'
          % (' on the slice' if slice_ else '', LTOP, len(conds), len(names), 'OK' if bad == 0 else '%d MISMATCHES' % bad, time.time() - t1))
    if bad:
        sys.exit(3)


if __name__ == '__main__':
    main()
