"""M148 referee: independent re-derivation of the identities M148's proof takes from the field and the rows.

Own code (plain Python, exact Fractions; own parser of rows/field.txt and rows/rows_chart.txt; no Singular, no
laurent.py).  Usage:  SW_CORES=10-13 swarm/sw run M148 swarm/M148/review/ref_check.py ROWSDIR
Parts:
  F  field, symbolic in all constants: degree bounds and top parts (K3 (2)); A^(1) = the alpha_a, alpha_u, alpha_v of
     result.md Sec. 5; b_E (both directions) has no positive power of t.
  L  Lemma 5, symbolic: on the line bundle the a^2 (u, v equations) and a^3 (eta equation) coefficients vanish and
     the next coefficients are the three lines of (5.1), with alpha's typed from result.md and b_E from the field.
  X  Prop. 6, Step B, symbolic: Xi (6.3) from s0 = -(Y/2) tau0 and line 1; Xi has no positive power of t; its
     limit on B_k1 and Xi on B_0 as printed in result.md (both directions).
  R  rows at random rational points (exact): fam_a identity 64 t^2 T5 - 384 T3 = -8 m^5 t^3 c d (c+d) with top
     weight 10; fam_bc C1 (rows 0, 1: leading form = cof * Lam), C2 (Theta), C3 (quadratic) on both sides.
Each check prints OK or FAIL; the script exits with status 1 if any check fails."""
import sys, os, random, re
from fractions import Fraction as Fr

ROWS = sys.argv[1] if len(sys.argv) > 1 else "rows"
FAILS = []


def report(name, ok, extra=""):
    print("%-70s %s %s" % (name, "OK" if ok else "FAIL", extra), flush=True)
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- Laurent polynomials over Q, dict representation
V = ['a', 't', 'c', 'd', 'u', 'v', 'e', 'dl', 'hF', 'hFF', 'hFFF', 'hFFFF', 'k', 'omG', 'lFF', 'lFG', 'lGG',
     'mFFF', 'mFFG', 'mFGG', 'mGGG', 'u0', 'v0', 'e1', 'e0', 'Xu0', 'Zu0', 'Xv0', 'Zv0', 'Xe1', 'Ze1', 'Xe0', 'Ze0', 'k1']
IX = {n: i for i, n in enumerate(V)}
NV = len(V)
ZERO = (0,) * NV


class P:
    __slots__ = ('d',)

    def __init__(self, d=None):
        self.d = d if d is not None else {}

    @staticmethod
    def const(x):
        return P({ZERO: Fr(x)}) if x != 0 else P()

    @staticmethod
    def var(n, p=1):
        e = [0] * NV
        e[IX[n]] = p
        return P({tuple(e): Fr(1)})

    def copy(self):
        return P(dict(self.d))

    def __add__(self, o):
        if not isinstance(o, P):
            o = P.const(o)
        r = dict(self.d)
        for m, c in o.d.items():
            x = r.get(m, 0) + c
            if x:
                r[m] = x
            else:
                r.pop(m, None)
        return P(r)

    __radd__ = __add__

    def __neg__(self):
        return P({m: -c for m, c in self.d.items()})

    def __sub__(self, o):
        if not isinstance(o, P):
            o = P.const(o)
        return self + (-o)

    def __rsub__(self, o):
        return P.const(o) - self

    def __mul__(self, o):
        if not isinstance(o, P):
            o = Fr(o)
            return P({m: c * o for m, c in self.d.items()}) if o else P()
        r = {}
        for m1, c1 in self.d.items():
            for m2, c2 in o.d.items():
                m = tuple(x + y for x, y in zip(m1, m2))
                x = r.get(m, 0) + c1 * c2
                if x:
                    r[m] = x
                else:
                    r.pop(m, None)
        return P(r)

    __rmul__ = __mul__

    def __pow__(self, n):
        r = P.const(1)
        for _ in range(n):
            r = r * self
        return r

    def iszero(self):
        return not self.d

    def diff(self, n):
        i = IX[n]
        r = {}
        for m, c in self.d.items():
            if m[i]:
                mm = list(m)
                mm[i] -= 1
                r[tuple(mm)] = c * m[i]
        return P(r)

    def coeff(self, n, p):
        """coefficient of n^p (as a polynomial without n)"""
        i = IX[n]
        r = {}
        for m, c in self.d.items():
            if m[i] == p:
                mm = list(m)
                mm[i] = 0
                r[tuple(mm)] = c
        return P(r)

    def maxdeg(self, n):
        i = IX[n]
        return max((m[i] for m in self.d), default=None)

    def subs(self, sub):
        """substitute variables by polynomials; a negative power needs a monomial"""
        idx = {IX[n]: q for n, q in sub.items()}
        cache = {}

        def pw(i, p):
            key = (i, p)
            if key not in cache:
                q = idx[i]
                if p >= 0:
                    cache[key] = q ** p
                else:
                    assert len(q.d) == 1, "negative power of a non-monomial"
                    (m, c), = q.d.items()
                    cache[key] = P({tuple(-x * (-p) for x in m): Fr(1) / c ** (-p)})
            return cache[key]

        r = P()
        acc = {}
        for m, c in self.d.items():
            rest = list(m)
            term = P({ZERO: c})
            for i in idx:
                if m[i]:
                    rest[i] = 0
                    term = term * pw(i, m[i])
            mono = P({tuple(rest): Fr(1)})
            term = term * mono
            for mm, cc in term.d.items():
                x = acc.get(mm, 0) + cc
                if x:
                    acc[mm] = x
                else:
                    acc.pop(mm, None)
        return P(acc)

    def __eq__(self, o):
        if not isinstance(o, P):
            o = P.const(o)
        return (self - o).iszero()

    def __repr__(self):
        if not self.d:
            return "0"
        out = []
        for m, c in sorted(self.d.items()):
            mon = "*".join("%s^%d" % (V[i], x) if x != 1 else V[i] for i, x in enumerate(m) if x)
            out.append("(%s)%s" % (c, ("*" + mon) if mon else ""))
        return " + ".join(out)


