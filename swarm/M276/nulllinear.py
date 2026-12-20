"""M276. The null-conic wave to first order around the circle: is there a linear first-pair mode for general n?

Run from the repository root:  swarm/sw run M276 swarm/M276/nulllinear.py [order]
Ansatz of nullconic.py with K = 1 + xi.  Each row is multiplied by a power of K and expanded in xi.  The
coefficients of xi^0 (the circle) and xi^1 (the linear wave) are taken; with `order` = 2 also xi^2.
Unknowns are REAL: n, the fifteen profiles, v (first pair al = j n v, so that the real part of the wave is a real
rotating pair), and the cubic amplitude al3 = r3 + j s3; at order 2 also ga = g2r + j g2i.  Each complex equation
is split into its two real parts.  Then the triangular elimination of nullelim.py (unit pivots only) is applied,
with n != 0 and v != 0 built in.  The equations that remain are printed.
Real unknowns mean: the background is a real circle and the real part of the wave is a real first variation.
Nothing is written to disk.
"""
import sys
from math import comb

from flint import fmpq_mpoly_ctx

sys.path.insert(0, "swarm/M276")
import nullconic as N  # noqa: E402

top = int(sys.argv[1]) if len(sys.argv) > 1 else 1

units = "n ni v vi".split()
solv = N.profiles + ["r3", "s3", "g2r", "g2i"]
names = ["j"] + units + solv
R = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, R.gens()))
j, n, ni, v, vi = (g[s] for s in ["j"] + units)


def red(f):
    return ((f % (n*ni - 1)) % (v*vi - 1)) % (j*j + 1)


sub = {"al": j*n*v, "al3": g["r3"] + j*g["s3"], "ga": g["g2r"] + j*g["g2i"]}


def conv(f):
    """a k-free polynomial of nullconic's ring -> the real ring (with j kept for the split)"""
    out = R.constant(0)
    for mon, co in zip(f.monoms(), f.coeffs()):
        e = dict(zip(N.tnames, mon))
        assert e["k"] == 0 and e["ki"] == 0
        assert e["ga3"] == 0, "ga3 enters only from order 3 on"
        term = R.constant(1)*co
        for s, d in e.items():
            if d == 0:
                continue
            base = sub[s] if s in sub else g[s]
            term = term*base**d
        out = out + term
    return red(out)


def split(f):
    """real and imaginary part of a polynomial reduced mod j^2+1"""
    ij = names.index("j")
    re, im = {}, {}
    for mon, co in zip(f.monoms(), f.coeffs()):
        m = list(mon)
        d = m[ij]
        m[ij] = 0
        (im if d else re)[tuple(m)] = co
    return R.from_dict(re), R.from_dict(im)


eqs = []
for s in ("Q2", "C32", "Q3", "C43", "C42", "Q4"):
    f = N.tred(N.rows[s].compose(*N.images))
    parts = N.by_power(f)                       # power of k -> coefficient
    assert all(e % 2 == 0 for e in parts)
    m = max(0, -min(parts)//2)                  # multiply by K^m
    for r in range(top + 1):
        c = N.T.constant(0)
        for e, h in parts.items():
            c = c + h*comb(e//2 + m, r)
        if r >= 2:
            pass                                # ga is present from order 2 on
        else:
            ig = N.tnames.index("ga")
            assert all(mon[ig] == 0 for mon in c.monoms()), "ga must not enter below order 2"
        re, im = split(conv(c))
        for lab, h in (("re", re), ("im", im)):
            if h != 0:
                eqs.append(("%s xi^%d %s" % (s, r, lab), h))
print("orders 0..%d: %d real equations" % (top, len(eqs)))

unit_inv = {"n": ni, "ni": n, "v": vi, "vi": v}


def unit_inverse(c):
    if len(c) != 1:
        return None
    mon, co = c.monoms()[0], c.coeffs()[0]
    inv = R.constant(1)/co
    for s, e in zip(names, mon):
        if e:
            if s not in unit_inv:
                return None
            inv = inv*unit_inv[s]**e
    return red(inv)


def coeff_in(f, x):
    i = names.index(x)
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
while True:
    best = None
    for idx, (lab, f) in enumerate(eqs):
        if f == 0:
            continue
        for x in solv:
            cc = coeff_in(f, x)
            if cc is None:
                continue
            inv = unit_inverse(cc[0])
            if inv is None:
                continue
            if best is None or len(f) < best[0]:
                best = (len(f), idx, x, inv, cc[1])
    if best is None:
        break
    _, idx, x, inv, c0 = best
    val = red(-c0*inv)
    lab0 = eqs[idx][0]
    img = [val if s == x else g[s] for s in names]
    eqs = [(lab, red(f.compose(*img))) for i, (lab, f) in enumerate(eqs) if i != idx]
    solved = [(w, lab, red(y.compose(*img))) for (w, lab, y) in solved] + [(x, lab0, val)]
    print("solved", x, "from", lab0, "| value terms", len(val),
          "| nonzero equations left", sum(1 for _, f in eqs if f != 0), flush=True)

print()
for x, lab, val in solved:
    s = str(val)
    print("VALUE", x, "(from %s) =" % lab, s if len(s) < 600 else s[:600] + " ...[%d terms]" % len(val))
print()
left = [(lab, f) for lab, f in eqs if f != 0]
print("REMAINING", len(left), "equations; unknowns still present:",
      sorted({s for _, f in left for s, e in zip(names, f.degrees()) if e}))
free = [s for s in solv if s not in [x for x, _, _ in solved]]
print("not solved (free or constrained by the remaining equations):", free)
for lab, f in left:
    s = str(f)
    print("LEFT", lab, "terms", len(f), "::", s if len(s) < 2500 else s[:2500] + " ...[cut]")
