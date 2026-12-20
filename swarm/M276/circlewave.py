"""M276. First-harmonic waves on a circle with a first pair: the linear P5 problem and the second-order lift.

Run from the repository root:  swarm/sw run M276 swarm/M276/circlewave.py MODE
MODE = null    x1 = j n      (the first-order part of the null conic; circularly polarized strain)
       return  x1 = 0        (the wave of X312/returnmode.md: no variation of sigma and tau)
       free    x1 = n (r + j s) with real parameters r, s
       x1=r,s  the same with rational numbers, e.g. x1=0,1/2
Rows: X162/cartesian.py (plateau, all pairs).  One-sided series in xi, D xi = j n xi, through xi^2:
    K = 1 + xi + U xi^2,   x = x1 xi + S xi^2,   p = D log k + x,   Y from Riccati,
    (a,b) = j n v xi (1,-j),  (a3,b3) = (r3 + j s3) xi (1,-j),  (c,d) = ga xi^2 (1,-j),  (c3,d3) = 0.
Background: K = 1, x = p = Y = 0 (a circle when I2 = n; I2 is kept as a symbol).
Orders xi^0 and xi^1: REAL unknowns n, profiles, v, r3, s3 (and r, s); complex equations are split.  They are
solved by unit pivots (n, v invertible), as in nullelim.py.  Order xi^2 (the second harmonic at second order in
the amplitude): six complex equations, linear in the complex unknowns U, S, ga.  After the substitution of the
solved constants their 6 x 4 augmented matrix is printed entry by entry.
Nothing is written to disk.
"""
import sys

from flint import fmpq_mpoly_ctx

sys.path.insert(0, "swarm/X162")
import cartesian as C  # noqa: E402

mode = sys.argv[1] if len(sys.argv) > 1 else "null"
ORDER = 2

profiles = "b20 b11 b02 c30 c21 c12 e40 e31 e22 e13 e04 I2 I4 pp pp2".split()
units = "n ni v vi".split()
solv = [s for s in profiles] + ["r3", "s3"]
names = ["j"] + units + ["r", "s"] + solv + ["U", "S", "ga"]
R = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, R.gens()))
j, n, ni, v, vi = (g[t] for t in ["j"] + units)
zero, one = R.constant(0), R.constant(1)


def red(f):
    return ((f % (n*ni - 1)) % (v*vi - 1)) % (j*j + 1)


# ---- truncated series in xi: lists of ORDER+1 coefficients
def smul(A, B):
    out = [zero]*(ORDER + 1)
    for a_i, fa in enumerate(A):
        if fa == 0:
            continue
        for b_i, fb in enumerate(B):
            if a_i + b_i > ORDER or fb == 0:
                continue
            out[a_i + b_i] = out[a_i + b_i] + fa*fb
    return [red(f) for f in out]


def sadd(A, B, cb=1):
    return [red(fa + cb*fb) for fa, fb in zip(A, B)]


def sD(A):
    return [red(j*n*i*f) for i, f in enumerate(A)]


def const(f):
    return [f] + [zero]*ORDER


half = one/2
if mode == "null":
    x1 = j*n
elif mode == "return":
    x1 = zero
elif mode.startswith("x1="):                     # x1 = n (r + j s) with rational numbers r, s:  x1=r,s
    from fractions import Fraction
    rr, ss = [Fraction(t) for t in mode[3:].split(",")]
    x1 = red(n*(one*rr.numerator/rr.denominator + j*ss.numerator/ss.denominator))
else:
    x1 = n*(g["r"] + j*g["s"])
U, S, ga = g["U"], g["S"], g["ga"]
k = [one, half, U/2 - one/8]
ki = [one, -half, one*3/8 - U/2]
assert smul(k, ki) == const(one)
K = smul(k, k)
Ki2 = smul(ki, ki)
x = [zero, x1, S]
p = sadd(smul(sD(k), ki), x)
# Riccati: D x = x^2 + n^2 (1 - K^-2) + 2 n Y / K
rhs = sadd(sadd(sD(x), smul(x, x), -1), [red(n*n*f) for f in sadd(const(one), smul(Ki2, Ki2), -1)], -1)
Y = [red(f*ni/2) for f in smul(rhs, K)]
P, T = [p], [Y]
for i in range(12):
    P.append(sD(P[-1]))
    T.append(sD(T[-1]))
al = j*n*v
al3 = g["r3"] + j*g["s3"]
series, order = {}, {}
for t in C.names:
    if t in ("u", "v", "c3", "d3"):
        series[t], order[t] = None, 99
    elif t == "k":
        series[t], order[t] = k, 0
    elif t == "ki":
        series[t], order[t] = ki, 0
    elif t == "nu":
        series[t], order[t] = const(n), 0
    elif t == "ni":
        series[t], order[t] = const(ni), 0
    elif t == "x":
        series[t], order[t] = x, 1
    elif t[0] == "P" and t[1:].isdigit():
        series[t], order[t] = P[int(t[1:])], 1
    elif t[0] == "T" and t[1:].isdigit():
        series[t], order[t] = T[int(t[1:])], 1
    elif t in profiles:
        series[t], order[t] = const(g[t]), 0
    elif t == "a":
        series[t], order[t] = [zero, al, zero], 1
    elif t == "b":
        series[t], order[t] = [zero, red(-j*al), zero], 1
    elif t == "a3":
        series[t], order[t] = [zero, al3, zero], 1
    elif t == "b3":
        series[t], order[t] = [zero, red(-j*al3), zero], 1
    elif t == "c":
        series[t], order[t] = [zero, zero, ga], 2
    elif t == "d":
        series[t], order[t] = [zero, zero, red(-j*ga)], 2
    else:
        series[t], order[t] = None, 99        # higher profiles and pairs: absent from the six rows

