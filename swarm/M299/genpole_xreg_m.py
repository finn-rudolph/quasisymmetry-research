"""M299. x regular at a pole of K of order -m (m < 0 real, m != -2 is new; m = -2 is Proposition G)
(exact, sympy; weights as in genpole_mixed_m.py, now with an independent exponent s for Y).

Ansatz: K = kap0 l^m (1+...), x = x0 + ..., p = (m/2) l^-1 + ..., Y = y l^s (1+...), s >= m (Riccati:
Y = K (x' - x^2 - n^2 + n^2 K^-2)/(2n) with a regular bracket for m < 0).
Every monomial of a raw row has leading power l^(a + b m + c s).  For given (m, s) the script finds the lowest
power and its coefficient.  Regimes tested (by hand these are the only ones where Q2 can balance):
    A: -1 < m < 0, any s >= m           (expected: only the p-terms, (2/3) m^2 (m+3) != 0)
    B: -2 < m <= -1, s = -1             (expected: (2/3)(m+3)(4y^2+m^2), so y = +-i m/2)
    C: m < -2, s = m/2                  (expected: -(m/3)(kap0 + 4 y^2), so kap0 = -4 y^2)
    D: m < -2, s != m/2 (s >= m)        (expected: impossible)
For B and C it then substitutes the Q2 condition into the leading coefficients of C32 and Q3.
The scan uses a grid of rational (m, s) inside each regime (plus the vertices of the arrangement of tie lines).
usage: genpole_xreg_m.py
"""
import sys, time, itertools
from fractions import Fraction as F
sys.path.insert(0, "swarm/X162")
import cartesian as C
import sympy as sp

t0 = time.time()
m, s, y, k0, n, x0 = sp.symbols("m s y kap0 n x0")
R = C.raw(top=4, plateau=False)
CONSTS = set("I2 b20 b11 b02 pp c30 c21 c12 c03 I4 j2".split())


def mono(md):
    """leading (a, b, c, coefficient) of a monomial: power l^(a + b m + c s)"""
    a, b, c_, cf = 0, 0, 0, sp.Integer(1)
    kp = md.pop("k", 0) - md.pop("ki", 0)
    assert kp % 2 == 0
    b += kp // 2
    cf *= k0 ** (kp // 2)
    for v, e in md.items():
        if v[0] == "P" and v[1:].isdigit():
            j = int(v[1:])
            a += -(1 + j) * e
            cf *= ((m / 2) * (-1) ** j * sp.factorial(j)) ** e
        elif v[0] == "T" and v[1:].isdigit():
            j = int(v[1:])
            a += -j * e
            c_ += e
            cf *= (y * sp.prod([s - i for i in range(j)])) ** e
        elif v == "x":
            cf *= x0 ** e
        elif v == "nu":
            cf *= n ** e
        elif v == "ni":
            cf *= n ** (-e)
        elif v in CONSTS:
            cf *= sp.Symbol(v) ** e
        else:
            raise ValueError(v)
    return (a, b, c_), cf


groups = {}
for nm in ("Q2", "C32", "Q3"):
    gr = {}
    for mon, cf in R[nm].to_dict().items():
        md = {v: int(e) for v, e in zip(C.names, mon) if int(e)}
        key, c = mono(md)
        gr[key] = gr.get(key, 0) + sp.Rational(int(cf.p), int(cf.q)) * c
    gr = {k_: sp.expand(c) for k_, c in gr.items()}
    groups[nm] = {k_: c for k_, c in gr.items() if c != 0}
    print(f"{nm}: {len(groups[nm])} groups ({time.time()-t0:.1f} s)", flush=True)


def lowest(gr, mv, sv):
    vals = {k_: k_[0] + k_[1] * mv + k_[2] * sv for k_ in gr}
    lo = min(vals.values())
    keys = [k_ for k_, v in vals.items() if v == lo]
    return lo, keys


def lead(gr, mv, sv, subs_s=None):
    lo, keys = lowest(gr, mv, sv)
    c = sum(gr[k_] for k_ in keys)
    if subs_s is not None:
        c = c.subs(s, subs_s)
    return lo, keys, sp.factor(c)


def scan(label, pts, s_of_m=None):
    print(f"\n--- regime {label}")
    seen = {}
    for mv, sv in pts:
        for nm in ("Q2", "C32", "Q3"):
            lo, keys = lowest(groups[nm], mv, sv)
            seen.setdefault(nm, set()).add(tuple(sorted(keys)))
    for nm in ("Q2", "C32", "Q3"):
        print(f"  {nm}: lowest group sets met on the grid: {sorted(seen[nm])}")
    return seen


ok = True
# Regime A: -1 < m < 0, s >= m
ptsA = [(F(-k, 7), F(-k, 7) + F(j, 5)) for k in range(1, 7) for j in range(0, 12)]
seenA = scan("A (-1 < m < 0, s >= m)", ptsA)
for keys in seenA["Q2"]:
    c = sp.factor(sum(groups["Q2"][k_] for k_ in keys))
    print(f"    Q2 coefficient on {keys}: {c}")
# Regime B: -2 < m <= -1, s = -1
ptsB = [(F(-1) - F(k, 9), F(-1)) for k in range(0, 9)]
seenB = scan("B (-2 < m <= -1, s = -1)", ptsB)
condB = {}
for nm in ("Q2", "C32", "Q3"):
    for keys in seenB[nm]:
        c = sp.factor(sum(groups[nm][k_] for k_ in keys).subs(s, -1))
        condB.setdefault(nm, []).append((keys, c))
        print(f"    {nm} coefficient on {keys} (s = -1): {c}")
# Regime C: m < -2, s = m/2
ptsC = [(F(-2) - F(k, 3), (F(-2) - F(k, 3)) / 2) for k in range(1, 40)]
seenC = scan("C (m < -2, s = m/2)", ptsC)
condC = {}
for nm in ("Q2", "C32", "Q3"):
    for keys in seenC[nm]:
        c = sp.factor(sum(groups[nm][k_] for k_ in keys).subs(s, m / 2))
        condC.setdefault(nm, []).append((keys, c))
        print(f"    {nm} coefficient on {keys} (s = m/2): {c}")
# Regime D: m < -2, s >= m, s != m/2
ptsD = [(mv, sv) for mv in [F(-2) - F(k, 3) for k in range(1, 25)]
        for sv in [mv + F(j, 4) for j in range(0, 40)] if sv != mv / 2]
seenD = scan("D (m < -2, s >= m, s != m/2)", ptsD)
for keys in seenD["Q2"]:
    c = sp.factor(sum(groups["Q2"][k_] for k_ in keys))
    print(f"    Q2 coefficient on {keys}: {c}")

# substitute the Q2 conditions
print("\n--- B with y = +- i m/2:")
for sign in (1, -1):
    for nm in ("C32", "Q3"):
        for keys, c in condB[nm]:
            print(f"  y = {sign} i m/2: {nm} on {keys}: {sp.factor(sp.expand(c.subs(y, sign * sp.I * m / 2)))}")
print("--- C with kap0 = -4 y^2:")
for nm in ("C32", "Q3"):
    for keys, c in condC[nm]:
        print(f"  {nm} on {keys}: {sp.factor(sp.expand(c.subs(k0, -4 * y**2)))}")
print(f"\n({time.time()-t0:.1f} s)")
