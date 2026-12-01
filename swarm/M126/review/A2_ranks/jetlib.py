"""Independent re-implementation (referee helper A2) of the jet-space Jacobians of M126, Section 6.2 / 7d.

Everything is exact over Q(i).  A Gaussian rational is a pair (re, im) of flint.fmpq.

Truncated bivariate series: a quantity f(s, t) = sum_{k<=T} t^k f_k(s), f_k a Gaussian series mod s^L, stored as
a list of T+1 pairs (re_k, im_k) of flint.fmpq_poly in s (each truncated to length L).

D^j phi at a jet p, and its derivatives along a straight line p + t v, are obtained by evaluating phi along the
curve of jets through p + t v that obeys the D-relations (Q(s) = Taylor polynomial of the Q_j, K, g, Kb, gb from
the ODEs (L2) solved by Picard iteration, u = 1/K), as Taylor coefficients in s (j!) and t (k!).
"""
import re
from math import factorial
import sympy
from flint import fmpq, fmpq_poly, fmpq_mat

POLYDIR = '/home/d92/Code/mhd/swarm/M126/review/lanepolys'
CONSTS = ['hF', 'hFF', 'omF', 'omG', 'hFFF', 'lFF', 'lFG', 'lGG']

# ---------------------------------------------------------------- Gaussian rationals
G0 = (fmpq(0), fmpq(0))
G1 = (fmpq(1), fmpq(0))
GI = (fmpq(0), fmpq(1))


def G(a, b=0):
    return (fmpq(a) if not isinstance(a, fmpq) else a, fmpq(b) if not isinstance(b, fmpq) else b)


def gq(num, den=1, inum=0, iden=1):
    return (fmpq(num, den), fmpq(inum, iden))


def gadd(a, b): return (a[0] + b[0], a[1] + b[1])
def gsub(a, b): return (a[0] - b[0], a[1] - b[1])
def gmul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def gneg(a): return (-a[0], -a[1])
def gconj(a): return (a[0], -a[1])
def giszero(a): return a[0] == 0 and a[1] == 0


def ginv(a):
    n = a[0] * a[0] + a[1] * a[1]
    return (a[0] / n, -a[1] / n)


def gpow(a, n):
    r = G1
    for _ in range(n):
        r = gmul(r, a)
    return r


def gstr(a):
    if a[1] == 0:
        return str(a[0])
    return f'({a[0]} + {a[1]}*I)'


# ---------------------------------------------------------------- polynomials
def load_poly(name):
    """terms: list of (coef Gaussian, ((var, exp), ...)), from lanepolys/<name>.txt"""
    txt = open(f'{POLYDIR}/{name}.txt').read().strip().replace('^', '**')
    names = sorted(set(re.findall(r'[A-Za-z_][A-Za-z_0-9]*', txt)) - {'I'})
    syms = {n: sympy.Symbol(n) for n in names}
    expr = sympy.sympify(txt, locals=syms)
    P = sympy.Poly(expr, *[syms[n] for n in names], domain='QQ_I')
    terms = []
    for mon, c in P.as_dict(native=True).items():
        coef = (fmpq(int(c.x.numerator), int(c.x.denominator)), fmpq(int(c.y.numerator), int(c.y.denominator)))
        terms.append((coef, tuple((names[i], e) for i, e in enumerate(mon) if e)))
    terms.sort(key=lambda t: t[1])
    return terms


def _conjname(v):
    m = re.fullmatch(r'(K|g|u|Q)(b?)(\d+)', v)
    if not m:
        return v
    return m.group(1) + ('' if m.group(2) else 'b') + m.group(3)


def conj_poly(terms):
    """formal conjugation: K<->Kb, g<->gb, u<->ub, Qj<->Qbj, I->-I, constants fixed"""
    out = [(gconj(c), tuple(sorted((_conjname(v), e) for v, e in mon))) for c, mon in terms]
    out.sort(key=lambda t: t[1])
    return out