powc = {}


def spow(t, e):
    key = (t, e)
    if key not in powc:
        powc[key] = series[t] if e == 1 else smul(spow(t, e - 1), series[t])
    return powc[key]


def evaluate(f):
    out = [zero]*(ORDER + 1)
    used = 0
    for mon, co in zip(f.monoms(), f.coeffs()):
        lo = sum(e*order[t] for t, e in zip(C.names, mon) if e)
        if lo > ORDER:
            continue
        used += 1
        term = const(one*co)
        for t, e in zip(C.names, mon):
            if e:
                term = smul(term, spow(t, e))
        out = [fa + fb for fa, fb in zip(out, term)]
    return [red(f) for f in out], used


rows = C.raw(top=4, plateau=True)
rowname = ("Q2", "C32", "Q3", "C43", "C42", "Q4")
val = {}
for s in rowname:
    val[s], used = evaluate(rows[s])
    print("row", s, "monomials used", used, "of", len(rows[s]), "| terms by order", [len(f) for f in val[s]], flush=True)


def split(f):
    ij = names.index("j")
    re, im = {}, {}
    for mon, co in zip(f.monoms(), f.coeffs()):
        m = list(mon)
        d = m[ij]
        m[ij] = 0
        (im if d else re)[tuple(m)] = co
    return R.from_dict(re), R.from_dict(im)


eqs = []
for s in rowname:
    for r_ in (0, 1):
        f = val[s][r_]
        for t in ("U", "S", "ga"):
            assert f.degrees()[names.index(t)] == 0
        re, im = split(f)
        for lab, h in (("re", re), ("im", im)):
            if h != 0:
                eqs.append(("%s xi^%d %s" % (s, r_, lab), h))
print("orders 0, 1:", len(eqs), "real equations")

unit_inv = {"n": ni, "ni": n, "v": vi, "vi": v}


def unit_inverse(c):
    if len(c) != 1:
        return None
    mon, co = c.monoms()[0], c.coeffs()[0]
    inv = one/co
    for t, e in zip(names, mon):
        if e:
            if t not in unit_inv:
                return None
            inv = inv*unit_inv[t]**e
    return red(inv)


def coeff_in(f, t):
    i = names.index(t)
    d1, d0 = {}, {}
    for mon, co in zip(f.monoms(), f.coeffs()):
        if mon[i] == 0:
            d0[mon] = co
        elif mon[i] == 1:
            mm = list(mon)
            mm[i] = 0
            d1[tuple(mm)] = co
        else:
            return None
    if not d1:
        return None
    return R.from_dict(d1), R.from_dict(d0)


solved = []
second = {s: val[s][2] for s in rowname}
while True:
    best = None
    for idx, (lab, f) in enumerate(eqs):
        if f == 0:
            continue
        for t in solv:
            cc = coeff_in(f, t)
            if cc is None:
                continue
            inv = unit_inverse(cc[0])
            if inv is None:
                continue
            if best is None or len(f) < best[0]:
                best = (len(f), idx, t, inv, cc[1])
    if best is None:
        break
    _, idx, t, inv, c0 = best
    value = red(-c0*inv)
    lab0 = eqs[idx][0]
    img = [value if q == t else g[q] for q in names]
    eqs = [(lab, red(f.compose(*img))) for i, (lab, f) in enumerate(eqs) if i != idx]
    solved = [(w, lab, red(y.compose(*img))) for (w, lab, y) in solved] + [(t, lab0, value)]
    second = {s: red(f.compose(*img)) for s, f in second.items()}
    print("solved", t, "from", lab0, "| value terms", len(value),
          "| nonzero equations left", sum(1 for _, f in eqs if f != 0), flush=True)

print()
for t, lab, value in solved:
    txt = str(value)
    print("VALUE", t, "(from %s) =" % lab, txt if len(txt) < 500 else txt[:500] + " ...[%d terms]" % len(value))
print()
left = [(lab, f) for lab, f in eqs if f != 0]
print("REMAINING", len(left), "real equations at orders 0, 1; unknowns present:",
      sorted({t for _, f in left for t, e in zip(names, f.degrees()) if e}))
print("not solved:", [t for t in solv if t not in [q for q, _, _ in solved]])
for lab, f in left:
    txt = str(f)
    print("LEFT", lab, "terms", len(f), "::", txt if len(txt) < 3000 else txt[:3000] + " ...[cut]")

print()
print("ORDER 2 (second harmonic): augmented matrix, columns U, S, ga, 1")
for s in rowname:
    f = second[s]
    cols = []
    rest = f
    lin = True
    for t in ("U", "S", "ga"):
        cc = coeff_in(rest, t)
        if cc is None:
            lin = lin and rest.degrees()[names.index(t)] == 0
            cols.append(zero)
        else:
            cols.append(cc[0])
            rest = cc[1]
    for t in ("U", "S", "ga"):
        lin = lin and all(cf.degrees()[names.index(t)] == 0 for cf in cols + [rest])
    print("ROW2", s, "linear:", lin)
    for lab, cf in zip(("U", "S", "ga", "1"), cols + [rest]):
        txt = str(cf)
        print("   ENTRY", s, lab, "terms", len(cf), "::", txt if len(txt) < 4000 else txt[:4000] + " ...[cut]")
