"""M46: survey of the boundary over a rational p (default p0), all 19 rows (or the 5 stage-9 rows), exact over Q.
Cone coordinates x = (s1, s2, nr2, nr3, ni2).  For a boundary point x (common zero of the B-tops) let
  A(x) = [ l1_j(x) | d(top_j)/dx_i (x) ]   (19 x 6;  l1 = the B-layer of B-degree d_j - 1).
In any chart x_c = 1 the matrix [L1 | J0] of the chart is A with the column of x_c removed, and by Euler's relation
that column is a combination of the others on the boundary: rank [L1 | J0] = rank A(x) (invariant under the B-torus).
Lemma R: on a persistent curve, rank A = 4 clears the point; at a persistent isolated orbit rank A = 5 does.
Along each curve (parameter t) the bad parameter values are the roots of the gcd of all 4 x 4 minors of A(x(t)).
usage: survey.py [h,g,s] [rows=all|9]"""
import sys, time
from fractions import Fraction
from itertools import combinations
import sympy as sp
from flint import fmpq_poly, fmpq, fmpq_mat
from m46lib import load_core, layers, specialise, P0, B
from families import families, h0, g0, s0, t

p = tuple(Fraction(v) for v in sys.argv[1].split(',')) if len(sys.argv) > 1 else P0
rows = sys.argv[2] if len(sys.argv) > 2 else 'all'
F = load_core()
idx = list(range(19)) if rows == 'all' else list(range(5))
TOP, L1 = [], []
for j in idx:
    d, lay = layers(F[j])
    TOP.append(specialise(lay[0], p))
    L1.append(specialise(lay.get(1, {}), p))
PSUB = {h0: sp.Rational(p[0].numerator, p[0].denominator), g0: sp.Rational(p[1].numerator, p[1].denominator),
        s0: sp.Rational(p[2].numerator, p[2].denominator)}


def fq(c):
    c = Fraction(c)
    return fmpq(c.numerator, c.denominator)


def topoly(e):
    """sympy univariate polynomial in t (rational coefficients) -> fmpq_poly"""
    P = sp.Poly(sp.expand(e), t)
    co = [sp.Rational(c) for c in reversed(P.all_coeffs())]
    return fmpq_poly([fmpq(int(c.p), int(c.q)) for c in co])


def ev(poly, xs, pw):
    """poly {e5: Fraction} at the 5 fmpq_poly xs (pw = power cache)"""
    tot = fmpq_poly([0])
    for e, c in poly.items():
        term = fmpq_poly([fq(c)])
        for i, k in enumerate(e):
            if k:
                while len(pw[i]) <= k:
                    pw[i].append(pw[i][-1] * xs[i])
                term = term * pw[i][k]
        tot = tot + term
    return tot


def deriv(poly, i):
    out = {}
    for e, c in poly.items():
        if e[i]:
            ee = list(e)
            ee[i] -= 1
            out[tuple(ee)] = c * e[i]
    return out


def amatrix(xs):
    pw = [[fmpq_poly([1])] for _ in range(5)]
    A = []
    for top, l1 in zip(TOP, L1):
        row = [ev(l1, xs, pw)] + [ev(deriv(top, i), xs, pw) for i in range(5)]
        A.append(row)
    return A


def gcd_minors(A, cols, size, tag=''):
    """gcd of all size x size minors of the fmpq_poly matrix A restricted to the columns cols"""
    n = len(A)
    g = fmpq_poly([0])
    cnt = 0
    for cs in combinations(cols, size):
        # 2 x 2 minors for the first two and (size 4) the last two columns
        if size == 4:
            m12 = {}
            m34 = {}
            for a, b in combinations(range(n), 2):
                m12[(a, b)] = A[a][cs[0]] * A[b][cs[1]] - A[a][cs[1]] * A[b][cs[0]]
                m34[(a, b)] = A[a][cs[2]] * A[b][cs[3]] - A[a][cs[3]] * A[b][cs[2]]
            for r in combinations(range(n), 4):
                a, b, c, d = r
                det = (m12[(a, b)] * m34[(c, d)] - m12[(a, c)] * m34[(b, d)] + m12[(a, d)] * m34[(b, c)]
                       + m12[(b, c)] * m34[(a, d)] - m12[(b, d)] * m34[(a, c)] + m12[(c, d)] * m34[(a, b)])
                cnt += 1
                if det != 0:
                    g = g.gcd(det)
                    if g.degree() == 0:
                        return g, cnt
        elif size == 3:
            for r in combinations(range(n), 3):
                a, b, c = r
                x, y, z = cs
                det = (A[a][x] * (A[b][y] * A[c][z] - A[b][z] * A[c][y]) - A[a][y] * (A[b][x] * A[c][z] - A[b][z] * A[c][x])
                       + A[a][z] * (A[b][x] * A[c][y] - A[b][y] * A[c][x]))
                cnt += 1
                if det != 0:
                    g = g.gcd(det)
                    if g.degree() == 0:
                        return g, cnt
    return g, cnt


