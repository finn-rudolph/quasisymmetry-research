"""M46: EXACT generic ranks (over Q(h0, g0, s0)) of the matrix A(p; x(p)) = [ l1_j | d top_j / dx_i ] (19 x 6, cone
coordinates) at the persistent special points x(p), by the bordered-minor criterion: a non-zero r x r minor all of
whose (r+1) x (r+1) bordered minors vanish identically gives rank exactly r for generic p (and <= r for all p).
Engine: python-flint fmpq_mpoly.  Second engine: symrank_sing.py (Singular over the function field).
Points (polynomial cone representatives):
  z_axis = (0, 0, 1, 0, 0);  z6(p) = C6 n {nr2 = 0};  C1nC5(p) = (-2 s0, 3 s0, 0, 0, 2 s0);
  Ostar(p) = (-32 g0, 0, g0, 0, 32 g0);  z5(p) = (36 h0, 648 h0, 3 h0, 36 h0, -18 h0);  C3(p), C4(p)."""
import sys, time
from itertools import combinations
import sympy as sp
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from m46lib import load_core, layers

ctx = fmpq_mpoly_ctx.get(('h0', 'g0', 's0'), Ordering.lex)
H, G, S = ctx.gens()
ONE = ctx.from_dict({(0, 0, 0): fmpq(1)})
ZERO = ctx.from_dict({})


def cpoly(cp):
    return ctx.from_dict({a: fmpq(v) for a, v in cp.items()})


def points():
    den = 48 * S - G - 16 * H
    pts = {
        'z_axis': [ZERO, ZERO, ONE, ZERO, ZERO],
        'z6': [-2 * (24 * S - G - 8 * H) * den, 64 * (G + 27 * S - 9 * H) * den**2, ZERO, ZERO, den**2],
        'C1nC5': [-2 * S, 3 * S, ZERO, ZERO, 2 * S],
        'Ostar': [-32 * G, ZERO, G, ZERO, 32 * G],
        'z5': [36 * H, 648 * H, 3 * H, 36 * H, -18 * H],
        'C3': [36 * S, 648 * S, 3 * S, 36 * S, -18 * S],
    }
    # C4: chart (S1,S2,N3,I2) = (-8(5g-10h+8s)/q^2, 64(15g-30h+32s)/q^4, 16/(3q^2), 4(9g-18h+16s)/q^2), q = g - 2h;
    # cone point with nr2 = 3 q: s1 = S1 9 q^2, s2 = S2 81 q^4, nr3 = N3 27 q^3, ni2 = I2 9 q^2
    q = G - 2 * H
    pts['C4'] = [-72 * (5 * G - 10 * H + 8 * S), 5184 * (15 * G - 30 * H + 32 * S), 3 * q, 144 * q, 36 * (9 * G - 18 * H + 16 * S)]
    return pts


def ev(poly, x, pw):
    tot = ZERO
    for e, cp in poly.items():
        term = cpoly(cp)
        for i, k in enumerate(e):
            if k:
                while len(pw[i]) <= k:
                    pw[i].append(pw[i][-1] * x[i])
                term = term * pw[i][k]
        tot = tot + term
    return tot


def deriv(poly, i):
    out = {}
    for e, cp in poly.items():
        if e[i]:
            ee = list(e)
            ee[i] -= 1
            out[tuple(ee)] = {a: v * e[i] for a, v in cp.items()}
    return out


def amatrix(F, x):
    pw = [[ONE] for _ in range(5)]
    A = []
    for q in F:
        d, lay = layers(q)
        assert ev(lay[0], x, pw).is_zero(), 'not a boundary point for all p'
        A.append([ev(lay.get(1, {}), x, pw)] + [ev(deriv(lay[0], i), x, pw) for i in range(5)])
    return A


def det(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    if n == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    tot = ZERO
    for j in range(n):
        if M[0][j].is_zero():
            continue
        sub = [[M[i][k] for k in range(n) if k != j] for i in range(1, n)]
        d = det(sub)
        tot = tot + (M[0][j] * d if j % 2 == 0 else -(M[0][j] * d))
    return tot


def generic_rank(A, p0=(1, -2, 1.5)):
    """exact rank over Q(p) by bordered minors; returns (r, rows, cols, minor)"""
    n, m = len(A), len(A[0])
    rows, cols = [], []
    minor = ONE
    while True:
        found = None
        for i in range(n):
            if i in rows:
                continue
            for j in range(m):
                if j in cols:
                    continue
                d = det([[A[a][b] for b in cols + [j]] for a in rows + [i]])
                if not d.is_zero():
                    found = (i, j, d)
                    break
            if found:
                break
        if not found:
            return len(rows), rows, cols, minor
        rows.append(found[0]); cols.append(found[1]); minor = found[2]


def main():
    t0 = time.time()
    F = load_core()
    pts = points()
    which = sys.argv[1:] or list(pts)
    for name in which:
        A = amatrix(F, pts[name])
        r, rows, cols, minor = generic_rank(A)
        rJ, rowsJ, colsJ, minorJ = generic_rank([row[1:] for row in A])
        fac = minor.factor()
        print('%-7s generic rank A = %d (rows %s, cols %s; all bordered minors vanish identically); generic rank J0 = %d'
              % (name, r, rows, cols, rJ))
        print('        the non-zero %dx%d minor of A factors as: %s * %s   %.1fs'
              % (r, r, fac[0], ' * '.join('(%s)^%d' % (f, k) for f, k in fac[1]), time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
