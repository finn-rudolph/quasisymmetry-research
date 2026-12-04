"""Minimal exact differential algebra: Laurent polynomials over Q in jet variables.

A polynomial is a dict {monomial: Fraction}; a monomial is a sorted tuple of (var, exp) with
integer exp != 0 (negative exponents allowed, so 1/F etc. are exact).  Variables are jets
(name, (i,j,k)) of functions of the coordinates; total derivatives act by the Leibniz/power rule.
"""
from fractions import Fraction

class LP:
    __slots__ = ("d",)
    def __init__(self, d=None):
        self.d = d if d is not None else {}
    @staticmethod
    def const(c):
        c = Fraction(c)
        return LP({(): c}) if c != 0 else LP()
    @staticmethod
    def var(v, e=1):
        return LP({((v, e),): Fraction(1)})
    def copy(self):
        return LP(dict(self.d))
    def __add__(self, o):
        if not isinstance(o, LP): o = LP.const(o)
        r = dict(self.d)
        for m, c in o.d.items():
            n = r.get(m, 0) + c
            if n == 0: r.pop(m, None)
            else: r[m] = n
        return LP(r)
    __radd__ = __add__
    def __neg__(self):
        return LP({m: -c for m, c in self.d.items()})
    def __sub__(self, o):
        if not isinstance(o, LP): o = LP.const(o)
        return self + (-o)
    def __rsub__(self, o):
        return (-self) + o
    def __mul__(self, o):
        if not isinstance(o, LP):
            o = Fraction(o)
            if o == 0: return LP()
            return LP({m: c * o for m, c in self.d.items()})
        r = {}
        for m1, c1 in self.d.items():
            for m2, c2 in o.d.items():
                m = mono_mul(m1, m2)
                n = r.get(m, 0) + c1 * c2
                if n == 0: r.pop(m, None)
                else: r[m] = n
        return LP(r)
    __rmul__ = __mul__
    def __pow__(self, n):
        if n < 0:
            assert len(self.d) == 1, "negative power of non-monomial"
            (m, c), = self.d.items()
            return LP({tuple((v, e * n) for v, e in m): Fraction(1) / c ** (-n)})
        r = LP.const(1)
        for _ in range(n): r = r * self
        return r
    def iszero(self):
        return not self.d
    def __eq__(self, o):
        if not isinstance(o, LP): o = LP.const(o)
        return self.d == o.d
    def vars(self):
        s = set()
        for m in self.d:
            for v, e in m: s.add(v)
        return s
    def subs(self, rules):
        """rules: {var: LP}; exponents of substituted variables must be >= 0 unless the image is a monomial."""
        r = LP()
        for m, c in self.d.items():
            t = LP.const(c)
            for v, e in m:
                if v in rules:
                    t = t * (rules[v] ** e)
                else:
                    t = t * LP.var(v, e)
            r = r + t
        return r
    def diffvar(self, v):
        r = {}
        for m, c in self.d.items():
            for i, (w, e) in enumerate(m):
                if w == v:
                    if e == 1: m2 = m[:i] + m[i+1:]
                    else: m2 = m[:i] + ((w, e - 1),) + m[i+1:]
                    r[m2] = r.get(m2, 0) + c * e
        return LP({m: c for m, c in r.items() if c != 0})
    def __repr__(self):
        if not self.d: return "0"
        out = []
        for m, c in sorted(self.d.items(), key=lambda t: str(t[0])):
            s = "*".join(vname(v) + ("" if e == 1 else "^(%d)" % e) for v, e in m)
            if not s: out.append("(%s)" % c)
            else: out.append("(%s)*%s" % (c, s))
        return " + ".join(out)

def mono_mul(m1, m2):
    if not m1: return m2
    if not m2: return m1
    d = dict(m1)
    for v, e in m2:
        n = d.get(v, 0) + e
        if n == 0: d.pop(v, None)
        else: d[v] = n
    return tuple(sorted(d.items()))

def vname(v):
    name, idx = v
    return name + "".join(str(i) for i in idx)

