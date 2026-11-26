"""M63 library.  M40's jet engine (imported by path, unchanged) plus:
  * canonical bases of the symbol kernel at an axis-type point (B0 = u0 = e_z), NOTES.md H0:
        s(psi) = (chi = 0, u = (psi_y, -psi_x, 0)),   psi a monomial x^(n-j) y^j
        g(f)   = (chi = f(x,y), u = 0),               f = Re or Im (x+iy)^n
        kk(k)  = (chi = z k(x,y), u = (z k_x, z k_y, -k)),   k = Re or Im (x+iy)^(n-1)
    even (invariant under the half-turn about e_x): psi even in y, f = Im zeta^n, k = Re zeta^(n-1);
    odd: psi odd in y, f = Re zeta^n, k = Im zeta^(n-1);
  * the slice object: invariant stage-9 jets of a slice (h, g, s) mod p as Galois orbits, and at each orbit the
    affine stage-10 system  A_free f + A_9 e9 + b  in M40's coordinates and in canonical kernel coordinates.
Last updated 2026-11-21 by M63 (Claude Fable 5.2)
"""
import sys, os, time
from fractions import Fraction
from math import comb
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', 'M40')))
from m40_engine import Model, modp, rref, inv      # noqa: E402
import m40_red, m40_point as mp                    # noqa: E402

WORK = os.path.join(HERE, 'work')
os.makedirs(WORK, exist_ok=True)


# ------------------------------------------------------------------ polynomials in (x, y, z) as dicts {(a,b,c): int}
def padd(f, g, cg=1):
    out = dict(f)
    for m, c in g.items():
        v = out.get(m, 0) + cg * c
        if v:
            out[m] = v
        else:
            out.pop(m, None)
    return out


def pscale(f, c):
    return {m: c * v for m, v in f.items() if c * v}


def pd(f, k):
    out = {}
    for m, c in f.items():
        if m[k]:
            mm = list(m); mm[k] -= 1
            out[tuple(mm)] = out.get(tuple(mm), 0) + c * m[k]
    return {m: c for m, c in out.items() if c}


def pmulmon(f, mon):
    return {(m[0] + mon[0], m[1] + mon[1], m[2] + mon[2]): c for m, c in f.items()}


def plap(f):
    return padd(padd(pd(pd(f, 0), 0), pd(pd(f, 1), 1)), pd(pd(f, 2), 2))


