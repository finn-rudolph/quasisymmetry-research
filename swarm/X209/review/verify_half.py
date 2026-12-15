"""Replay the polynomial identities behind X209's three half-speed admissions.

Run from the checkout root with swarm/sw run X209 swarm/X209/review/verify_half.py.
Uses only the standard library and the literal Lean inputs. The lower tables
are checkpoints already checked by Lean. This calculation tests plausibility.
It does not evaluate Lean's kernel or prove any theorem.
"""

from collections import Counter, defaultdict
from math import lcm
from pathlib import Path
import re


def source(module):
    return Path(f"lean-pressure/QS/Proofs/QuarticRigidityHalf{module}.lean").read_text()


def chunks(src, names):
    """Read only chunks actually named in the flatten list, in their stated order."""
    terms = {}
    last = -1
    for name in names.split(", "):
        assert name.isidentifier()
        body = src.split(f"def {name} : CPoly :=", 1)[1].split("]", 1)[0].strip()
        assert body.startswith("[")
        for term in body[1:].split(",\n"):
            op, x, y = re.fullmatch(
                r"\(Int\.(negSucc|ofNat) \(nat_lit (\d+)\), nat_lit (\d+)\)", term.strip()
            ).groups()
            m = int(y)
            assert m > last
            terms[m] = int(x) if op == "ofNat" else -int(x) - 1
            assert terms[m]
            last = m
    return terms


def poly(module, name):
    src = source(module)
    names = src.split(f"def {name} : CPoly := List.flatten [", 1)[1].split("]", 1)[0]
    return chunks(src, names)


def table(module, name):
    src = source(module)
    assert f"def {name} : OTab := some ({name}_N, {name}_T)" in src
    scale = int(re.search(rf"def {name}_N : ℕ := nat_lit (\d+)", src)[1])
    body = src.split(f"def {name}_T : List ((ℕ × ℕ) × CPoly) :=", 1)[1].split("\n\n", 1)[0].strip()
    rows = {}
    assert body.startswith("[") and body.endswith("]")
    for line in body[1:-1].split(",\n"):
        i, j, names = re.fullmatch(
            r"\(\(nat_lit (\d+), nat_lit (\d+)\), List.flatten \[([^\]]+)\]\)", line.strip()
        ).groups()
        key = int(i), int(j)
        assert key not in rows
        rows[key] = chunks(src, names)
    return Table(rows, scale)


def var(i):
    return 1 << (8 * i)


def exponent(m, i):
    return (m >> (8 * i)) & 255


def collect(out, terms, scale):
    for m, x in terms.items():
        out[m] = out.get(m, 0) + x * scale


def laurent(terms):
    """Project only the reciprocal pairs to signed exponents."""
    out = defaultdict(int)
    for m, x in terms.items():
        out[m >> 32, exponent(m, 0) - exponent(m, 1), exponent(m, 2) - exponent(m, 3)] += x
    return {k: v for k, v in out.items() if v}


