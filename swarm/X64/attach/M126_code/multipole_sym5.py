"""
Proposition 7.6 on its exceptional set (al = ga = 0, see multipole_sym.py), truncation degree D = 5.

f = be (3x^2 z - z^3) + [ -be x z^3 + de (4x^3 z - 4x z^3) ] + [ particular quintic part + e5 Im (x+iz)^5 + e5r Re (x+iz)^5 ] + O(6).
The same elimination as in multipole_sym.py (pivots only on units of Q[i, n, 1/n, be, de, e5]) leaves linear
constraints on (c0, c1).  The first three are those of degree 4.  On the exceptional set of Proposition 7.6(e) these
three have the common kernel (c0, c1) = (12 i be, -n^3); the program prints the values of the new constraints on this
vector, as polynomials, and evaluates them numerically at the exceptional points for n = 4..40.
Run: python3 code/multipole_sym5.py        (a few seconds)
"""
import sys, time, math
from fractions import Fraction as Fr
import dalg
from dalg import P

dalg.INV_PAIRS[:] = [('n', 'ni')]
I, n, ni = P.var('I'), P.var('n'), P.var('ni')
be, de, e5, e5r = (P.var(v) for v in ('be', 'de', 'e5', 'e5r'))
D = int(sys.argv[1]) if len(sys.argv) > 1 else 5
t0 = time.time()
c = lambda x: P.const(Fr(x))


def harm_re(d):                       # Re (x + i z)^d
    out = {}
    for k in range(0, d + 1, 2):
        out[(d - k, k)] = c(math.comb(d, k) * (1 if k % 4 == 0 else -1))
    return out


def harm_im(d):                       # Im (x + i z)^d
    out = {}
    for k in range(1, d + 1, 2):
        out[(d - k, k)] = c(math.comb(d, k) * (1 if k % 4 == 1 else -1))
    return out


def next_part(prev, d):
    """particular solution q of  Lap2 q = -( x Lap2 prev + d_x prev ),  homogeneous of degree d"""
    rhs = {}
    for (i, j), v in prev.items():
        if i >= 2:
            rhs[(i - 1, j)] = rhs.get((i - 1, j), P()) - v * (i * (i - 1))
        if j >= 2:
            rhs[(i + 1, j - 2)] = rhs.get((i + 1, j - 2), P()) - v * (j * (j - 1))
        if i >= 1:
            rhs[(i - 1, j)] = rhs.get((i - 1, j), P()) - v * i
    part = {}
    for b in range(2, d + 1):
        a = d - b
        r = rhs.get((a, b - 2), P())
        part[(a, b)] = (r - part.get((a + 2, b - 2), P()) * ((a + 2) * (a + 1))) / (b * (b - 1))
    return {k: v for k, v in part.items() if not v.is_zero()}


def addp(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, P()) + v
    return {k: v for k, v in out.items() if not v.is_zero()}


f3 = {k: v * be for k, v in harm_im(3).items()}
f4 = addp(next_part(f3, 4), {k: v * de for k, v in harm_im(4).items()})
f5 = addp(addp(next_part(f4, 5), {k: v * e5 for k, v in harm_im(5).items()}), {k: v * e5r for k, v in harm_re(5).items()})
f = addp(addp(f3, f4), f5)
assert (f4[(1, 3)] - (c(-1) * be + c(-4) * de)).is_zero() and (f4[(3, 1)] - c(4) * de).is_zero()
lap = {}
for (i, j), v in f.items():
    for di in (0, 1):
        if i >= 2:
            lap[(i - 2 + di, j)] = lap.get((i - 2 + di, j), P()) + v * (i * (i - 1))
        if j >= 2:
            lap[(i + di, j - 2)] = lap.get((i + di, j - 2), P()) + v * (j * (j - 1))
    if i >= 1:
        lap[(i - 1, j)] = lap.get((i - 1, j), P()) + v * i
assert all(v.is_zero() for (i, j), v in lap.items() if i + j <= 3), "f not harmonic"


def polymul(a, b, Dm):
    out = {}
    for (i, j), u in a.items():
        for (k, l), v in b.items():
            if i + j + k + l <= Dm:
                key = (i + k, j + l)
                out[key] = out.get(key, P()) + u * v
    return {k: v for k, v in out.items() if not v.is_zero()}


dx = lambda p: {(i - 1, j): v * i for (i, j), v in p.items() if i >= 1}
dz = lambda p: {(i, j - 1): v * j for (i, j), v in p.items() if j >= 1}
fx, fz = dx(f), dz(f)
R = {(0, 0): c(1), (1, 0): c(1)}
R2 = polymul(R, R, 2); R3 = polymul(R2, R, 3)
monos = [(i, d - i) for d in range(D + 1) for i in range(d + 1)]
cols = [(comp, mo) for comp in range(3) for mo in monos]
cidx = {k: i for i, k in enumerate(cols)}
eqs = [(e, mo) for e in range(4) for mo in monos if mo[0] + mo[1] <= D - 1]
eidx = {k: r for r, k in enumerate(eqs)}
rows = [dict() for _ in eqs]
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


keep = [cidx[(P_, (0, 0))], cidx[(P_, (0, 1))]]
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
names = ['A', 'P', 'Z']
print("D = %d: pivots %d of %d equations; remaining rows %d; columns in them: %s   [%.1fs]" % (
    D, len(used_rows), len(eqs), len(left), [names[cols[k][0]] + str(cols[k][1]) for k in free_cols], time.time() - t0))
