"""Referee of M147: the Laurent claim of (C3) in a second engine.
Uses the X88 referee's own engine (swarm/X88/review/own.py: section Kb = 1, K = 1/t, no X88 code), whose polynomial
ring has t, 1/t, c, 1/c, d, 1/d and otherwise only polynomial generators (a, u, v, eta, delta, profiles). Solving C3 and
W11 there divides only by the monomials 8 c d / t and 32 c d (asserted inside own.py). Here: build the field with all
profiles and delta symbolic, then evaluate the eight fixed-profile rows on the solved jets (outputs(orders=1)), and
assert that every row and every field component is an element of that ring, with no generator besides the allowed ones.
Run: SW_MEM_GB=1 swarm/sw run M147 swarm/M147/review/laurent_second_engine.py
"""
import sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X88/review"))
import own  # noqa: E402

t0 = time.time()
F = own.Field({p: None for p in own.PROF}, None)
allowed = set(own.NAMES) - {"G", "P1", "P2"}
def gens_used(f):
    used = set()
    for ex in f.monoms():
        for i, e in enumerate(ex):
            if e:
                used.add(own.NAMES[i])
    return used
for k, f in F.base_field.items():
    assert gens_used(f) <= allowed, (k, gens_used(f) - allowed)
print("field components: in Q[t^+-1, c^+-1, d^+-1, a, u, v, eta, delta, profiles]", f"{time.time()-t0:.1f}s")
res = F.outputs(orders=1)
for name, m, (f,) in res:
    assert gens_used(f) <= allowed, (name, gens_used(f) - allowed)
    assert f != own.ZERO
    print(name, "charge", m, "terms", len(f), "generators", sorted(gens_used(f) & {"ti", "ci", "di"}))
print("eight rows (times t^m): Laurent in t, c, d only; no other denominator.", f"{time.time()-t0:.1f}s")
print("SECOND ENGINE LAURENT CHECK PASSED")