def sigma_poly(terms):
    """phi o sigma, sigma(K,Kb,g,gb,u,ub,Qj,Qbj,omG,lFG) = (Kb,K,-gb,-g,ub,u,(-1)^(j+1)Qbj,(-1)^(j+1)Qj,-omG,-lFG)"""
    out = {}
    for c, mon in terms:
        sgn = 1
        nm = []
        for v, e in mon:
            m = re.fullmatch(r'(K|g|u|Q)(b?)(\d+)', v)
            if m:
                w = _conjname(v)
                if m.group(1) == 'g':
                    sgn *= (-1) ** e
                elif m.group(1) == 'Q':
                    sgn *= ((-1) ** (int(m.group(3)) + 1)) ** e
                nm.append((w, e))
            else:
                if v in ('omG', 'lFG'):
                    sgn *= (-1) ** e
                nm.append((v, e))
        key = tuple(sorted(nm))
        cc = c if sgn == 1 else gneg(c)
        out[key] = gadd(out.get(key, G0), cc)
    res = [(c, k) for k, c in out.items() if not giszero(c)]
    res.sort(key=lambda t: t[1])
    return res


def same_poly(a, b):
    da = {k: c for c, k in a}
    db = {k: c for c, k in b}
    return da == db


def max_Q_index(terms):
    mx = -1
    for c, mon in terms:
        for v, e in mon:
            m = re.fullmatch(r'Qb?(\d+)', v)
            if m:
                mx = max(mx, int(m.group(1)))
    return mx


# ---------------------------------------------------------------- truncated series in (s, t)
class Ring:
    def __init__(self, L, T):
        self.L, self.T = L, T
        self.zp = fmpq_poly()

    def zero(self):
        return [(fmpq_poly(), fmpq_poly()) for _ in range(self.T + 1)]

    def const(self, val, dval=G0):
        """the constant val + t*dval"""
        out = self.zero()
        out[0] = (fmpq_poly([val[0]]), fmpq_poly([val[1]]))
        if self.T >= 1:
            out[1] = (fmpq_poly([dval[0]]), fmpq_poly([dval[1]]))
        return out

    def series(self, coefs_by_t):
        """coefs_by_t[k] = list of Gaussian coefficients of s^n (n < L) of the t^k part"""
        out = self.zero()
        for k, cs in enumerate(coefs_by_t):
            cs = cs[:self.L]
            out[k] = (fmpq_poly([c[0] for c in cs]), fmpq_poly([c[1] for c in cs]))
        return out

    def add(self, A, B):
        return [(a[0] + b[0], a[1] + b[1]) for a, b in zip(A, B)]

    def sub(self, A, B):
        return [(a[0] - b[0], a[1] - b[1]) for a, b in zip(A, B)]

    def scale(self, c, A):
        cr, ci = c
        out = []
        for ar, ai in A:
            if ci == 0:
                out.append((cr * ar, cr * ai))
            elif cr == 0:
                out.append((-ci * ai, ci * ar))
            else:
                out.append((cr * ar - ci * ai, cr * ai + ci * ar))
        return out

    def mul(self, A, B):
        L = self.L
        out = []
        for k in range(self.T + 1):
            re_ = fmpq_poly()
            im_ = fmpq_poly()
            for a in range(k + 1):
                ar, ai = A[a]
                br, bi = B[k - a]
                if ar:
                    if br:
                        re_ += ar.mul_low(br, L)
                    if bi:
                        im_ += ar.mul_low(bi, L)
                if ai:
                    if bi:
                        re_ -= ai.mul_low(bi, L)
                    if br:
                        im_ += ai.mul_low(br, L)
            out.append((re_, im_))
        return out

    def integral(self, A):
        return [(a[0].integral().truncate(self.L), a[1].integral().truncate(self.L)) for a in A]

    def eq(self, A, B):
        return all(a[0] == b[0] and a[1] == b[1] for a, b in zip(A, B))

    def coef(self, A, j, k):
        """Gaussian coefficient of s^j t^k"""
        return (A[k][0][j], A[k][1][j])

    def inv(self, A):
        """1/A by Newton iteration (A(0,0) != 0)"""
        a00 = self.coef(A, 0, 0)
        B = self.const(ginv(a00))
        two = self.const(G(2))
        for _ in range(64):
            Bn = self.mul(B, self.sub(two, self.mul(A, B)))
            if self.eq(Bn, B):
                break
            B = Bn
        assert self.eq(self.mul(A, B), self.const(G1)), 'series inverse failed'
        return B