assert set(free_cols) <= set(keep), "elimination incomplete"
M = [[row.get(k, P()) for k in keep] for row in left]
kern = [c(12) * I * be, c(-1) * n ** 3]                   # kernel of constraint 1 for al = 0 (times n^3/2)
vals = []
for i, r in enumerate(M):
    v = r[0] * kern[0] + r[1] * kern[1]
    vals.append(v)
    print("constraint %d (%d + %d terms) on the kernel vector: %s" % (i + 1, r[0].nterms(), r[1].nterms(),
                                                                    "0" if v.is_zero() else ("%d terms, variables %s" % (v.nterms(), sorted(v.vars())))))
# ---- the first three constraints are those of degree 4 (with al = ga = 0)
n2m1 = n * n - c(1)
exp_rows = [[n2m1 * (c(-2) * n * n), n2m1 * (c(-24) * I * be * ni)],
            [c(-12) * I * be * n - c(24) * I * be * n ** 3 + c(36) * I * be * n ** 5 - c(48) * I * de * n + c(48) * I * de * n ** 3, n * n - n ** 4],
            [c(-216) * be * be + c(216) * be * be * n * n + n * n - c(3) * n ** 4 + c(2) * n ** 6,
             c(-72) * I * be * n + c(72) * I * be * ni - c(48) * I * de * n + c(48) * I * de * ni]]
for i in range(3):
    assert (M[i][0] - exp_rows[i][0]).is_zero() and (M[i][1] - exp_rows[i][1]).is_zero(), "row %d differs from degree 4" % (i + 1)
print("\nconstraints 1-3 coincide with those of degree 4 (multipole_sym.py with al = ga = 0)")
# ---- an e5-independent combination of the new constraints on the kernel vector
T = vals[3] + vals[5]
assert 'e5' not in T.vars() and 'e5r' not in T.vars(), "e5, e5r do not cancel"
dexc = c(-1) * be * (c(54) * be * be * ni * ni + (c(2) * n * n + c(5)) / 4)       # de on the exceptional set
Texc = T.subs({'de': dexc})
assert all(any(v == 'I' for v, e in mono) for mono in Texc.d), "T is not i times a real polynomial"
Treal = Texc * (c(-1) * I)                                                       # T = i * Treal
assert 'I' not in Treal.vars()
degs = sorted(set(Treal.degree_in('be') - 0 for _ in [0]))
kmin = min(dict(mono).get('be', 0) for mono in Treal.d)
assert all((dict(mono).get('be', 0) - kmin) % 2 == 0 for mono in Treal.d)
coef = {}
for mono, cf in Treal.d.items():
    dd = dict(mono); e = (dd.pop('be', 0) - kmin) // 2
    coef[e] = coef.get(e, P()) + P({tuple(sorted(dd.items())): cf})
maxe = max(coef)
print("on the exceptional set:  (constraint 4 + constraint 6)(kernel vector) = i be^%d * sum_j T_j(n) be^(2j), j = 0..%d" % (kmin, maxe))
# reduce modulo q_n(t) = 62208 t^2/n^2 - 288 (n^2-4) t + 2 n^4,  t = be^2:   t^2 = [288 (n^2-4) t - 2 n^4] n^2 / 62208
red = {e: v for e, v in coef.items()}
for e in range(maxe, 1, -1):
    v = red.pop(e, P())
    if v.is_zero():
        continue
    red[e - 1] = red.get(e - 1, P()) + v * (c(288) * (n * n - c(4)) * n * n) / 62208
    red[e - 2] = red.get(e - 2, P()) - v * (c(2) * n ** 6) / 62208
Ared, Bred = red.get(0, P()), red.get(1, P())
# resultant with q_n:  B^2 q_n(-A/B) = 62208 A^2/n^2 + 288 (n^2-4) A B + 2 n^4 B^2
Pi = c(62208) * Ared * Ared * ni * ni + c(288) * (n * n - c(4)) * Ared * Bred + c(2) * n ** 4 * Bred * Bred
assert set(Pi.vars()) <= {'n', 'ni'}
shift = max(dict(mono).get('ni', 0) for mono in Pi.d)
Pin = Pi * n ** shift
assert 'ni' not in Pin.vars()
pc = {}
for mono, cf in Pin.d.items():
    pc[dict(mono).get('n', 0)] = cf
dmax = max(pc)
print("resultant with q_n: n^-%d * (polynomial of degree %d in n);  leading coefficient %s" % (shift, dmax, pc[dmax]))
bound = 1 + max(abs(pc[k] / pc[dmax]) for k in pc if k != dmax)
nb = int(bound) + 1


def ev_int(nv):
    return sum(cf * Fr(nv) ** k for k, cf in pc.items())


bad = [nv for nv in range(4, nb + 1) if ev_int(nv) == 0]
print("Cauchy bound for the real roots: %d;  integers n in [4, %d] with vanishing resultant: %s" % (nb, nb, bad))
assert not bad
print("=> for every integer n >= 4 and every exceptional point, constraints 4 and 6 do not both vanish on the kernel vector,")
print("   whatever the quintic coefficients e5, e5r are: at truncation degree 5 there is no exceptional set.   [%.1fs]" % (time.time() - t0))
