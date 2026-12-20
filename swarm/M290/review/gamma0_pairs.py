"""Referee check (M290 §8 gap, B0 = 0): exact decision of T(Re M_n + t Re N_j) != 0 for all t > 0.

gamma = 0 Beltrami modes (lam = 1, w = x + i y, E = e^{iz}):
  N_j : B_x + i B_y = 0, B_x - i B_y = 2 w^j E, B_z = 0
  M_n : B_z = wbar^n E, B_x + i B_y = -i n wbar^(n-1) E, B_x - i B_y = -i wbar^(n+1) E / (n+1)
Phases: a rotation about the axis and a z-shift make both amplitudes real positive (modes (-n,1) and (j+1,1) are
independent), and T is homogeneous of degree 9 in B, so one ratio t > 0 suffices (the lane's reduction, b_bz2.py).
Exact arithmetic: polynomials in x, y, E, Ebar, t over Q(i), with d_z = i (E d_E - Ebar d_Ebar); at the end
Ebar = 1/E.  T = sum over monomials x^a y^b E^c of P_abc(t) x^a y^b E^c; T vanishes for the ratio t iff every
P_abc(t) = 0.  So the exceptional ratios are the positive roots of g = gcd of all P_abc.
"""
import time
import sympy as sp
from sympy import QQ_I

x, y, E, Eb, t = sp.symbols('x y E Ebar t')
GENS = (x, y, E, Eb, t)
I = sp.I


def P(e):
    return sp.Poly(sp.expand(e), *GENS, domain=QQ_I)


def d(p, i):
    if i == 0:
        return p.diff(x)
    if i == 1:
        return p.diff(y)
    return (P(I * E) * p.diff(E) - P(I * Eb) * p.diff(Eb))


def conj(p):
    """complex conjugate (x, y, t real): conjugate coefficients and swap E <-> Ebar."""
    terms = {}
    for (a, b, c, dd, e), co in p.terms():
        terms[(a, b, dd, c, e)] = sp.conjugate(co)
    return sp.Poly.from_dict(terms, *GENS, domain=QQ_I)


def real(F, amp):
    return [(P(amp) * f + conj(P(amp) * f)) * P(sp.Rational(1, 2)) for f in F]


def from_PQ(Pp, Q, Bz):
    return [P((Pp + Q) / 2), P((Pp - Q) / (2 * I)), P(Bz)]


w, wb = x + I * y, x - I * y


def N(j):
    return from_PQ(0, 2 * w ** j * E, 0)


def M(n):
    return from_PQ(-I * n * wb ** (n - 1) * E if n >= 1 else 0, -I * wb ** (n + 1) * E / (n + 1), wb ** n * E)


def apply(B, f):
    return B[0] * d(f, 0) + B[1] * d(f, 1) + B[2] * d(f, 2)


def T_of(B):
    F = B[0] ** 2 + B[1] ** 2 + B[2] ** 2
    G = apply(B, F)
    H = apply(B, G)
    g = [[d(f, i) for i in range(3)] for f in (F, G, H)]
    return (g[0][0] * (g[1][1] * g[2][2] - g[1][2] * g[2][1]) - g[0][1] * (g[1][0] * g[2][2] - g[1][2] * g[2][0])
            + g[0][2] * (g[1][0] * g[2][1] - g[1][1] * g[2][0]))


def curl_res(B):
    c = [d(B[2], 1) - d(B[1], 2), d(B[0], 2) - d(B[2], 0), d(B[1], 0) - d(B[0], 1)]
    return all((c[i] - B[i]).is_zero for i in range(3))


def coefficient_gcd(Tp):
    coll = {}
    for (a, b, c, dd, e), co in Tp.terms():
        key = (a, b, c - dd)
        coll.setdefault(key, {})
        coll[key][e] = sp.expand(coll[key].get(e, 0) + co)
    g = None
    nz = 0
    for key, dct in coll.items():
        pol = sp.Poly.from_dict({(e,): v for e, v in dct.items() if v != 0}, t, domain=QQ_I) if any(
            v != 0 for v in dct.values()) else None
        if pol is None or pol.is_zero:
            continue
        nz += 1
        g = pol if g is None else sp.gcd(g, pol)
        if g.degree() == 0:
            break
    return g, nz


t0 = time.time()
for n in range(6):
    assert curl_res(M(n)) and curl_res(N(n)), 'mode check failed'
print('modes M_n, N_j (n, j <= 5): curl B = B exactly')
pairs = [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (0, 2), (3, 0), (0, 3), (4, 0), (0, 4), (0, 5)]
for n, j in pairs:
    t1 = time.time()
    B = [a + b for a, b in zip(real(M(n), 1), real(N(j), t))]
    Tp = T_of(B)
    if Tp.is_zero:
        print('  M_%d + t N_%d: T = 0 identically (all t)   [%.0f s]' % (n, j, time.time() - t1), flush=True)
        continue
    g, nz = coefficient_gcd(Tp)
    gs = sp.factor(g.as_expr())
    roots = [rt for rt in sp.Poly(g.as_expr(), t).real_roots() if rt > 0] if g.degree() > 0 else []
    print('  M_%d + t N_%d: gcd of the coefficient polynomials = %s ; positive roots: %s   [%.0f s]' % (
        n, j, gs, roots, time.time() - t1), flush=True)
print('done in %.0f s' % (time.time() - t0))
