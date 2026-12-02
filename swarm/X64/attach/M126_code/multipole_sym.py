"""
Symbolic version of multipole_lin.py at truncation degree D = 4 (result.md, Proposition 7.6).

Background f = al (x^3 - 3 x z^2) + be (3 x^2 z - z^3)
             - (3 al/2) x^2 z^2 - be x z^3 + (al/2) z^4 + ga (x^4 - 6 x^2 z^2 + z^4) + de (4 x^3 z - 4 x z^3) + O(5),
i.e. an arbitrary axisymmetric harmonic function vanishing to third order at the circle R = 1, z = 0 (terms of degree
>= 5 do not enter the equations of degree <= 3).  Mode number n is a symbol (ni = 1/n).
The linear system for the Taylor coefficients of degree <= 4 of Xi = (A, P, Z) is reduced by Gaussian elimination that
pivots only on units of the ring Q[i, n, 1/n, al, be, ga, de].  What remains are linear constraints on c0, c1
(P = c0 + c1 z + ... on x = 0); their coefficient matrix and its 2x2 minors are printed.
Run: python3 code/multipole_sym.py        (about a minute)
"""
import sys, time
from fractions import Fraction as Fr
import dalg
from dalg import P

dalg.INV_PAIRS[:] = [('n', 'ni')]
I, n, ni = P.var('I'), P.var('n'), P.var('ni')
al, be, ga, de = (P.var(v) for v in ('al', 'be', 'ga', 'de'))
D = 4
t0 = time.time()


def c(x):
    return P.const(Fr(x))


f = {(3, 0): al, (1, 2): c(-3) * al, (2, 1): c(3) * be, (0, 3): c(-1) * be,
     (2, 2): c(Fr(-3, 2)) * al + c(-6) * ga, (1, 3): c(-1) * be + c(-4) * de, (0, 4): c(Fr(1, 2)) * al + ga,
     (4, 0): ga, (3, 1): c(4) * de}
# harmonicity check: (1+x)(f_xx + f_zz) + f_x = 0 up to degree 2
lap = {}
for (i, j), v in f.items():
    for di in (0, 1):
        if i >= 2:
            lap[(i - 2 + di, j)] = lap.get((i - 2 + di, j), P()) + v * (i * (i - 1))
        if j >= 2:
            lap[(i + di, j - 2)] = lap.get((i + di, j - 2), P()) + v * (j * (j - 1))
    if i >= 1:
        lap[(i - 1, j)] = lap.get((i - 1, j), P()) + v * i
assert all(v.is_zero() for (i, j), v in lap.items() if i + j <= 2), "f not harmonic"


def polymul(a, b, Dm):
    out = {}
    for (i, j), u in a.items():
        for (k, l), v in b.items():
            if i + j + k + l <= Dm:
                key = (i + k, j + l)
                out[key] = out.get(key, P()) + u * v
    return {k: v for k, v in out.items() if not v.is_zero()}


def dx(p):
    return {(i - 1, j): v * i for (i, j), v in p.items() if i >= 1}


def dz(p):
    return {(i, j - 1): v * j for (i, j), v in p.items() if j >= 1}


fx, fz = dx(f), dz(f)
R = {(0, 0): c(1), (1, 0): c(1)}
R2 = polymul(R, R, 2); R3 = polymul(R2, R, 3)
monos = [(i, d - i) for d in range(D + 1) for i in range(d + 1)]
names = ['A', 'P', 'Z']
cols = [(comp, mo) for comp in range(3) for mo in monos]
cidx = {k: i for i, k in enumerate(cols)}
eqs = [(e, mo) for e in range(4) for mo in monos if mo[0] + mo[1] <= D - 1]
eidx = {k: r for r, k in enumerate(eqs)}
rows = [dict() for _ in eqs]          # sparse rows: col -> P
inn = I * n
Dm = D - 1