# jets -----------------------------------------------------------------
DEPENDS = {}   # function name -> tuple of bools: depends on coordinate k
EXPOF = {}     # name of an exponential variable -> (function name, Fraction c): the variable is exp(c*function)
NC = 3

def declare(name, dep):
    DEPENDS[name] = tuple(dep)

def J(name, idx=None):
    if idx is None: idx = (0,) * NC
    return LP.var((name, tuple(idx)))

def D(p, k):
    """total derivative of LP p w.r.t. coordinate k"""
    r = LP()
    for v in p.vars():
        name, idx = v
        if name in EXPOF:
            fn, c = EXPOF[name]
            if not DEPENDS[fn][k]: continue
            idx2 = [0] * NC; idx2[k] = 1
            r = r + p.diffvar(v) * LP.var(v) * LP.var((fn, tuple(idx2))) * c
            continue
        if not DEPENDS[name][k]: continue
        idx2 = list(idx); idx2[k] += 1
        r = r + p.diffvar(v) * LP.var((name, tuple(idx2)))
    return r

def inv3(g):
    """adjugate and determinant of a symmetric 3x3 matrix of LPs"""
    a = g
    adj = [[None]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            r = [k for k in range(3) if k != j]
            c = [k for k in range(3) if k != i]
            minor = a[r[0]][c[0]] * a[r[1]][c[1]] - a[r[0]][c[1]] * a[r[1]][c[0]]
            adj[i][j] = minor * (1 if (i + j) % 2 == 0 else -1)
    det = a[0][0] * adj[0][0] + a[0][1] * adj[1][0] + a[0][2] * adj[2][0]
    return adj, det

def riemann(g, ginv):
    """g, ginv: 3x3 lists of LP (ginv exact inverse).  Returns Gamma[i][j][k] = Gamma^i_{jk},
    Riem[i][j][k][l] = R_{ijkl} (all lower), Ric[j][l] = g^{ik} R_{ijkl}."""
    n = NC
    dg = [[[D(g[i][j], k) for k in range(n)] for j in range(n)] for i in range(n)]
    Gl = [[[ (dg[l][j][k] + dg[l][k][j] - dg[j][k][l]) * Fraction(1, 2) for k in range(n)] for j in range(n)] for l in range(n)]
    G = [[[ sum((ginv[i][l] * Gl[l][j][k] for l in range(n)), LP()) for k in range(n)] for j in range(n)] for i in range(n)]
    # R^i_{jkl} = d_k G^i_{jl} - d_l G^i_{jk} + G^i_{km} G^m_{jl} - G^i_{lm} G^m_{jk}
    Rup = [[[[None]*n for _ in range(n)] for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                for l in range(k + 1, n):
                    t = D(G[i][j][l], k) - D(G[i][j][k], l)
                    for m in range(n):
                        t = t + G[i][k][m] * G[m][j][l] - G[i][l][m] * G[m][j][k]
                    Rup[i][j][k][l] = t
                    Rup[i][j][l][k] = -t
                Rup[i][j][k][k] = LP()
    Ric = [[sum((Rup[i][j][i][l] for i in range(n)), LP()) for l in range(n)] for j in range(n)]
    return G, Rup, Ric

def to_singular(p, ren=None):
    """string of LP for Singular; negative exponents must have been removed by the caller"""
    if not p.d: return "0"
    out = []
    for m, c in p.d.items():
        s = "*".join((ren(v) if ren else vname(v)) + ("" if e == 1 else "^%d" % e) for v, e in m)
        assert all(e > 0 for v, e in m), "negative exponent"
        cs = "(%d/%d)" % (c.numerator, c.denominator) if c.denominator != 1 else "(%d)" % c.numerator
        out.append(cs + ("*" + s if s else ""))
    return "+".join(out)

def clear_neg(p):
    """multiply by the monomial that clears negative exponents; returns (LP, multiplier monomial dict)"""
    mins = {}
    for m in p.d:
        for v, e in m:
            if e < 0: mins[v] = min(mins.get(v, 0), e)
    if not mins: return p, {}
    mult = LP({tuple(sorted((v, -e) for v, e in mins.items())): Fraction(1)})
    return p * mult, mins