def eval_poly(R, terms, V):
    """evaluate terms with V: var -> series"""
    pw = {}

    def getpow(v, e):
        key = (v, e)
        if key not in pw:
            pw[key] = V[v] if e == 1 else R.mul(getpow(v, e - 1), V[v])
        return pw[key]

    total = R.zero()
    for coef, mon in terms:
        prod = None
        for v, e in mon:
            p = getpow(v, e)
            prod = p if prod is None else R.mul(prod, p)
        if prod is None:
            prod = R.const(G1)
        total = R.add(total, R.scale(coef, prod))
    return total


# ---------------------------------------------------------------- jets
def coords(m):
    return ['K', 'Kb', 'g', 'gb'] + [f'Q{j}' for j in range(m + 1)] + [f'Qb{j}' for j in range(m + 1)] + CONSTS


def curve(R, p, v, m):
    """series along the curve of jets through p + t v (p, v: dict coord -> Gaussian); returns dict var -> series"""
    L = R.L
    gv = lambda x: v.get(x, G0)
    K0, Kb0, g0, gb0 = (R.const(p[x], gv(x)) for x in ('K', 'Kb', 'g', 'gb'))
    hF = R.const(p['hF'], gv('hF'))
    V = {}
    for c in CONSTS:
        V[c] = R.const(p[c], gv(c))

    def qser(name, k):
        base, dv = [], []
        for n in range(L):
            idx = k + n
            if idx <= m:
                f = fmpq(1, factorial(n))
                b = p[f'{name}{idx}']
                d = gv(f'{name}{idx}')
                base.append((b[0] * f, b[1] * f))
                dv.append((d[0] * f, d[1] * f))
            else:
                base.append(G0)
                dv.append(G0)
        cs = [base]
        if R.T >= 1:
            cs.append(dv)
        return R.series(cs)

    nQ = 5
    for k in range(nQ):
        V[f'Q{k}'] = qser('Q', k)
        V[f'Qb{k}'] = qser('Qb', k)
    Q, Qb = V['Q0'], V['Qb0']
    K, Kb, g, gb = K0, Kb0, g0, gb0
    m2 = (fmpq(-2), fmpq(0))

    def step(K, Kb, g, gb):
        Kn = R.add(K0, R.integral(R.add(g, R.scale(m2, R.mul(Kb, Q)))))
        gn = R.add(g0, R.integral(R.add(R.mul(hF, K), R.scale(m2, R.mul(gb, Q)))))
        Kbn = R.add(Kb0, R.integral(R.add(gb, R.scale(m2, R.mul(K, Qb)))))
        gbn = R.add(gb0, R.integral(R.add(R.mul(hF, Kb), R.scale(m2, R.mul(g, Qb)))))
        return Kn, Kbn, gn, gbn

    for _ in range(L + 1):
        K, Kb, g, gb = step(K, Kb, g, gb)
    chk = step(K, Kb, g, gb)
    assert all(R.eq(a, b) for a, b in zip(chk, (K, Kb, g, gb))), 'Picard iteration not converged'
    V['K0'], V['Kb0'], V['g0'], V['gb0'] = K, Kb, g, gb
    V['u0'] = R.inv(K)
    V['Kb0'] = Kb
    V['ub0'] = R.inv(Kb)
    return V


class System:
    """the six complex polynomials C3, w11, e03, conj e03, e12, conj e12"""

    def __init__(self):
        C3 = load_poly('C3')
        w11 = load_poly('w11')
        e03 = load_poly('e03')
        e12 = load_poly('e12')
        self.polys = {'C3': C3, 'w11': w11, 'e03': e03, 'e03c': conj_poly(e03), 'e12': e12, 'e12c': conj_poly(e12)}
        self.names = ['C3', 'w11', 'e03', 'e03c', 'e12', 'e12c']
        # prolongation counts: D^j phi for j <= m - shift(phi)
        self.shift = {'C3': 2, 'w11': 3, 'e03': 4, 'e03c': 4, 'e12': 4, 'e12c': 4}

    def rows(self, m):
        return [(n, j) for n in self.names for j in range(m - self.shift[n] + 1)]

    def evaluate(self, p, v, m, T, L=None):
        """dict name -> series of phi along the curve through p + t v"""
        R = Ring(L if L is not None else m + 1, T)
        V = curve(R, p, v, m)
        return R, {n: eval_poly(R, self.polys[n], V) for n in self.names}

    def column(self, p, v, m, T=1, L=None, rows=None):
        """the vectors (k! j! [s^j t^k] phi)_{rows} for k = 0..T"""
        R, res = self.evaluate(p, v, m, T, L)
        rows = rows if rows is not None else self.rows(m)
        out = []
        for k in range(T + 1):
            col = []
            for n, j in rows:
                c = R.coef(res[n], j, k)
                f = fmpq(factorial(j) * factorial(k))
                col.append((c[0] * f, c[1] * f))
            out.append(col)
        return out

    def jacobian(self, p, m, L=None, cols=None):
        """complexified Jacobian (rows: self.rows(m); columns: coords(m)) and the values F_m(p)"""
        cols = cols if cols is not None else coords(m)
        J = [None] * len(cols)
        vals = None
        for ci, x in enumerate(cols):
            c0, c1 = self.column(p, {x: G1}, m, 1, L)
            J[ci] = c1
            if vals is None:
                vals = c0
        # transpose to row-major
        nr = len(J[0])
        Jr = [[J[c][r] for c in range(len(cols))] for r in range(nr)]
        return Jr, vals