def add(e, coef, comp, deriv):
    for mo in monos:
        i, j = mo
        if deriv == 'x':
            if i < 1:
                continue
            base = {(i - 1, j): c(i)}
        elif deriv == 'z':
            if j < 1:
                continue
            base = {(i, j - 1): c(j)}
        else:
            base = {(i, j): c(1)}
        pr = polymul(coef, base, Dm)
        col = cidx[(comp, mo)]
        for mm, v in pr.items():
            r = rows[eidx[(e, mm)]]
            r[col] = r.get(col, P()) + v


sc = lambda k, p: {m: k * v for m, v in p.items()}
A_, P_, Z_ = 0, 1, 2
add(0, polymul(R3, fx, Dm), P_, 'x'); add(0, polymul(R3, fz, Dm), P_, 'z'); add(0, sc(c(2) * inn, R), P_, '')
add(0, {(0, 0): c(2)}, A_, ''); add(0, sc(inn, polymul(R, fx, Dm)), A_, ''); add(0, sc(inn, polymul(R, fz, Dm)), Z_, '')
add(1, sc(c(2), polymul(R2, fx, Dm)), A_, 'x'); add(1, polymul(R2, fz, Dm), A_, 'z'); add(1, {(0, 0): inn}, A_, '')
add(1, R2, P_, 'x'); add(1, polymul(R2, fz, Dm), Z_, 'x')
add(2, polymul(R2, fx, Dm), Z_, 'x'); add(2, sc(c(2), polymul(R2, fz, Dm)), Z_, 'z'); add(2, {(0, 0): inn}, Z_, '')
add(2, R2, P_, 'z'); add(2, polymul(R2, fx, Dm), A_, 'z')
add(3, {(0, 0): c(1)}, A_, ''); add(3, R, A_, 'x'); add(3, sc(inn, R), P_, ''); add(3, R, Z_, 'z')
rows = [{k: v for k, v in r.items() if not v.is_zero()} for r in rows]


def unit_inverse(p):
    """inverse of a unit monomial  q * I^a * n^b * ni^c, or None"""
    if len(p.d) != 1:
        return None
    (mono, coef), = p.d.items()
    out = P.const(1 / coef)
    for v, e in mono:
        if v == 'I':
            out = out * (c(-1) * I) ** e
        elif v == 'n':
            out = out * ni ** e
        elif v == 'ni':
            out = out * n ** e
        else:
            return None
    return out


keep = [cidx[(P_, (0, 0))], cidx[(P_, (0, 1))]]       # c0, c1: never used as pivots
pivoted = set(); used_rows = set()
while True:
    best = None
    for r, row in enumerate(rows):
        if r in used_rows:
            continue
        for col, v in row.items():
            if col in keep:
                continue
            inv = unit_inverse(v)
            if inv is not None and (best is None or len(row) < best[0]):
                best = (len(row), r, col, inv)
    if best is None:
        break
    _, r, col, inv = best
    prow = {k: v * inv for k, v in rows[r].items()}
    rows[r] = prow
    used_rows.add(r); pivoted.add(col)
    for r2, row2 in enumerate(rows):
        if r2 == r or col not in row2:
            continue
        fct = row2[col]
        new = dict(row2)
        for k, v in prow.items():
            w = new.get(k, P()) - fct * v
            if w.is_zero():
                new.pop(k, None)
            else:
                new[k] = w
        rows[r2] = new
left = [row for r, row in enumerate(rows) if r not in used_rows and row]
free_cols = sorted(set(k for row in left for k in row))
print("pivots used: %d of %d equations; remaining nonzero rows: %d; columns in them: %s   [%.0fs]" % (
    len(used_rows), len(eqs), len(left), [names[cols[k][0]] + str(cols[k][1]) for k in free_cols], time.time() - t0))
assert set(free_cols) <= set(keep), "elimination incomplete"
# every coefficient of degree <= 1 of (A, P, Z) is c0, c1 or a pivot whose row involves only c0, c1
piv_row = {}
for r in used_rows:
    for col, v in rows[r].items():
        if col in pivoted and (v - c(1)).is_zero():
            piv_row.setdefault(col, r)