def parse_file(path):
    """returns {name: list of (Fraction, {var: exp})}; ti, ci, di -> negative powers; omF kept as a variable"""
    out = {}
    for line in open(path):
        line = line.strip()
        if not line.startswith("poly "):
            continue
        name, rhs = line[5:].split("=", 1)
        rhs = rhs.strip().rstrip(";")
        terms = []
        for tok in re.findall(r'[+-]?[^+-]+', rhs):
            sign = -1 if tok[0] == '-' else 1
            tok = tok.lstrip('+-')
            coef = Fr(sign)
            mon = {}
            for f in tok.split('*'):
                if re.fullmatch(r'\d+(/\d+)?', f):
                    coef *= Fr(f)
                    continue
                if '^' in f:
                    vn, ex = f.split('^')
                    ex = int(ex)
                else:
                    vn, ex = f, 1
                if vn in ('ti', 'ci', 'di'):
                    vn, ex = vn[0], -ex
                mon[vn] = mon.get(vn, 0) + ex
            terms.append((coef, mon))
        out[name.strip()] = terms
    return out


def to_P(terms):
    """omF -> 12 k + 4"""
    acc = P()
    omF = P.var('k') * 12 + 4
    for coef, mon in terms:
        term = P.const(coef)
        rest = [0] * NV
        for vn, ex in mon.items():
            if vn == 'omF':
                term = term * omF ** ex
            else:
                rest[IX[vn]] += ex
        acc = acc + term * P({tuple(rest): Fr(1)})
    return acc


def vdeg(m):
    return m[IX['a']] + m[IX['u']] + m[IX['v']] + 2 * m[IX['e']]


def vpart(p, deg):
    return P({m: c for m, c in p.d.items() if vdeg(m) == deg})


def vmax(p):
    return max(vdeg(m) for m in p.d)


field = parse_file(os.path.join(ROWS, "field.txt"))
F = {n: to_P(tt) for n, tt in field.items()}
a, t, c, d, u, v, e = (P.var(n) for n in 'atcduve')
dl, hF, k, omG = P.var('dl'), P.var('hF'), P.var('k'), P.var('omG')
ti, ci, di = P.var('t', -1), P.var('c', -1), P.var('d', -1)
s = u + v
G = k * 12 * Fr(1, 16) * ti * ci * di          # (omF - 4)/(16 t c d), omF = 12 k + 4
Y = k * ti * ci * di                           # 4/3 G = k/(t c d)
sigma = dl * t + 2 * (c - d)
tau0 = 2 * (c + d) - dl * t