# ---------------------------------------------------------------- exact linear algebra over Q(i)
def realify(M):
    """complex r x c matrix -> real 2r x 2c matrix [[A,-B],[B,A]]"""
    r = len(M)
    c = len(M[0]) if r else 0
    R = fmpq_mat(2 * r, 2 * c)
    for i in range(r):
        for j in range(c):
            a, b = M[i][j]
            R[i, j] = a
            R[i, j + c] = -b
            R[i + r, j] = b
            R[i + r, j + c] = a
    return R


def rank_flint(M):
    if not M or not M[0]:
        return 0
    rk = realify(M).rank()
    assert rk % 2 == 0
    return rk // 2


def rref(M):
    """own Gauss-Jordan over Q(i): returns (rref rows, pivot columns)"""
    A = [list(r) for r in M]
    nr = len(A)
    nc = len(A[0]) if nr else 0
    piv = []
    r = 0
    for c in range(nc):
        pr = None
        for i in range(r, nr):
            if not giszero(A[i][c]):
                pr = i
                break
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        inv = ginv(A[r][c])
        A[r] = [gmul(inv, x) for x in A[r]]
        for i in range(nr):
            if i != r and not giszero(A[i][c]):
                f = A[i][c]
                A[i] = [gsub(x, gmul(f, y)) for x, y in zip(A[i], A[r])]
        piv.append(c)
        r += 1
        if r == nr:
            break
    return A[:r], piv


def rank_own(M):
    return len(rref(M)[1])


def nullspace(M):
    """basis of {x : M x = 0} over Q(i)"""
    nc = len(M[0])
    Rr, piv = rref(M)
    free = [c for c in range(nc) if c not in piv]
    basis = []
    for f in free:
        x = [G0] * nc
        x[f] = G1
        for i, pc in enumerate(piv):
            x[pc] = gneg(Rr[i][f])
        basis.append(x)
    return basis


def matvec(M, x):
    out = []
    for row in M:
        s = G0
        for a, b in zip(row, x):
            if not giszero(a) and not giszero(b):
                s = gadd(s, gmul(a, b))
        out.append(s)
    return out


def columns_to_matrix(vecs):
    """list of column vectors -> row-major matrix"""
    return [[v[i] for v in vecs] for i in range(len(vecs[0]))]


def in_image(M, b):
    """b in column span of M"""
    Mb = [row + [bi] for row, bi in zip(M, b)]
    return rank_flint(Mb) == rank_flint(M)


def vec_to_dict(x, m):
    return {c: xi for c, xi in zip(coords(m), x) if not giszero(xi)}


# ---------------------------------------------------------------- Killing jets
def killing_point(K, tau0, Q0, consts, m):
    """the Killing jet of Lemma 6.1 (complexified: K, Q0 Gaussian, Kb = conj K, ...); consts: the 7 constants != hF"""
    Kb, Qb0 = gconj(K), gconj(Q0)
    t = G(tau0)
    p = {'K': K, 'Kb': Kb}
    p['g'] = gadd(gmul(gmul(GI, t), K), gmul(G(2), gmul(Kb, Q0)))
    p['gb'] = gadd(gmul(gmul(gneg(GI), t), Kb), gmul(G(2), gmul(K, Qb0)))
    for j in range(m + 1):
        p[f'Q{j}'] = gmul(gpow(gmul(G(2), gmul(GI, t)), j), Q0)
        p[f'Qb{j}'] = gmul(gpow(gmul(G(-2), gmul(GI, t)), j), Qb0)
    p['hF'] = gsub(gmul(G(4), gmul(Q0, Qb0)), gmul(t, t))
    for c, val in consts.items():
        p[c] = val
    return p


