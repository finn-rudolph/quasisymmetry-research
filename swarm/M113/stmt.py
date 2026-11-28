"""M113: the definitions of ~/Code/astra-AX0/STATEMENT.md, written from the statement alone.

No engine code is imported here.  Polynomials are dicts {(a, b, c): coefficient} for x^a y^b z^c.  Coefficients may
be Fractions, python-flint fmpq_mpoly (symbolic) or arb / mpmath numbers: every function takes a `K` object with
K.zero, K.one and K.c(Fraction) (a rational constant of the coefficient type).

Sections of the statement implemented:
  1, 3  B = grad chi, F = |B|^2, G = B.grad F, W = det(grad F, grad G, B), S_u, [u, B]
  4.1   P_L (degree, harmonic, odd) and V_{L-1} (degree, parity of the components)
  4.2   the equations of a stage-L jet
  4.3   (N1)-(N4), the parameters h, s, g_1
  4.4   the line quantities u_l(x) = u(x,0,0), varsigma(x) = S_u(e_x, B x e_x)(x,0,0) and the targets
"""
from fractions import Fraction
from math import factorial


class Rat:
    zero = Fraction(0)
    one = Fraction(1)

    @staticmethod
    def c(q):
        return Fraction(q)

    @staticmethod
    def iszero(v):
        return v == 0


def deg(P):
    return max((sum(m) for m, v in P.items() if v != 0), default=-1)


def add(P, Q, sgn=1):
    out = dict(P)
    for m, v in Q.items():
        out[m] = out[m] + sgn * v if m in out else sgn * v
    return out


def scale(P, k):
    return {m: k * v for m, v in P.items()}


def mul(P, Q, maxdeg=None):
    out = {}
    for ma, va in P.items():
        for mb, vb in Q.items():
            m = (ma[0] + mb[0], ma[1] + mb[1], ma[2] + mb[2])
            if maxdeg is not None and sum(m) > maxdeg:
                continue
            out[m] = out[m] + va * vb if m in out else va * vb
    return out


def der(P, i):
    out = {}
    for m, v in P.items():
        if m[i]:
            mm = list(m); mm[i] -= 1
            out[tuple(mm)] = m[i] * v
    return out


def trunc(P, n):
    return {m: v for m, v in P.items() if sum(m) <= n}


def homog(P, d):
    return {m: v for m, v in P.items() if sum(m) == d}


def coef(P, m, K):
    return P.get(m, K.zero)


def at0(P, K):
    return coef(P, (0, 0, 0), K)


def lap(P):
    return add(add(der(der(P, 0), 0), der(der(P, 1), 1)), der(der(P, 2), 2))


def nonzero_items(P, K):
    return {m: v for m, v in P.items() if not K.iszero(v)}


# ---------------------------------------------------------------- harmonic polynomials (for building jets)
def harmonic_extension(free, K):
    """The harmonic polynomial whose monomials with z-exponent <= 1 have the coefficients `free` (a dict).
    chi = sum_j z^j f_j(x, y), Delta chi = 0  <=>  (j+2)(j+1) f_{j+2} = -(d_x^2 + d_y^2) f_j."""
    assert all(m[2] <= 1 for m in free)
    n = max((sum(m) for m in free), default=0)
    f = {0: {(a, b): v for (a, b, c), v in free.items() if c == 0},
         1: {(a, b): v for (a, b, c), v in free.items() if c == 1}}
    for j in range(2, n + 1):
        prev = f[j - 2]; cur = {}
        for (a, b), v in prev.items():
            for (aa, bb, fac) in ((a - 2, b, a * (a - 1)), (a, b - 2, b * (b - 1))):
                if fac:
                    w = v * K.c(Fraction(-fac, (j * (j - 1))))
                    cur[(aa, bb)] = cur[(aa, bb)] + w if (aa, bb) in cur else w
        f[j] = cur
    out = {}
    for j, fj in f.items():
        for (a, b), v in fj.items():
            out[(a, b, j)] = v
    return out