print("=== Part F: the field ===")
# degree bounds and top parts
tops = {'D_t': (1, -2 * a * t), 'D_c': (1, c * u), 'D_d': (1, d * v), 'D_a': (2, -a * a),
        'D_u': (2, G * a * a - Fr(1, 4) * a * s + e - u * s), 'D_v': (2, G * a * a - Fr(1, 4) * a * s - e - v * s),
        'D_e': (3, Fr(5, 4) * a * a * (v - u) + Fr(5, 2) * a * e - e * s)}
for n, (dg, top) in tops.items():
    report("F1 %s: velocity degree <= %d, top part = (K3)(2)" % (n, dg), vmax(F[n]) <= dg and vpart(F[n], dg) == top)
report("F1 D_u = A + e - u^2, D_v = A - e - v^2", F['D_u'] == F['A'] + e - u * u and F['D_v'] == F['A'] - e - v * v)
report("F1 A free of e", F['A'].maxdeg('e') == 0)
# alpha's as typed from result.md Sec. 5
kap = k
al_a = (hF * omG * Fr(1, 8) * ti * ci * di + kap * dl * Fr(3, 4) * ci * di + dl * omG * Fr(1, 8) * (ci - di)
        + Fr(3, 16) * ti * (ci + di) + (c + d) * Fr(1, 2))
al_u = Fr(1, 16) * ti * di - dl * t * Fr(1, 4) - c - d
al_v = Fr(1, 16) * ti * ci - c - d
A1 = vpart(F['A'], 1)
report("F2 A^(1) = alpha_a a + alpha_u u + alpha_v v (result.md Sec. 5)", A1 == al_a * a + al_u * u + al_v * v)
report("F2 (1.1) alpha_u - alpha_v = (c-d)/(16tcd) - dl t/4", al_u - al_v == (c - d) * Fr(1, 16) * ti * ci * di - dl * t * Fr(1, 4))
A2 = vpart(F['A'], 2)
report("F2 A^(2) = G a^2 - a s/4 - u v", A2 == G * a * a - a * s * Fr(1, 4) - u * v)
E2 = vpart(F['D_e'], 2)
bE = {}
for dirn, pt in ((1, {'a': P.const(1), 'u': Y, 'v': P(), 'e': Y * Fr(1, 2)}),
                 (2, {'a': P.const(1), 'u': P(), 'v': Y, 'e': -Y * Fr(1, 2)})):
    bE[dirn] = E2.subs(pt)
    report("F3 b_E (direction %d) has no positive power of t" % dirn, bE[dirn].maxdeg('t') <= 0,
           "(max t-exponent %s)" % bE[dirn].maxdeg('t'))
    print("    t^0 part of b_E, direction %d:" % dirn, bE[dirn].coeff('t', 0))

