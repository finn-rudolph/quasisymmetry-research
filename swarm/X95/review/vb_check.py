"""Referee check of QS.VelocityBoundary, parts 1-4, on the frozen M146 rows (laurent.py), exact Fractions.

Part 1: every monomial of rows 0-8 (charged derivatives D + m(a-2c), m = 0, 1, -1) has velocity degree
        <= nominal (4,5,5)+j, with all 14 constants symbolic.
Part 2: each field component raises velocity degree by at most one; its degree-raising part equals the
        displayed field with G = (omF-4)/(16tcd), at random points with all 14 constants random.
Part 3: the velocity top of row i at (q, k) equals q0^nu q1 q2 * top at ((1,1,1), dl=hF=1, omF=4+16G, rest 0),
        G = (omF-4)/(16 q0 q1 q2), at random points with all 14 constants random (dl, hF included).
Part 4 (spot): face 0 on a=0 is 16(us-e)(e+vs); all nine faces vanish on both conics (random points).
The ideal equality on a=1 is not rechecked (M160 REVIEW 3, ACCEPTED, two exporters).
Exit 0 iff every check passes.
"""
import sys
from fractions import Fraction as Fr
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/M146/attach/rows"))
import laurent as L  # noqa: E402

ALL = L.ALL
IDX = {n: i for i, n in enumerate(ALL)}
data = L.load(ROOT / "swarm/M146/attach/rows")
rng = Random(9504)
ok = True


def vdeg(ex):
    return ex[IDX["a"]] + ex[IDX["u"]] + ex[IDX["v"]] + 2 * ex[IDX["e"]]


def part(f, d):
    return {ex: c for ex, c in f.items() if vdeg(ex) == d}


def rnd():
    return Fr(rng.choice([1, -1]) * rng.randint(1, 9), rng.randint(1, 7))


def point(**over):
    p = {n: rnd() for n in ALL}
    p.update(over)
    return p


# Part 2: the field
w = {"t": 0, "c": 0, "d": 0, "a": 1, "u": 1, "v": 1, "e": 2}
for x in L.CHART:
    md = max(vdeg(ex) for ex in data.field[x])
    if md > w[x] + 1:
        ok = False
        print(f"FAIL part 2: D{x} has velocity degree {md} > {w[x] + 1}")
for _ in range(5):
    p = point()
    t, c, d, a, u, v, e = (p[n] for n in L.CHART)
    G = (p["omF"] - 4) / (16 * t * c * d)
    s = u + v
    expect = {
        "t": -2 * a * t, "c": c * u, "d": d * v, "a": -a * a,
        "u": G * a * a - a * s / 4 + e - u * s,
        "v": G * a * a - a * s / 4 - e - v * s,
        "e": Fr(5, 4) * a * a * (v - u) + Fr(5, 2) * a * e - e * s,
    }
    for x in L.CHART:
        got = L.ev(part(data.field[x], w[x] + 1), p)
        if got != expect[x]:
            ok = False
            print(f"FAIL part 2: top of D{x} differs at a random point")
print("part 2 (field degree bound and velocity-leading field, all 14 constants random): done", flush=True)

# The nine rows
a_minus_2c = L.add(L.var("a"), L.var("c"), -2)
rows = {}
for b, (name, m) in enumerate((("R0_Xi", 0), ("R1_W12", 1), ("R2_W21", -1))):
    f = data.chart[name]
    for j in range(3):
        rows[3 * b + j] = f
        if j < 2:
            f = L.add(data.D(f), L.mul({k: m * c for k, c in a_minus_2c.items()}, f)) if m else data.D(f)
    print(f"seed {name}: rows {3*b}..{3*b+2} built, sizes {[len(rows[3*b+j]) for j in range(3)]}", flush=True)

nominal = [4, 5, 6, 5, 6, 7, 5, 6, 7]
nu = [2, 2, 2, 1, 1, 1, 0, 0, 0]
tops = {}
for i in range(9):
    md = max(vdeg(ex) for ex in rows[i])
    if md > nominal[i]:
        ok = False
        print(f"FAIL part 1: row {i} has velocity degree {md} > {nominal[i]}")
    tops[i] = part(rows[i], nominal[i])
    consts = sorted({n for ex in tops[i] for n in ALL[7:] if ex[IDX[n]]})
    print(f"row {i}: max velocity degree {md} (nominal {nominal[i]}), top {len(tops[i])} terms, "
          f"constants in the top: {consts}", flush=True)

zero = {n: Fr(0) for n in ALL[7:]}
for i in range(9):
    for _ in range(4):
        p = point()
        q = (p["t"], p["c"], p["d"])
        G = (p["omF"] - 4) / (16 * q[0] * q[1] * q[2])
        p1 = dict(p)
        p1.update(zero)
        p1.update(t=Fr(1), c=Fr(1), d=Fr(1), dl=Fr(1), hF=Fr(1), omF=4 + 16 * G)
        lhs = L.ev(tops[i], p)
        rhs = q[0] ** nu[i] * q[1] * q[2] * L.ev(tops[i], p1)
        if lhs != rhs:
            ok = False
            print(f"FAIL part 3: row {i} top is not q0^nu q1 q2 b_i(a,u,v,e,G) at a random point")
print("part 3 (top = unit * b_i(a,u,v,eta,G), all 14 constants random incl. dl, hF): done", flush=True)

for _ in range(4):
    p = point(a=Fr(0))
    u, v, e = p["u"], p["v"], p["e"]
    s = u + v
    p1 = dict(p)
    p1.update(zero)
    p1.update(t=Fr(1), c=Fr(1), d=Fr(1), dl=Fr(1), hF=Fr(1), omF=4 + 16 * rnd())
    if L.ev(tops[0], p1) != 16 * (u * s - e) * (e + v * s):
        ok = False
        print("FAIL part 4: face 0 on a = 0")
    for i in range(9):
        for root in (u * s, -v * s):
            p1["e"] = root
            if L.ev(tops[i], p1) != 0:
                ok = False
                print(f"FAIL part 4: face {i} does not vanish on a conic")
print("part 4 spot checks (face 0 on a=0, conics): done")
print("ALL PASS" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