# ---------------------------------------------------------------- Section 3: fields formed from chi
def fields_chi(chi, K, maxdeg=None):
    """B, F, G and grad F, grad G (truncated to total degree maxdeg if given, for speed)."""
    B = [der(chi, i) for i in range(3)]
    if maxdeg is not None:
        B = [trunc(b, maxdeg) for b in B]
    F = {}
    for i in range(3):
        F = add(F, mul(B[i], B[i], maxdeg))
    dF = [der(F, i) for i in range(3)]
    G = {}
    for i in range(3):
        G = add(G, mul(B[i], dF[i], maxdeg))
    dG = [der(G, i) for i in range(3)]
    return B, F, G, dF, dG


def cross(a, b, maxdeg=None):
    return [add(mul(a[1], b[2], maxdeg), mul(a[2], b[1], maxdeg), -1),
            add(mul(a[2], b[0], maxdeg), mul(a[0], b[2], maxdeg), -1),
            add(mul(a[0], b[1], maxdeg), mul(a[1], b[0], maxdeg), -1)]


def W_poly(chi, K, maxdeg):
    """W = det(grad F, grad G, B) = B . (grad F x grad G), truncated to degree maxdeg."""
    B, F, G, dF, dG = fields_chi(chi, K, maxdeg + 4)
    N = cross(dF, dG, maxdeg + 1)
    W = {}
    for i in range(3):
        W = add(W, mul(B[i], N[i], maxdeg))
    return W


def strain2(u):
    """2 S_u as a 3x3 list of polynomials: (2S)_ij = d_j u_i + d_i u_j."""
    return [[add(der(u[i], j), der(u[j], i)) for j in range(3)] for i in range(3)]


# ---------------------------------------------------------------- Section 4.1: the spaces
def odd_ok(P):
    """P(x,-y,-z) = -P(x,y,z): every monomial has b + c odd."""
    return all((m[1] + m[2]) % 2 == 1 for m in P)


def even_ok(P):
    return all((m[1] + m[2]) % 2 == 0 for m in P)


def check_spaces(chi, u, L, K):
    """chi in P_L, u in V_{L-1}; returns a list of failures (empty = ok)."""
    bad = []
    chi = nonzero_items(chi, K); u = [nonzero_items(c, K) for c in u]
    if deg(chi) > L: bad.append('deg chi > L')
    if nonzero_items(lap(chi), K): bad.append('chi not harmonic')
    if not odd_ok(chi): bad.append('chi not odd under sigma')
    if any(deg(c) > L - 1 for c in u): bad.append('deg u > L-1')
    if not odd_ok(u[0]): bad.append('u_x not odd under sigma')
    if not (even_ok(u[1]) and even_ok(u[2])): bad.append('u_y or u_z not even under sigma')
    return bad


# ---------------------------------------------------------------- Section 4.2: the equations of a stage-L jet
def equations(chi, u, K, maxdeg):
    """div u, [u, B] = (u.grad)B - (B.grad)u and u.B - 1, all truncated to degree maxdeg."""
    B = [der(chi, i) for i in range(3)]
    div = {}
    for i in range(3):
        div = add(div, der(u[i], i))
    br = []
    for i in range(3):
        t = {}
        for j in range(3):
            t = add(t, mul(u[j], der(B[i], j), maxdeg))
            t = add(t, mul(B[j], der(u[i], j), maxdeg), -1)
        br.append(t)
    dot = {}
    for i in range(3):
        dot = add(dot, mul(u[i], B[i], maxdeg))
    dot = add(dot, {(0, 0, 0): K.one}, -1)
    return trunc(div, maxdeg), [trunc(b, maxdeg) for b in br], trunc(dot, maxdeg)