print("=== Part L: Lemma 5 on the line bundle, from the field ===")
X = {g: P.var('X' + g) for g in ('u0', 'v0', 'e1', 'e0')}
Z = {g: P.var('Z' + g) for g in ('u0', 'v0', 'e1', 'e0')}
u0, v0, e1, e0 = (P.var(n) for n in ('u0', 'v0', 'e1', 'e0'))
s0, m0 = u0 + v0, u0 - v0
for dirn in (1, 2):
    if dirn == 1:
        U, Vv, Et = Y * a + u0, v0, Y * Fr(1, 2) * a * a + e1 * a + e0
    else:
        U, Vv, Et = u0, Y * a + v0, -Y * Fr(1, 2) * a * a + e1 * a + e0
    Dvar = {'t': t * (tau0 - 2 * a), 'c': c * (U + sigma), 'd': d * (Vv - sigma), 'a': hF - a * a - 2 * dl * t * c}
    for g in ('u0', 'v0', 'e1', 'e0'):
        Dvar[g] = a * X[g] + Z[g]

    def Dl(f):
        r = P()
        for n, q in Dvar.items():
            df = f.diff(n)
            if not df.iszero():
                r = r + df * q
        return r

    line = {'u': U, 'v': Vv, 'e': Et}
    Aon = F['A'].subs(line)
    Eon = F['D_e'].subs(line)
    E1 = Dl(U) - (Aon + Et - U * U)
    E2_ = Dl(Vv) - (Aon - Et - Vv * Vv)
    E3 = Dl(Et) - Eon
    report("L dir %d: a-degrees of the u, v, eta equations <= 2, 2, 3" % dirn,
           E1.maxdeg('a') <= 2 and E2_.maxdeg('a') <= 2 and E3.maxdeg('a') <= 3)
    report("L dir %d: top coefficients a^2, a^2, a^3 vanish" % dirn,
           E1.coeff('a', 2).iszero() and E2_.coeff('a', 2).iszero() and E3.coeff('a', 3).iszero())
    al_w = al_u if dirn == 1 else al_v
    sg = 1 if dirn == 1 else -1
    xs = X['u0'] + X['v0']
    xm = X['u0'] - X['v0']
    line1 = -(Fr(1, 2) + Y) * s0 + Y * tau0 + 2 * al_a + 2 * Y * al_w
    line2 = 2 * e1 - Y * m0 + sg * Y * tau0
    line3 = (Fr(7, 2) - Y) * e1 - Fr(5, 4) * m0 + sg * Y * Fr(1, 2) * tau0 + bE[dirn]
    report("L dir %d: (5.1) line 1 = a^1-coefficient of D(u+v) - (2A-u^2-v^2)" % dirn,
           (E1 + E2_).coeff('a', 1) == xs - line1)
    report("L dir %d: (5.1) line 2 = a^1-coefficient of D(u-v) - (2eta-u^2+v^2)" % dirn,
           (E1 - E2_).coeff('a', 1) == xm - line2)
    report("L dir %d: (5.1) line 3 = a^2-coefficient of D(eta) - E" % dirn, E3.coeff('a', 2) == X['e1'] - line3)
    # the other functions of (5.1) have no positive power of t
    for nm, q in (("Y tau0", Y * tau0), ("alpha_a", al_a), ("Y alpha_u/v", Y * al_w)):
        report("L dir %d: %s has no positive power of t" % (dirn, nm), q.maxdeg('t') <= 0)

print("=== Part X: Prop. 6, Step B ===")
k1 = P.var('k1')
for dirn in (1, 2):
    cc = c if dirn == 1 else d
    al_w = al_u if dirn == 1 else al_v

    def xi(f):                                   # xi_1 = -2t d_t + Y c d_c ; xi_2 = -2t d_t + Y d d_d
        return -2 * t * f.diff('t') + Y * cc * f.diff('c' if dirn == 1 else 'd')

    s0B = -Y * Fr(1, 2) * tau0
    lhs = xi(s0B)
    rhs = -(Fr(1, 2) + Y) * s0B + Y * tau0 + 2 * al_a + 2 * Y * al_w
    Xi = Fr(9, 4) * Y * tau0 + Y * Y * cc + Y * dl * t + 2 * al_a + 2 * Y * al_w
    report("X dir %d: rhs - lhs of line 1 with s0 = -(Y/2)tau0 equals Xi (6.3)" % dirn, rhs - lhs == Xi)
    report("X dir %d: Xi has no positive power of t" % dirn, Xi.maxdeg('t') <= 0)
    # limit on B_k1: t^0 part at c = k1/d
    X0 = Xi.coeff('t', 0)
    lim = X0.subs({'c': k1 * di})
    ki1 = P.var('k1', -1)
    want = (dl * omG * Fr(1, 4) * ki1 + 1) * d + (k1 - dl * omG * Fr(1, 4)) * di
    cst = -k * dl * Fr(1, 4) * ki1 if dirn == 1 else k * dl * Fr(1, 4) * ki1
    report("X dir %d: lim Xi on B_k1 = (dl omG/(4k1)+1) d + (k1 - dl omG/4)/d %s k dl/(4k1)" % (dirn, "-" if dirn == 1 else "+"),
           lim == want + cst)
    # B_0: c = k/(2 t d)   (direction 2: same surface, c = k/(2td))
    XB0 = Xi.subs({'c': k * Fr(1, 2) * ti * di})
    kinv = P.var('k', -1)
    wantB0 = (-dl * Fr(1, 2) * t * (1 if dirn == 1 else -1) + dl * omG * Fr(1, 2) * kinv * t * d
              + (6 + Fr(3, 4) * kinv) * d + hF * omG * Fr(1, 2) * kinv - dl * omG * Fr(1, 4) * di
              + (5 * k + Fr(5, 8)) * ti * di)
    if dirn == 1:
        report("X dir 1: Xi on B_0 as printed in result.md (6.3 ff.)", XB0 == wantB0)
    else:
        diffp = XB0 - wantB0
        print("    dir 2: Xi on B_0 minus the direction-1 formula with +dl/2 t:", diffp)
    report("X dir %d: coefficient of t^1 d^0 of Xi on B_0 = %s dl/2" % (dirn, "-" if dirn == 1 else "+"),
           XB0.coeff('t', 1).coeff('d', 0) == dl * Fr(-1 if dirn == 1 else 1, 2))

