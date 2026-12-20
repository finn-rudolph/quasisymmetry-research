"""M299. Zeros of K with symbolic order m (exact, sympy; companion of genpole_mixed_m.py).

Ansatz: K = kap0 l^m (1 + ...), x = xi l^-1 (1 + ...) (xi any, 0 included: x regular), with either
    m > 1 (any xi), or 0 < m < 1 and xi = 0, or 1/2 < m < 1 and xi = -1 (x = -1/l + x0 + ...: x' - x^2 = O(1/l)).
Then n^2 K^-2 ~ n^2 kap0^-2 l^(-2m) dominates x' - x^2 - n^2 in Riccati, so
    Y = K/(2n) (x' - x^2 - n^2 (1 - K^-2)) = (n/(2 kap0)) l^(-m) (1 + o(1)),   p = (xi + m/2) l^-1 + ...
Groups the monomials of the raw rows by the leading power l^(a + b m), finds the lowest group on m in (0,1) and
on m > 1 (ties at breakpoints), and prints its coefficient, factored.
usage: genpole_zero_m.py
"""
import sys, time
from fractions import Fraction
sys.path.insert(0, "swarm/X162")
import cartesian as C
import sympy as sp

t0 = time.time()
m, xi, k0, n = sp.symbols("m xi kap0 n")
Yc = n / (2 * k0)
PI = xi + m / 2
R = C.raw(top=4, plateau=False)
CONSTS = set("I2 b20 b11 b02 pp c30 c21 c12 c03 I4 j2".split())


def mono(md):
    a, b, c = 0, 0, sp.Integer(1)
    kp = md.pop("k", 0) - md.pop("ki", 0)
    assert kp % 2 == 0
    b += kp // 2
    c *= k0 ** (kp // 2)
    for v, e in md.items():
        if v[0] == "P" and v[1:].isdigit():
            j = int(v[1:])
            a += -(1 + j) * e
            c *= (PI * (-1) ** j * sp.factorial(j)) ** e
        elif v[0] == "T" and v[1:].isdigit():
            j = int(v[1:])          # Y = Yc l^(-m): D^j Y = Yc (-m)(-m-1)...(-m-j+1) l^(-m-j)
            a += -j * e
            b += -e
            c *= (Yc * sp.prod([-m - i for i in range(j)])) ** e
        elif v == "x":
            a += -e
            c *= xi ** e
        elif v == "nu":
            c *= n ** e
        elif v == "ni":
            c *= n ** (-e)
        elif v in CONSTS:
            c *= sp.Symbol(v) ** e
        else:
            raise ValueError(v)
    return a, b, c


def lowest_on(gr, mval):
    vals = {ab: ab[0] + ab[1] * mval for ab in gr}
    lo = min(vals.values())
    return lo, [ab for ab, v in vals.items() if v == lo]


ok = True
for nm in ("Q2", "C32", "Q3"):
    gr = {}
    for mon, cf in R[nm].to_dict().items():
        md = {v: int(e) for v, e in zip(C.names, mon) if int(e)}
        a, b, c = mono(md)
        gr[(a, b)] = gr.get((a, b), 0) + sp.Rational(int(cf.p), int(cf.q)) * c
    gr = {ab: sp.factor(sp.expand(c)) for ab, c in gr.items()}
    gr = {ab: c for ab, c in gr.items() if c != 0}
    for lo_, hi_, label in ((Fraction(0), Fraction(1), "0 < m < 1 (xi = 0 only)"), (Fraction(1), None, "m > 1")):
        bps = set()
        abs_ = list(gr)
        for i in range(len(abs_)):
            for j in range(i + 1, len(abs_)):
                (a1, b1), (a2, b2) = abs_[i], abs_[j]
                if b1 != b2:
                    t = Fraction(a2 - a1, b1 - b2)
                    if t > lo_ and (hi_ is None or t < hi_):
                        bps.add(t)
        probe = sorted(bps)
        top = hi_ if hi_ is not None else (probe[-1] + 10 if probe else lo_ + 10)
        grid = [lo_] + probe + [top]
        mids = [(grid[i] + grid[i + 1]) / 2 for i in range(len(grid) - 1)]
        leads = []
        for t in mids:
            _, abl = lowest_on(gr, t)
            assert len(abl) == 1
            if abl[0] not in leads:
                leads.append(abl[0])
        ties = [(str(t), lowest_on(gr, t)[1]) for t in probe if len(lowest_on(gr, t)[1]) > 1]
        print(f"{nm}, {label}: lowest group(s) {leads}; ties among the lowest at {ties}")
        for ab in leads:
            c = gr[ab]
            c0 = c.subs(xi, 0) if label.startswith("0") else c
            print(f"    group {ab}: {c0}")
            if label.startswith("0"):
                print(f"      (general xi: {sp.factor(c)}; at xi = -1, for 1/2 < m < 1: {sp.factor(c.subs(xi, -1))})")
            ok = ok and sp.simplify(c0) != 0
        for t, abl in ties:
            s_ = sp.factor(sum(gr[ab] for ab in abl).subs(m, sp.Rational(t)))
            print(f"    at m = {t}: sum of tied groups = {s_}")
print(f"\n({time.time()-t0:.1f} s)")