def stage_residuals(chi, u, L, K):
    """All coefficients that must vanish for a stage-L jet: [div u]_d, [[u,B]]_d (d <= L-2), [u.B - 1]_d (d <= L-1).
    Returns a dict  (name, comp, monomial) -> value."""
    div, br, dot = equations(chi, u, K, L - 1)
    out = {}
    for m, v in div.items():
        if sum(m) <= L - 2: out[('div', 0, m)] = v
    for i in range(3):
        for m, v in br[i].items():
            if sum(m) <= L - 2: out[('br', i, m)] = v
    for m, v in dot.items():
        if sum(m) <= L - 1: out[('dot', 0, m)] = v
    return out


# ---------------------------------------------------------------- Section 4.3: normal form and parameters
def normal_form(chi, u, K):
    """(N1)-(N4) as a dict of values that must vanish."""
    B = [der(chi, i) for i in range(3)]
    W0 = at0(W_poly(chi, K, 0), K)
    return {'N1 d_x chi(0)': at0(B[0], K), 'N1 d_y chi(0)': at0(B[1], K), 'N1 d_z chi(0) - 1': at0(B[2], K) - K.one,
            'N2 d_x d_z chi(0) - 1': coef(chi, (1, 0, 1), K) - K.one,
            'N3 u_x(0)': at0(u[0], K), 'N3 u_y(0)': at0(u[1], K), 'N3 u_z(0) - 1': at0(u[2], K) - K.one,
            'N4 W(0)': W0}


def parameters(chi, u, K):
    """h = d_x d_y chi(0), s = (1/2)(d_y u_x + d_x u_y)(0), g_1 = d_x d_y G(0)."""
    h = coef(chi, (1, 1, 0), K)
    s = (coef(u[0], (0, 1, 0), K) + coef(u[1], (1, 0, 0), K)) * K.c(Fraction(1, 2))
    _, _, G, _, _ = fields_chi(trunc(chi, 4), K, 4)
    g1 = coef(G, (1, 1, 0), K)              # d_x d_y of x y is 1
    return h, s, g1


def W_line(chi, K, n=1):
    """the coefficients of x^0..x^n of W(x, 0, 0)."""
    W = W_poly(trunc(chi, n + 3), K, n)
    return [coef(W, (j, 0, 0), K) for j in range(n + 1)]


# ---------------------------------------------------------------- Section 4.4: line quantities and targets
def line_quantities(chi, u, K, n=1):
    """u_l(x) = u(x,0,0): coefficients of x^0..x^3 of each component;
    varsigma(x) = S_u(e_x, B x e_x)(x,0,0) = B_z S_xy - B_y S_xz on the line: coefficients of x^0..x^n."""
    ul = [[coef(u[i], (j, 0, 0), K) for j in range(4)] for i in range(3)]
    B = [trunc(der(chi, i), n + 1) for i in range(3)]
    S2 = strain2([trunc(c, n + 2) for c in u])
    # B x e_x = (0, B_z, -B_y);  S_u(e_x, v) = sum_j S_xj v_j
    vs2 = add(mul(S2[0][1], B[2], n + 1), mul(S2[0][2], B[1], n + 1), -1)     # = 2 varsigma
    vs = [coef(vs2, (j, 0, 0), K) * K.c(Fraction(1, 2)) for j in range(n + 1)]
    return ul, vs


def targets(chi, u, K):
    """the five numbers of part (ii): varsigma'(0), u_l''(0) (y, z components), u_l'''(0) (y, z components)."""
    ul, vs = line_quantities(chi, u, K, 1)
    return {'varsigma_1': vs[1],
            'uy2': 2 * ul[1][2], 'uz2': 2 * ul[2][2],
            'uy3': 6 * ul[1][3], 'uz3': 6 * ul[2][3]}


def mixed(chi, u, K):
    """M34's names, for the comparison: alpha_y = d_x d_y u_x(0), alpha_z = d_x d_z u_x(0),
    [x^1] (d_y u_x + d_x u_y)(x,0,0)."""
    return {'alpha_y': coef(u[0], (1, 1, 0), K), 'alpha_z': coef(u[0], (1, 0, 1), K),
            'vsig_x1': coef(u[0], (1, 1, 0), K) + 2 * coef(u[1], (2, 0, 0), K)}