def rank_at(x):
    """exact ranks of A and of the Jacobian part at a rational cone point x (5 Fractions)"""
    xs = [fmpq_poly([fq(v)]) for v in x]
    A = amatrix(xs)
    for row, top in zip(A, TOP):
        pass
    M = fmpq_mat(len(A), 6, [fq(Fraction(int(c.coeffs()[0].p), int(c.coeffs()[0].q))) if c != 0 else fmpq(0) for row in A for c in row])
    J = fmpq_mat(len(A), 5, [M[i, k] for i in range(len(A)) for k in range(1, 6)])
    tops = [ev(top, xs, [[fmpq_poly([1])] for _ in range(5)]) for top in TOP]
    assert all(v == 0 for v in tops), 'not a boundary point'
    return M.rank(), J.rank()


def main():
    t0 = time.time()
    fam = families()
    print('p =', [str(v) for v in p], 'rows', rows)
    curves = {}
    for name in ('C5', 'C6', 'C2'):
        S = [sp.cancel(sp.sympify(e).subs(PSUB)) for e in fam[name]]
        curves[name] = [S[0], S[1], sp.Integer(1), S[2], S[3]]
    curves['C1'] = [sp.Integer(-1), t, sp.Integer(0), sp.Integer(0), sp.Integer(1)]
    for name, xs_sym in curves.items():
        xs = [topoly(e) for e in xs_sym]
        A = amatrix(xs)
        # sanity: tops vanish
        pw = [[fmpq_poly([1])] for _ in range(5)]
        assert all(ev(top, xs, pw) == 0 for top in TOP), name
        g4, n4 = gcd_minors(A, range(6), 4)
        g3, n3 = gcd_minors(A, range(1, 6), 3)
        f4 = sp.factor(sp.Poly([sp.Rational(int(c.p), int(c.q)) for c in reversed(g4.coeffs())], t).as_expr()) if g4 != 0 else 0
        f3 = sp.factor(sp.Poly([sp.Rational(int(c.p), int(c.q)) for c in reversed(g3.coeffs())], t).as_expr()) if g3 != 0 else 0
        print('%s: gcd of 4x4 minors of A (roots = points with rank A < 4): %s   [%d minors]' % (name, f4, n4))
        print('    gcd of 3x3 minors of the Jacobian (roots = rank J0 < 3): %s   [%d minors]  %.1fs' % (f3, n3, time.time() - t0), flush=True)
    # points at t = infinity and the isolated orbits
    pts = {}
    for name in ('C5', 'C6', 'C2'):
        S = [sp.Poly(sp.cancel(sp.sympify(e).subs(PSUB)), t) for e in fam[name]]
        lead = [S[0].coeff_monomial(t**2) if name == 'C2' else S[0].coeff_monomial(t),
                S[1].coeff_monomial(t**4) if name == 'C2' else S[1].coeff_monomial(t**2),
                0, S[2].coeff_monomial(t**3), S[3].coeff_monomial(t**2) if name == 'C2' else S[3].coeff_monomial(t)]
        pts[name + ' at nr2 = 0'] = [Fraction(int(sp.Rational(v).p), int(sp.Rational(v).q)) for v in lead]
    pts['C1 at ni2 = 0 (Qinf)'] = [Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0)]
    for name in ('C3', 'C4', 'z5', 'Ostar'):
        S = [sp.Rational(sp.sympify(e).subs(PSUB)) for e in fam[name]]
        pts[name] = [Fraction(int(S[0].p), int(S[0].q)), Fraction(int(S[1].p), int(S[1].q)), Fraction(1),
                     Fraction(int(S[2].p), int(S[2].q)), Fraction(int(S[3].p), int(S[3].q))]
    pts['z_axis'] = [Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(0)]
    for name, x in pts.items():
        rA, rJ = rank_at(x)
        print('%-22s x = %s: rank A = %d, rank J0 = %d' % (name, [str(v) for v in x], rA, rJ))
    print('%.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