class Table:
    """Sparse u,v coefficients with one positive denominator and byte-packed monomials."""

    mask = 0

    def __init__(self, rows, den=1):
        assert den > 0
        self.den = den
        self.rows = {}
        for ij, p in rows.items():
            p = {m: x for m, x in p.items() if x}
            if p:
                self.rows[ij] = p
                for m in p:
                    Table.mask |= m
        # Uniform bound for both operands of every multiplication, including dropped degrees.
        assert Table.mask.bit_length() <= 512 and not (Table.mask & int("80" * 64, 16))

    def __add__(self, other):
        den = lcm(self.den, other.den)
        rows = defaultdict(dict)
        for t in [self, other]:
            for key, p in t.rows.items():
                collect(rows[key], p, den // t.den)
        return Table(rows, den)

    def times(self, c):
        return Table({k: {m: x*c for m, x in p.items()} for k, p in self.rows.items()}, self.den)

    def __sub__(self, other):
        return self + other.times(-1)

    def __truediv__(self, d):
        return Table(self.rows, self.den * d)

    def __mul__(self, other):
        rows = defaultdict(dict)
        for (i, j), p in self.rows.items():
            for (r, s), q in other.rows.items():
                if i+j+r+s > 5:
                    continue
                out = rows[i+r, j+s]
                for m, x in p.items():
                    for n, y in q.items():
                        out[m+n] = out.get(m+n, 0) + x*y
        return Table(rows, self.den * other.den)

    def __pow__(self, n):
        product = one
        for _ in range(n):
            product = product * self
        return product

    def part(self, n):
        return Table({k: p for k, p in self.rows.items() if sum(k) == n}, self.den)

    def upto(self, n):
        return Table({k: p for k, p in self.rows.items() if sum(k) <= n}, self.den)

    def entry(self, i, j):
        return Table({(0, 0): self.rows.get((i, j), {})}, self.den)

    def flat(self):
        assert set(self.rows) == {(0, 0)}
        return self.rows[0, 0]

    def du(self):
        return Table({(i-1, j): {m: x*i for m, x in p.items()}
                      for (i, j), p in self.rows.items() if i}, self.den)

    def dv(self):
        return Table({(i, j-1): {m: x*j for m, x in p.items()}
                      for (i, j), p in self.rows.items() if j}, self.den)

    def integral(self):
        assert all(120 % (j+1) == 0 for i, j in self.rows)
        return Table({(i, j+1): {m: x*(120//(j+1)) for m, x in p.items()}
                      for (i, j), p in self.rows.items()}, 120*self.den)

    def rot(self):
        return u*self.dv() - v*self.du()

    def D(self):
        # k' = -w z, h' = w h² z, z' = w(k-h³) where h = 1/k.
        rows = defaultdict(lambda: defaultdict(int))
        for key, p in self.rows.items():
            out = rows[key]
            for m, x in p.items():
                b = m + var(2)
                if (r := exponent(m, 0)):
                    out[b-var(0)+var(6)] -= r*x
                if (r := exponent(m, 1)):
                    out[b+var(1)+var(6)] += r*x
                if (r := exponent(m, 6)):
                    out[b-var(6)+var(0)] += r*x
                    out[b-var(6)+3*var(1)] -= r*x
        return Table(rows, self.den)

    def count(self):
        return sum(map(len, self.rows.values()))


def const(p):
    return Table({(0, 0): p})


one = const({0: 1})
u, v = Table({(1, 0): {0: 1}}), Table({(0, 1): {0: 1}})
X = [const({var(i): 1}) for i in range(64)]
k, h, w, iw, _, A, z, I6, pp4 = X[:9]
I2, I4, j2, j4, pp, pp2 = X[12:18]


def check_transfer():
    raw = poly("Raw", "pC52")
    jet = poly("JetC52", "jetC52")
    quot = poly("QuotC52", "quotC52")
    # K -> k², eta -> k z. Slots 13 and up are unchanged.
    slots = [var(5), var(2), var(12), var(9), var(3), 2, var(0)+var(6), var(7), var(8)]
    rec = {}
    for m, x in raw.items():
        assert all(not exponent(m, i) for i in range(9, 13))
        assert 2*exponent(m, 5) + exponent(m, 6) < 256
        r = ((m >> 104) << 104) + sum(exponent(m, i)*s for i, s in enumerate(slots))
        assert r not in rec
        rec[r] = x
    face = k*k + h*h + z*z - A.times(2)
    residual = face*const(quot) + const(rec).times(48) - (k**20)*const(jet)
    assert not laurent(residual.flat())
    print("transferRemainder PASS. Raw, quotient, jet terms", len(raw), len(quot), len(jet))
    sizes = Counter(m >> 56 for m in residual.flat())
    print("Before reciprocal reduction, terms, groups by slots ≥ 7, largest group",
          residual.count(), len(sizes), max(sizes.values()))


def inputs():
    """Reconstruct the particular sources of Ellipse.fifth 2 from the profiles."""
    q = u*u + v*v
    strength_tail = u
    for n in range(2, 6):
        for i in range(n+1):
            j = n-i
            strength_tail = strength_tail + X[20+6*i+j]*(u**i)*(v**j)
    inv = one
    for n in range(1, 6):
        inv = inv + (strength_tail**n).times((-1)**n * (n+1))

    def mean2(f):
        return (f.entry(2, 0) + f.entry(0, 2))/2

    combined = one - pp*q/2
    combined = combined + ((I2*j2).times(2) - pp2 - pp*mean2(inv*combined))*q*q/4
    rho = inv*combined
    speed = w.times(2) + j2*q + j4*q*q
    ang = I2 + I4*q + I6*q*q
    longitudinal = combined - speed*q*ang
    m4 = (rho.entry(4, 0).times(3) + rho.entry(2, 2) + rho.entry(0, 4).times(3))/8
    f = (pp + pp2*q + pp4*q*q)*(rho - one - mean2(rho)*q - m4*q*q)
    a, b, c, d = [f.part(i).rot() for i in range(1, 5)]
    ri = a.times(-1) - b/4 - (c.times(10)+c.rot().rot())/9 - (d.times(20)+d.rot().rot())/64
    radial = ((iw/2 - iw*iw*j2*q/4)*ri).upto(4)
    tau = I2 - w*(k*k + (h*h).times(3) + z*z)/2
    return rho, speed, ang, longitudinal, radial, tau


def dot(a, b):
    return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]


def check_entries():
    rho, speed, ang, longitudinal, radial, tau = inputs()
    ar = [table("Arc"+i+("" if i == "L" else "Part0"), "ar"+i) for i in "NLT"]
    wi = [table("Wind"+i+("" if i == "L" else "Part0"), "wi"+i) for i in "NLT"]

    # Form y5 from literal checkpoints. The u^4 free displacement is present.
    normal, lateral, tangent = [table("Third", "x3"+i) for i in "NLT"]
    normal = normal + table("Long", "a4")
    lateral = lateral - table("Jac", "b4") + table("Free", "f4")*(u**4)
    t4 = (u*table("Pu", "pu3") + v*table("Pv", "pv3")).part(4)/4
    tangent = tangent - t4 - table("Euler5", "t5")

    # Follow HalfDirect through the Jacobian correction. No free u^5 term.
    lon = (dot(wi, ar) - rho*longitudinal).part(5)
    normal = normal + h*lon/2
    a, b, c = normal.du(), lateral.du(), tangent.du()
    d, e, f = normal.dv(), lateral.dv(), tangent.dv()
    minors = [(b*f-c*e).upto(4), (c*d-a*f).upto(4), (a*e-b*d).upto(4)]
    jac = (dot(minors, [t.upto(4) for t in ar]) - rho).part(4)
    lateral = lateral - k*jac.integral()
    wind = (normal.D() + k*tangent - tau*lateral + speed*normal.rot(),
            lateral.D() + tau*normal + speed*lateral.rot(),
            one + tangent.D() - k*normal + speed*tangent.rot())

    for name, i, j, partial, extra in [
        ("pu23", 2, 3, Table.du, u*radial - v*ang),
        ("pv32", 3, 2, Table.dv, v*radial + u*ang),
    ]:
        deriv = [partial(t) for t in (normal, lateral, tangent)]
        actual = (dot(wind, deriv) - rho*extra).entry(i, j)
        target = table(name.upper(), name)
        diff = {}
        collect(diff, actual.flat(), target.den)
        collect(diff, target.flat(), -actual.den)
        assert not laurent(diff)
        print(name + "_check PASS. Computed terms, target terms, target denominator",
              actual.count(), target.count(), target.den)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_transfer()
    check_entries()
    print("Largest byte in the bitwise OR of all table codes", max(Table.mask.to_bytes(64)))