print("=== Part R: rows at random rational points (exact) ===")
rows = parse_file(os.path.join(ROWS, "rows_chart.txt"))
names = ['R0_Xi', 'R1_W12', 'R2_W21', 'R3_H04', 'R4_H13', 'R5_H22', 'R6_H31', 'R7_H40']
CONSTS = ['dl', 'hF', 'hFF', 'hFFF', 'hFFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG', 'mFFF', 'mFFG', 'mFGG', 'mGGG']


def zmul(p, q):
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                if y:
                    r[i + j] += x * y
    return r


def zadd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def zeval(terms, val):
    """val: var -> z-polynomial (list) or Fraction; returns the z-polynomial of the row"""
    cache = {}

    def pw(vn, ex):
        key = (vn, ex)
        if key not in cache:
            x = val[vn]
            if isinstance(x, list):
                assert ex >= 0
                r = [Fr(1)]
                for _ in range(ex):
                    r = zmul(r, x)
                cache[key] = r
            else:
                cache[key] = [x ** ex]
        return cache[key]

    acc = [Fr(0)]
    for coef, mon in terms:
        term = [coef]
        for vn, ex in mon.items():
            term = zmul(term, pw(vn, ex))
        acc = zadd(acc, term)
    while len(acc) > 1 and acc[-1] == 0:
        acc.pop()
    return acc


def rnd():
    while True:
        x = Fr(random.randint(-40, 40), random.randint(1, 13))
        if x:
            return x


random.seed(20261207)
# fam_a
okA, okW = True, True
for trial in range(3):
    val = {n: rnd() for n in ['t', 'c', 'd'] + CONSTS}
    aa, ss, mm, ee = rnd(), rnd(), rnd(), rnd()
    val.update({'a': [0, aa], 'u': [0, ss / 2, mm / 2], 'v': [0, ss / 2, -mm / 2], 'e': [0, 0, 0, ee]})
    T = {}
    for nm in ('R3_H04', 'R5_H22'):
        zp = zeval(rows[nm], val)
        okW &= (len(zp) - 1 == 10)
        T[nm] = zp[10]
    tt, c_, d_ = val['t'], val['c'], val['d']
    okA &= (64 * tt ** 2 * T['R5_H22'] - 384 * T['R3_H04'] == -8 * mm ** 5 * tt ** 3 * c_ * d_ * (c_ + d_))
report("R fam_a: rows 3, 5 have top weight 10 in (a,s,m,e) = (1,1,2,3) (3 random points)", okW)
report("R fam_a: 64 t^2 T5 - 384 T3 = -8 m^5 t^3 c d (c+d) (3 random points)", okA)

