"""M276. Triangular elimination of the null-conic system (the equations of nullconic.py), exact.

Run from the repository root:  swarm/sw run M276 swarm/M276/nullelim.py [P4|P5|C43|C42|Q4|C43,C42|...]
(a list of P5 rows means: the three P4 rows and these P5 rows only)
Ring: Q[j, n, ni, al, ali, profiles, al3, ga, ga3] modulo j^2+1, n*ni-1, al*ali-1 (so n != 0 and al != 0 are built in).
Step: take an equation that is of degree one in an unknown v with a coefficient that is a rational number times a
monomial in j, n, ni, al, ali (a unit); solve for v; substitute everywhere.  Repeat while possible.  The solved
unknowns and the equations that remain are printed.  Nothing is written to disk.
"""
import sys

from flint import fmpq_mpoly_ctx

sys.path.insert(0, "swarm/M276")
import nullconic as N  # noqa: E402

stage = sys.argv[1] if len(sys.argv) > 1 else "P5"
if stage == "P4":
    rows = ("Q2", "C32", "Q3")
elif stage == "P5":
    rows = ("Q2", "C32", "Q3", "C43", "C42", "Q4")
else:                       # P4 plus a chosen subset of the P5 rows, e.g. "C43,Q4"
    rows = ("Q2", "C32", "Q3") + tuple(stage.split(","))
    assert set(rows) <= {"Q2", "C32", "Q3", "C43", "C42", "Q4"}

units = "j n ni al ali".split()
solv = N.profiles + ["al3", "ga", "ga3"]
names = units + solv
R = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, R.gens()))
j, n, ni, al, ali = (g[s] for s in units)


def red(f):
    return ((f % (n*ni - 1)) % (al*ali - 1)) % (j*j + 1)


def conv(f):
    """a k-free polynomial of nullconic's ring -> this ring"""
    out = {}
    for mon, co in zip(f.monoms(), f.coeffs()):
        e = dict(zip(N.tnames, mon))
        assert e["k"] == 0 and e["ki"] == 0
        out[tuple(e.get(s, 0) for s in names)] = co
    return R.from_dict(out)


eqs = []
for s in rows:
    f = N.tred(N.rows[s].compose(*N.images))
    for e, h in N.by_power(f).items():
        if h != 0:
            eqs.append(("%s[%d]" % (s, e), red(conv(h))))
print("stage", stage, "equations", len(eqs))

unit_inv = {"j": -j, "n": ni, "ni": n, "al": ali, "ali": al}


def unit_inverse(c):
    """inverse of c if c is a rational times a monomial in the units, else None"""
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


def coeff_in(f, v):
    """(c1, c0) with f = c1*v + c0, or None if the degree of f in v is not one"""
    i = names.index(v)
    d1, d0 = {}, {}
    for mon, co in zip(f.monoms(), f.coeffs()):
        if mon[i] == 0:
            d0[mon] = co
        elif mon[i] == 1:
            m = list(mon)
            m[i] = 0
            d1[tuple(m)] = co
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
        for v in solv:
            cc = coeff_in(f, v)
            if cc is None:
                continue
            inv = unit_inverse(cc[0])
            if inv is None:
                continue
            if best is None or len(f) < best[0]:
                best = (len(f), idx, v, inv, cc[1])
    if best is None:
        break
    _, idx, v, inv, c0 = best
    val = red(-c0*inv)
    solved.append((v, eqs[idx][0], val))
    img = [val if s == v else g[s] for s in names]
    eqs = [(lab, red(f.compose(*img))) for i, (lab, f) in enumerate(eqs) if i != idx]
    solved = [(w, lab, red(x.compose(*img))) for (w, lab, x) in solved]
    print("solved", v, "from", solved[-1][1], "| value terms", len(val),
          "| nonzero equations left", sum(1 for _, f in eqs if f != 0))

print()
for v, lab, val in solved:
    s = str(val)
    print("VALUE", v, "(from %s) =" % lab, s if len(s) < 1500 else s[:1500] + " ...[%d terms]" % len(val))
print()
left = [(lab, f) for lab, f in eqs if f != 0]
print("REMAINING", len(left), "equations; unknowns still present:",
      sorted({s for _, f in left for s, e in zip(names, f.degrees()) if e}))
for lab, f in left:
    s = str(f)
    print("LEFT", lab, "terms", len(f), "::", s if len(s) < 3000 else s[:3000] + " ...[cut]")
