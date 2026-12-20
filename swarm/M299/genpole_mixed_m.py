"""M299. The generic mixed place with SYMBOLIC exponent m (exact, sympy; complements genpole_mixed.py).

Ansatz (leading terms only; m any real number, not necessarily an integer):
    K = kap0 l^m (1 + ...),  x = xi l^-1 (1 + ...),  xi (1 + xi) != 0,
    p = x + K'/(2K) = (xi + m/2) l^-1 + ...,   Y = Yc l^(m-2) + ...,  Yc = -kap0 xi (1+xi)/(2n)   (Riccati, m < 1).
Every monomial of a raw X162 row then has leading term coefficient * l^(a + b m).  The script groups the monomials by
(a, b), prints the lower Newton boundary for m < 1 (which group is lowest on which interval of m; ties), takes the
leading group of Q2, C32, Q3 on m < 1, checks it against the integer runs of genpole_mixed.py, and computes
Res_xi of the leading factors of Q2 and C32 (and Q3) as polynomials in m.
usage: genpole_mixed_m.py
"""
import sys, time
from fractions import Fraction
sys.path.insert(0, "swarm/X162")
import cartesian as C
import sympy as sp

t0 = time.time()
m, xi, k0, n = sp.symbols("m xi kap0 n")
Yc = -k0 * xi * (1 + xi) / (2 * n)
PI = xi + m / 2
R = C.raw(top=4, plateau=False)
CONSTS = set("I2 b20 b11 b02 pp c30 c21 c12 c03 I4 j2".split())


def mono(md):
    """leading (a, b, coefficient) of a monomial given as {variable: exponent}"""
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
            j = int(v[1:])
            a += (-2 - j) * e
            b += e
            c *= (Yc * sp.prod([m - 2 - i for i in range(j)])) ** e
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


groups = {}
for nm in ("Q2", "C32", "Q3"):
    gr = {}
    for mon, cf in R[nm].to_dict().items():
        md = {v: int(e) for v, e in zip(C.names, mon) if int(e)}
        a, b, c = mono(md)
        gr[(a, b)] = gr.get((a, b), 0) + sp.Rational(int(cf.p), int(cf.q)) * c
    gr = {ab: sp.factor(sp.expand(c)) for ab, c in gr.items()}
    gr = {ab: c for ab, c in gr.items() if c != 0}
    groups[nm] = gr
    print(f"{nm}: {len(R[nm].to_dict())} monomials, {len(gr)} non-zero (a,b) groups  ({time.time()-t0:.1f} s)", flush=True)


def lowest_on(gr, mval):
    vals = {ab: ab[0] + ab[1] * mval for ab in gr}
    lo = min(vals.values())
    return lo, [ab for ab, v in vals.items() if v == lo]


out = {}
for nm, gr in groups.items():
    # scan m < 1 on a fine rational grid and at all breakpoints where two groups tie
    bps = set()
    abs_ = list(gr)
    for i in range(len(abs_)):
        for j in range(i + 1, len(abs_)):
            (a1, b1), (a2, b2) = abs_[i], abs_[j]
            if b1 != b2:
                t = Fraction(a2 - a1, b1 - b2)
                if t < 1:
                    bps.add(t)
    probe = sorted(bps)
    grid = [Fraction(-40)] + probe + [Fraction(1)]
    mids = [(grid[i] + grid[i + 1]) / 2 for i in range(len(grid) - 1)]
    lead_groups = set()
    for t in mids:
        lo, abl = lowest_on(gr, t)
        assert len(abl) == 1
        lead_groups.add(abl[0])
    ties = []
    for t in probe:
        lo, abl = lowest_on(gr, t)
        if len(abl) > 1:
            ties.append((t, abl))
    print(f"\n{nm}: leading group(s) for generic m < 1 (m > -40): {sorted(lead_groups)}; ties at m < 1 among lowest:"
          f" {[(str(t), abl) for t, abl in ties][:10]}")
    for ab in sorted(lead_groups):
        print(f"   group {ab} (power l^({ab[0]} + {ab[1]} m)): {gr[ab]}")
    out[nm] = gr[sorted(lead_groups)[0]] if len(lead_groups) == 1 else None

# compare with the integer runs of genpole_mixed.py (m = 0, -2)
ref = {
    ("Q2", 0): k0**2 * xi**2 * (xi + 1)**2 * (xi**2 + 23 * xi + 40) / (6 * n**2),
    ("Q2", -2): k0**2 * xi**2 * (xi + 1)**2 * (xi**2 + 45 * xi + 112) / (6 * n**2),
    ("C32", 0): -k0**3 * xi**2 * (xi + 1)**2 * (11 * xi**4 + 358 * xi**3 + 767 * xi**2 - 486 * xi - 1680) / (48 * n**3),
    ("C32", -2): -k0**3 * xi**2 * (xi + 1)**2 * (11 * xi**4 + 682 * xi**3 + 2013 * xi**2 - 3158 * xi - 12320) / (48 * n**3),
    ("Q3", -6): k0**3 * xi**3 * (xi + 1)**2 * (2 * xi**5 + 571 * xi**4 + 45280 * xi**3 + 501931 * xi**2 + 1948292 * xi + 2454144) / (16 * n**4),
}
ok = True
for (nm, mv), r in ref.items():
    d = sp.simplify(out[nm].subs(m, mv) - r) if out[nm] is not None else None
    print(f"check {nm} at m = {mv} against genpole_mixed.py: difference {d}")
    ok = ok and d == 0

q = sp.factor_list(sp.numer(sp.together(out["Q2"])))
print("\nQ2 leading, factor list:", q)
qx = [f for f, e in q[1] if f.has(xi) and f not in (xi, xi + 1)]
assert len(qx) == 1
qx = qx[0]
for nm in ("C32", "Q3"):
    f = sp.factor_list(sp.numer(sp.together(out[nm])))
    print(f"{nm} leading, factor list:", f)
    fx = sp.prod([g_**e for g_, e in f[1] if g_.has(xi) and g_ not in (xi, xi + 1)])
    res = sp.factor(sp.resultant(qx, fx, xi))
    print(f"Res_xi(Q2 factor, {nm} factor) as a polynomial in m:\n   {res}")
    rp = sp.Poly(sp.numer(sp.together(res)), m)
    rr = [r_ for r_ in sp.real_roots(rp)]
    print(f"   real roots in m: {[sp.nsimplify(r_) if r_.is_rational else sp.N(r_, 8) for r_ in rr]}")
    print(f"   real roots with m < 1: {[sp.N(r_, 8) for r_ in rr if r_ < 1]}")
print("\ngenpole_mixed_m:", "PASS (integer runs reproduced)" if ok else "FAIL", f"({time.time()-t0:.1f} s)")