# fam_bc: side 1 (type (b)): coordinates (a, u, v, rho = A + e); side 2 (type (c)): (a, v, u, rho = A - e)
Aterms = field['A']
for side in (1, 2):
    for (wa, wV, wr) in ((1, 2, 2), (2, 3, 4), (3, 4, 6)):
        okC1, okC2 = True, True
        for trial in range(3):
            val = {n: rnd() for n in ['t', 'c', 'd'] + CONSTS}
            u1, mu = rnd(), rnd()
            X_ = val['d'] if side == 1 else val['c']
            if wa == 1:
                rho_pt = X_ * mu + u1 ** 2 + Fr(3, 2) * u1 + Fr(9, 8)
                Theta = (256 * u1 + 328) * mu * X_ + 96 * u1 ** 2 + 104 * u1 - 81
            else:
                rho_pt = u1 ** 2 + Fr(3, 2) * u1 + Fr(9, 8)
                Theta = 96 * u1 ** 2 + 104 * u1 - 81
            # (i) C1 at a random point (a, small, V, rho)
            aa, sm, VV, rr = rnd(), rnd(), rnd(), rnd()
            zs = {}
            zs['a'] = [0] * wa + [aa]
            small, large = ('u', 'v') if side == 1 else ('v', 'u')
            zs[small] = [0] * wa + [sm]
            zs[large] = [0] * wV + [VV]
            vv = dict(val)
            vv.update(zs)
            Az = zeval(Aterms, vv)
            rhoz = [0] * wr + [rr]
            vv['e'] = zadd(rhoz, [-x for x in Az]) if side == 1 else zadd(Az, [-x for x in rhoz])
            Lam = 9 * aa ** 2 + 12 * aa * sm + 8 * sm ** 2 - 8 * rr + (8 * X_ * VV if wa == 1 else 0)
            tt, c_, d_ = val['t'], val['c'], val['d']
            if side == 1:
                cof = {0: 2 * VV ** 2 * tt ** 2 * c_ * d_, 1: -18 * VV ** 3 * tt * c_ * d_}
            else:
                cof = {0: 2 * VV ** 2 * tt ** 2 * c_ * d_, 1: -6 * VV ** 3 * tt * c_ * d_}
            wl = {0: 2 * wV + 2 * wa, 1: 3 * wV + 2 * wa}
            for l in (0, 1):
                zp = zeval(rows[names[l]], vv)
                okC1 &= (len(zp) - 1 == wl[l]) and zp[wl[l]] == cof[l] * Lam
            # (ii) C2/C3 at the point (1, u1, mu, rho_pt)
            vv = dict(val)
            vv['a'] = [0] * wa + [Fr(1)]
            vv[small] = [0] * wa + [u1]
            vv[large] = [0] * wV + [mu]
            Az = zeval(Aterms, vv)
            rhoz = [0] * wr + [rho_pt]
            vv['e'] = zadd(rhoz, [-x for x in Az]) if side == 1 else zadd(Az, [-x for x in rhoz])
            N, CF = {}, {}
            for l in (0, 1):
                zp = zeval(rows[names[l]], vv)
                zp = zp + [Fr(0)] * (wl[l] + 1 - len(zp))
                okC2 &= (zp[wl[l]] == 0) if len(zp) == wl[l] + 1 else False
                N[l] = zp[wl[l] - 1]
            cof0 = 2 * mu ** 2 * tt ** 2 * c_ * d_
            cof1 = (-18 if side == 1 else -6) * mu ** 3 * tt * c_ * d_
            pref = (-6 if side == 1 else -2) * mu ** 4 * tt ** 3 * c_ ** 2 * d_ ** 2
            okC2 &= (N[1] * cof0 - N[0] * cof1 == pref * Theta)
        report("R side %d weights (%d,%d,%d,%d): C1 rows 0,1 leading form = cof*Lam" % (side, wa, wa, wV, wr), okC1)
        report("R side %d weights (%d,%d,%d,%d): C2/C3 N1 cof0 - N0 cof1 = pref * %s" % (
            side, wa, wa, wV, wr, "Theta" if wa == 1 else "(96u1^2+104u1-81)"), okC2)

# C4: rational roots of P and of the quadratic (rational root test, exact)
def has_rational_root(coeffs):
    from itertools import product
    lead, const = coeffs[0], coeffs[-1]
    def divs(n):
        n = abs(n)
        return [x for x in range(1, n + 1) if n % x == 0]
    for p in divs(const):
        for q in divs(lead):
            for sgn in (1, -1):
                r = Fr(sgn * p, q)
                if sum(cf * r ** (len(coeffs) - 1 - i) for i, cf in enumerate(coeffs)) == 0:
                    return True
    return False
report("C4 96x^3-632x^2-1293x-288 has no rational root (so irreducible)", not has_rational_root([96, -632, -1293, -288]))
report("C4 96x^2+104x-81 has no rational root (so irreducible)", not has_rational_root([96, 104, -81]))
report("(3.7) P(x) = -(32x+41)(9+20x) - (96x^2+104x-81)(1-x)",
       all(96 * x ** 3 - 632 * x ** 2 - 1293 * x - 288 == -(32 * x + 41) * (9 + 20 * x) - (96 * x ** 2 + 104 * x - 81) * (1 - x)
           for x in range(-5, 6)))
print("FAILED:", FAILS if FAILS else "none")
sys.exit(1 if FAILS else 0)