for comp in range(3):
    for mo in monos:
        if mo[0] + mo[1] <= 1:
            col = cidx[(comp, mo)]
            if col in keep:
                continue
            assert col in pivoted, (comp, mo)
            r = next(r for r in used_rows if col in rows[r] and (rows[r][col] - c(1)).is_zero()
                     and all((k == col) or (k in keep) for k in rows[r]))
print("the 1-jet of (A, P, Z) is a linear function of (c0, c1)")
M = [[row.get(k, P()) for k in keep] for row in left]
for i, r in enumerate(M):
    print("constraint %d:  (%s) c0 + (%s) c1 = 0" % (i + 1, r[0], r[1]))
n2m1 = n * n - c(1)
row1 = [n2m1 * (c(24) * I * al * n - c(2) * n * n), n2m1 * (c(-24) * I * be * ni)]
assert (M[0][0] - row1[0]).is_zero() and (M[0][1] - row1[1]).is_zero()
print("\nconstraint 1 = (n^2-1) [ (24 i al n - 2 n^2) c0 - (24 i be / n) c1 ]")
rho = al * al + be * be
X = c(2) * n ** 4 - c(1152) * (al * ga + be * de) - c(432) * al * al * (c(2) * n * n + c(1)) - c(288) * be * be * (c(3) * n * n + c(1)) \
    - I * (c(1728) * al * rho * ni + c(48) * al * n * (c(2) * n * n + c(1)) + c(96) * ga * n)
Y = c(-144) * al * be + c(1152) * (al * de - be * ga) \
    + I * (c(5184) * be * rho * ni + c(24) * be * n * (c(2) * n * n + c(5)) + c(96) * de * n)
m12 = M[0][0] * M[1][1] - M[0][1] * M[1][0]
m13 = M[0][0] * M[2][1] - M[0][1] * M[2][0]
assert (m12 - n2m1 * n2m1 * X).is_zero(), "minor(1,2) != (n^2-1)^2 X"
assert (m13 - n2m1 * n2m1 * Y).is_zero(), "minor(1,3) != (n^2-1)^2 Y"
print("minor(1,2) = (n^2-1)^2 X_n,   minor(1,3) = (n^2-1)^2 Y_n   with")
print("  X_n = 2n^4 - 1152(al ga + be de) - 432 al^2 (2n^2+1) - 288 be^2 (3n^2+1) - i [1728 al (al^2+be^2)/n + 48 al n (2n^2+1) + 96 ga n]")
print("  Y_n = -144 al be + 1152 (al de - be ga) + i [5184 be (al^2+be^2)/n + 24 be n (2n^2+5) + 96 de n]")
# the exceptional set {X_n = Y_n = 0}: with ga, de determined by Im X = Im Y = 0,
#   Y = al be [576 n^2 - 1008 - 41472 rho/n^2],   al X = al Pplus - be Y,   Pplus = 2n^4 + 20736 rho^2/n^2 + 144 rho (2n^2+1) > 0
ga_s = c(-1) * al * (c(18) * rho * ni * ni + (c(2) * n * n + c(1)) / 2)
de_s = c(-1) * be * (c(54) * rho * ni * ni + (c(2) * n * n + c(5)) / 4)
Xs, Ys = X.subs({'ga': ga_s, 'de': de_s}), Y.subs({'ga': ga_s, 'de': de_s})
assert 'I' not in Xs.vars() and 'I' not in Ys.vars()
assert (Ys - al * be * (c(576) * n * n - c(1008) - c(41472) * rho * ni * ni)).is_zero()
Pplus = c(2) * n ** 4 + c(20736) * rho * rho * ni * ni + c(144) * rho * (c(2) * n * n + c(1))
assert (al * Xs - al * Pplus + be * Ys).is_zero()
qn = c(62208) * be ** 4 * ni * ni - c(288) * (n * n - c(4)) * be * be + c(2) * n ** 4
assert (Xs.subs({'al': P()}) - qn).is_zero()
print("exceptional set: X_n = Y_n = 0  <=>  al = ga = 0,  de = -be[54 be^2/n^2 + (2n^2+5)/4],  q_n(be^2) = 0")
print("ALL CHECKS PASSED   [%.1fs]" % (time.time() - t0))