def re_im_zeta(n):
    """Re and Im of (x + i y)^n as polynomials in (x, y, z)"""
    re, im = {}, {}
    for j in range(n + 1):
        c = comb(n, j)
        if j % 2 == 0:
            re[(n - j, j, 0)] = c * (-1) ** (j // 2)
        else:
            im[(n - j, j, 0)] = c * (-1) ** ((j - 1) // 2)
    return re, im


def el_stream(psi):
    return {}, [pd(psi, 1), pscale(pd(psi, 0), -1), {}]


def el_g(f):
    return dict(f), [{}, {}, {}]


def el_kk(k):
    z = (0, 0, 1)
    return pmulmon(k, z), [pmulmon(pd(k, 0), z), pmulmon(pd(k, 1), z), pscale(k, -1)]


def canon_elements(n, parity):
    """list of (name, (chi, u)) : the canonical basis of the even / odd part of the level-n symbol kernel"""
    re_n, im_n = re_im_zeta(n)
    re_m, im_m = re_im_zeta(n - 1)
    out = []
    for j in range(n + 1):
        if (j % 2 == 0) == (parity == 'even'):
            out.append(('s%d' % j, el_stream({(n - j, j, 0): 1})))
    out.append(('g', el_g(im_n if parity == 'even' else re_n)))
    out.append(('k', el_kk(re_m if parity == 'even' else im_m)))
    return out


def to_vec(M, el):
    """(chi, u) polynomial dicts -> vector of unknowns of the model's stage (mod p)"""
    R, S, p = M.R, M.S, M.p
    chi, u = el
    a = R.zero()
    for m, c in chi.items():
        a[R.idx[m]] = c % p
    us = []
    for comp in range(3):
        v = R.zero()
        for m, c in u[comp].items():
            v[R.idx[m]] = c % p
        us.append(v)
    # chi must be harmonic: pack reads only the free coefficients; check by unpacking
    X = S.pack(a, us)
    chi2, u2 = S.fields(X)
    assert not np.any((chi2 - a) % p), 'chi not harmonic'
    return X


def canon_basis(M, n, parity):
    """names, V (nunk x d, mod p): canonical basis of the even/odd level-n symbol kernel as vectors of unknowns;
    checked: killed by the level-n symbol, right parity, right dimension."""
    p = M.p
    els = canon_elements(n, parity)
    V = np.stack([to_vec(M, el) for _, el in els], axis=1) % p
    la = M.LA[n]
    cols, rows = la['cols'], la['rows']
    assert not np.any(V[np.setdiff1d(np.arange(M.nunk), cols)]), 'support outside level %d' % n
    Sig = M.Jb2[np.ix_(rows, cols)] % p
    assert not np.any(Sig @ V[cols] % p), 'canonical element not in the symbol kernel'
    sg = M.sgn[cols]
    want = 1 if parity == 'even' else -1
    assert not np.any(V[cols][sg != want]), 'wrong parity'
    assert V.shape[1] == (la['ne'] if parity == 'even' else la['no'])
    return [nm for nm, _ in els], V


def solve_mod(Am, Bm, p):
    """X with Am X = Bm mod p (Am of full column rank; asserts consistency)"""
    n = Am.shape[1]
    Rr, piv = rref(np.hstack([Am % p, Bm % p]), p)
    assert list(piv[:n]) == list(range(n)), 'not of full column rank'
    assert all(c < n for c in piv), 'inconsistent'
    return Rr[:n, n:] % p


def to_canon(M, n, parity):
    """names, Tm: canonical coordinates = Tm . (M40's kernel coordinates e<n>_* or o<n>_*)"""
    names, V = canon_basis(M, n, parity)
    la = M.LA[n]
    Kb = la['Kp'] if parity == 'even' else la['Km']
    Tm = solve_mod(V[la['cols']], Kb, M.p)
    return names, Tm


# ------------------------------------------------------------------ linear algebra over K (lists of lists)
def kmat(Am, K):
    return [[K(int(x)) for x in row] for row in Am]


def kmul(Am, Bm, K):
    z = K(0)
    return [[sum((a * b for a, b in zip(row, col)), z) for col in zip(*Bm)] for row in Am]


def ktrans(Am):
    return [list(r) for r in zip(*Am)]


def in_Fp(x, p):
    return (x ** p - x).is_zero()


def kstr(x, p):
    """short string: the residue (symmetric representative) if x is in F_p, else '*'"""
    if x.is_zero():
        return '0'
    if in_Fp(x, p):
        v = int(str(x)) if str(x).lstrip('-').isdigit() else None
        if v is None:
            return 'c'
        return str(v if v <= p // 2 else v - p)
    return '*'


def ratstr(v, p, bound=None):
    """rational reconstruction n/d of a residue with |n|, d <= bound (default: sqrt(p/2), where it is unique), else
    the symmetric residue in brackets"""
    v = int(v) % p
    if v == 0:
        return '0'
    sv = v if v <= p // 2 else v - p
    if abs(sv) < min(2000000, p // 8):
        return '%d' % sv
    if bound is None:
        bound = int((p // 2) ** 0.5)
    r0, r1, t0, t1 = p, v, 0, 1
    while r1 > bound:
        qq = r0 // r1
        r0, r1 = r1, r0 - qq * r1
        t0, t1 = t1, t0 - qq * t1
    n, d = r1, t1
    if d < 0:
        n, d = -n, -d
    if d == 0 or d > bound or (n - v * d) % p:
        return '[%d]' % (v if v <= p // 2 else v - p)
    return '%d' % n if d == 1 else '%d/%d' % (n, d)


# ------------------------------------------------------------------ slices
class Slice:
    """invariant stage-9 jets over (h, g, s) mod p (chart q != 0 when s = 0), with M40's models of stages 9 and 10"""

    def __init__(self, p, h, g, s, verbose=True, chart=None):
        t0 = time.time()
        self.p = p
        self.hgs = tuple(Fraction(a) for a in (h, g, s))
        h, g, s = self.hgs
        self.M9 = Model(p, 9, verbose=False)
        self.M10 = Model(p, 10, verbose=False)
        self.B = self.M9.build(h, g, s, verbose=False, extra_vars=['zz'])
        self.B10 = self.M10.build(h, g, s, verbose=False)
        assert self.M10.validate(self.B10, verbose=False)
        self.Rd = m40_red.reduce_even(self.B, verbose=False)
        gens = self.B['gens']
        self.q = 2 * m40_red.compose(self.B['extras']['u2_200'], self.Rd['esub'])
        self.r = 2 * m40_red.compose(self.B['extras']['u1_200'], self.Rd['esub'])
        if chart is None:
            chart = 'i' if modp(s, p) != 0 else 'A'
        self.chart = chart
        if chart == 'i' or chart == 'all':
            polys, vs = list(self.Rd['inv']), self.Rd['ev']
        elif chart == 'A':
            polys, vs = list(self.Rd['inv']) + [gens['zz'] * self.q - 1], self.Rd['ev'] + ['zz']
        elif chart == 'B':
            polys, vs = list(self.Rd['inv']) + [self.q, gens['zz'] * self.r - 1], self.Rd['ev'] + ['zz']
        else:
            raise ValueError(chart)
        path = os.path.join(WORK, 'sl_%d.ms' % os.getpid())
        self.status, self.orbits = mp.solve_points(polys, vs, p, path)
        for x in os.listdir(WORK):
            if x.startswith('sl_%d.' % os.getpid()):   # the dot: pid 123 must not delete pid 1234's files (M96 REVIEW, Errors 5)
                os.remove(os.path.join(WORK, x))
        self.free = list(self.Rd['free'])
        self.e9 = [n for n in self.M10.enames if n.startswith('e9_')]
        self.names9 = [n for n in self.B['names'] if n.startswith('e')]       # e3_* .. e8_*
        self.names10 = self.B10['names']
        self.eqs10 = [(tuple(int(x) for x in mon), f) for stg, mon, f in self.B10['inv'] if stg == 10]
        self.mons10 = [m for m, f in self.eqs10]
        if verbose:
            print('slice (%s,%s,%s) p=%d chart %s: %s, %d points in %d orbits (degrees %s); free %s (%.1fs)'
                  % (h, g, s, p, chart, self.status, sum(o.deg for o in self.orbits), len(self.orbits),
                     sorted(o.deg for o in self.orbits), self.free, time.time() - t0), flush=True)

    def point(self, ob, free_vals=None):
        """all even coordinates of levels <= 8 at the orbit (free coordinates: free_vals, name -> int or K element)"""
        K = ob.K
        B, Rd = self.B, self.Rd
        names = B['names']
        vals = {}
        for n in Rd['ev']:
            vals[n] = ob.coords[n]
        for n in Rd['free']:
            v = (free_vals or {}).get(n, 0)
            vals[n] = v if not isinstance(v, int) else K(v)
        cache = {}
        out = dict(vals)
        for i, n in enumerate(names):
            if n in Rd['elim']:
                out[n] = mp.eval_poly(Rd['esub'][i], names, vals, K, cache)
        return out

    def F10(self, ob, vals9, e9vals=None):
        K = ob.K
        v = dict(vals9)
        for n in self.e9:
            x = (e9vals or {}).get(n, 0)
            v[n] = x if not isinstance(x, int) else K(x)
        cache = {}
        return [mp.eval_poly(f, self.names10, v, K, cache) for m, f in self.eqs10]

    def system(self, ob, free_base=None, check=True, seed=11):
        """A_free (12 x 5), A_9 (12 x 7), b (12), Dfree (dict name -> 5 entries: the free directions in all even
        coordinates of levels <= 8) at the orbit; base point: free coordinates = free_base (default 0)."""
        K = ob.K
        p = self.p
        base = dict(free_base or {})
        v0 = self.point(ob, base)
        b = self.F10(ob, v0)
        Af, Dfree = [], {n: [] for n in self.names9}
        for n in self.free:
            fv = dict(base); fv[n] = (fv.get(n, 0) + 1)
            v1 = self.point(ob, fv)
            F1 = self.F10(ob, v1)
            Af.append([x - y for x, y in zip(F1, b)])
            for m in self.names9:
                Dfree[m].append(v1[m] - v0[m])
        A9 = []
        for n in self.e9:
            F1 = self.F10(ob, v0, {n: 1})
            A9.append([x - y for x, y in zip(F1, b)])
        Af = ktrans(Af); A9 = ktrans(A9)
        if check:
            import random
            rnd = random.Random(seed)
            fv = {n: base.get(n, 0) + rnd.randrange(1, p) for n in self.free}
            ev = {n: rnd.randrange(1, p) for n in self.e9}
            v1 = self.point(ob, fv)
            F1 = self.F10(ob, v1, ev)
            ok = True
            for i in range(len(b)):
                pred = b[i]
                for j, n in enumerate(self.free):
                    pred = pred + Af[i][j] * K(fv[n] - base.get(n, 0))
                for j, n in enumerate(self.e9):
                    pred = pred + A9[i][j] * K(ev[n])
                ok &= (pred - F1[i]).is_zero()
            for m in self.names9:
                pred = v0[m]
                for j, n in enumerate(self.free):
                    pred = pred + Dfree[m][j] * K(fv[n] - base.get(n, 0))
                ok &= (pred - v1[m]).is_zero()
            assert ok, 'the stage-10 system or the fibre is not affine in the free coordinates'
        return dict(Af=Af, A9=A9, b=b, Dfree=Dfree, v0=v0)


def zclass(mons):
    """rows by z-exponent: dict c -> list of row indices"""
    out = {}
    for i, m in enumerate(mons):
        out.setdefault(m[2], []).append(i)
    return out
