"""Fork A (REVIEW_3): direct check of the lane's exact equal-rate static base on the referee rows (review/eng.py).

Static face at p = 1: monomials t^i x^0 (jets of total order j) with i - j minimal in the row (A = T = 0 in the
frozen chart). Scaled jets J_k = t^k D^k at A = T = 0 satisfy J_{k+1} = E J_k with E = t D.
Base: E c = 1/8 + k c, E d = 1/8 - k d (k an arbitrary constant). Every static row must vanish identically.
Own code; only the raw rows come from eng.py.
"""
import sys
from pathlib import Path
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import eng  # noqa: E402

k, c, d = s.symbols("k c d")
Jc = {0: c}
Jd = {0: d}
for n in range(1, eng.JM):
    Jc[n] = k**(n - 1) * (s.Rational(1, 8) + k * c)
    Jd[n] = (-k)**(n - 1) * (s.Rational(1, 8) - k * d)
prof = {p: s.Symbol(p) for p in eng.PROF}
rows = eng.rows()
for name in ["C3", "W11", "W30", "W31", "H30", "H31", "H32", "H33", "H40", "H41", "H42", "H43", "H44"]:
    poly, top = rows[name]
    terms = []
    for ex, co in poly.terms():
        dd = dict(zip(eng.NAMES, ex))
        if dd["x"]:
            continue
        j = sum(n * dd[f"c{n}"] + n * dd[f"d{n}"] for n in range(eng.JM))
        terms.append((dd["t"] - j, dd, co))
    lo = min(w for w, _, _ in terms)
    val = 0
    nterms = 0
    for w, dd, co in terms:
        if w != lo:
            continue
        nterms += 1
        m = s.Rational(int(co.p), int(co.q))
        for n in range(eng.JM):
            m *= Jc[n]**dd[f"c{n}"] * Jd[n]**dd[f"d{n}"]
        for p in eng.PROF:
            m *= prof[p]**dd[p]
        m *= s.Symbol("b")**dd["b"]
        val += m
    print(name, "static terms", nterms, "value on the base:", s.expand(val), flush=True)
# a negative control: perturb the base (1/8 -> 1/7 for c) and show the rows do not vanish
Jc2 = {0: c}
for n in range(1, eng.JM):
    Jc2[n] = k**(n - 1) * (s.Rational(1, 7) + k * c)
poly, top = rows["W30"]
val = 0
terms = []
for ex, co in poly.terms():
    dd = dict(zip(eng.NAMES, ex))
    if dd["x"]:
        continue
    j = sum(n * dd[f"c{n}"] + n * dd[f"d{n}"] for n in range(eng.JM))
    terms.append((dd["t"] - j, dd, co))
lo = min(w for w, _, _ in terms)
for w, dd, co in terms:
    if w == lo:
        m = s.Rational(int(co.p), int(co.q))
        for n in range(eng.JM):
            m *= Jc2[n]**dd[f"c{n}"] * Jd[n]**dd[f"d{n}"]
        val += m
print("control (c' = 1/7 + k c) W30:", s.factor(val) != 0, flush=True)
print("complete", flush=True)