KPARAMS = ['K', 'Kb', 'tau0', 'Q0', 'Qb0'] + CONSTS[1:]


def killing_dP(p, tau0, m):
    """derivative of the complexified Killing parametrisation (K, Kb, tau0, Q0, Qb0, 7 constants) -> J_m at p;
    returns list of 12 tangent vectors (lists over coords(m))"""
    cs = coords(m)
    idx = {c: i for i, c in enumerate(cs)}
    t = G(tau0)
    K, Kb, Q0, Qb0 = p['K'], p['Kb'], p['Q0'], p['Qb0']
    two_i_t = gmul(G(2), gmul(GI, t))
    m_two_i_t = gneg(two_i_t)
    vecs = []

    def vec(d):
        x = [G0] * len(cs)
        for k, val in d.items():
            x[idx[k]] = val
        return x

    # d/dK: g = i t K + 2 Kb Q0, gb = -i t Kb + 2 K Qb0
    vecs.append(vec({'K': G1, 'g': gmul(GI, t), 'gb': gmul(G(2), Qb0)}))
    vecs.append(vec({'Kb': G1, 'g': gmul(G(2), Q0), 'gb': gmul(gneg(GI), t)}))
    # d/dtau0
    d = {'g': gmul(GI, K), 'gb': gmul(gneg(GI), Kb), 'hF': gmul(G(-2), t)}
    for j in range(1, m + 1):
        # d/dt (2 i t)^j Q0 = j (2i)^j t^(j-1) Q0
        d[f'Q{j}'] = gmul(G(j), gmul(gpow(gmul(G(2), GI), j), gmul(gpow(t, j - 1), Q0)))
        d[f'Qb{j}'] = gmul(G(j), gmul(gpow(gmul(G(-2), GI), j), gmul(gpow(t, j - 1), Qb0)))
    vecs.append(vec(d))
    d = {'g': gmul(G(2), Kb), 'hF': gmul(G(4), Qb0)}
    for j in range(m + 1):
        d[f'Q{j}'] = gpow(two_i_t, j)
    vecs.append(vec(d))
    d = {'gb': gmul(G(2), K), 'hF': gmul(G(4), Q0)}
    for j in range(m + 1):
        d[f'Qb{j}'] = gpow(m_two_i_t, j)
    vecs.append(vec(d))
    for c in CONSTS[1:]:
        vecs.append(vec({c: G1}))
    return vecs


def sigma_vec(x, m):
    """complex-linear extension of sigma on tangent vectors (lists over coords(m))"""
    cs = coords(m)
    idx = {c: i for i, c in enumerate(cs)}
    y = [G0] * len(cs)
    y[idx['K']] = x[idx['Kb']]
    y[idx['Kb']] = x[idx['K']]
    y[idx['g']] = gneg(x[idx['gb']])
    y[idx['gb']] = gneg(x[idx['g']])
    for j in range(m + 1):
        s = (-1) ** (j + 1)
        y[idx[f'Q{j}']] = x[idx[f'Qb{j}']] if s == 1 else gneg(x[idx[f'Qb{j}']])
        y[idx[f'Qb{j}']] = x[idx[f'Q{j}']] if s == 1 else gneg(x[idx[f'Q{j}']])
    for c in CONSTS:
        y[idx[c]] = gneg(x[idx[c]]) if c in ('omG', 'lFG') else x[idx[c]]
    return y


def star_vec(x, m):
    """the real structure: (x*)_K = conj(x_Kb), (x*)_Kb = conj(x_K), ..., constants conjugated"""
    cs = coords(m)
    idx = {c: i for i, c in enumerate(cs)}
    y = [G0] * len(cs)
    for c in cs:
        if c in CONSTS:
            y[idx[c]] = gconj(x[idx[c]])
        else:
            y[idx[c]] = gconj(x[idx[_swap(c)]])
    return y


def _swap(c):
    m = re.fullmatch(r'(K|g|Q)(b?)(\d*)', c)
    return m.group(1) + ('' if m.group(2) else 'b') + m.group(3)
