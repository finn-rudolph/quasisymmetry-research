"""M278 brief, first test: does nonzero shear j2 couple to a cubic-first transported addition at P5?

X158 (ad58b373, dca0c785) treats cubic-first transport at zero transform derivatives. For jets with QS through
physical order four and p_psi(0) != 0, X166 core.md Sec. 2 forces j2 = 0 only for a first addition of degree j <= 2
(j + 2 <= b_* = 4), so a cubic first addition with j2 != 0 is a jet case no fact covers.

Engine: X162's independent Cartesian disk (swarm/X162/cartesian.py, ACCEPTED in b29712d1), unchanged, except that
the particular beta with free shear (plateau=False) also receives the cubic kernel ker[3] (both cubic harmonics,
m = 1 and m = 3, both phases). Degrees one and two stay particular (cubic-first). The degree-5 transport, where
j2 q R ker[3] first appears, is beyond P5 and is not imposed. Output: for each P5 row, whether it contains a monomial
with both j2 and a cubic oscillator, and the size of that mixed part.
"""
import sys
import time

sys.path.insert(0, "swarm/X162")
import cartesian as C  # noqa: E402

orig_data = C.data


def data_cubic_shear(top, plateau):
    assert not plateau
    S, beta, I, G, om = orig_data(top, plateau)
    g, q, u, v = C.g, C.q, C.u, C.v
    ker3 = q * (g['a3'] * u + g['b3'] * v) + g['c3'] * (u**3 - 3 * u * v * v) + g['d3'] * (3 * u * u * v - v**3)
    beta = dict(beta)
    beta[3] = beta[3] + ker3
    return S, beta, I, G, om


C.data = data_cubic_shear
t0 = time.time()
rows = C.raw(4, plateau=False)
print(f"P5 rows with free shear and the cubic kernel computed in {time.time() - t0:.1f} s")
names = C.names
ij2 = names.index("j2")
osc = [names.index(s) for s in ("a3", "b3", "c3", "d3")]
for key in ("Q2", "C32", "Q3", "C42", "C43", "Q4"):
    f = rows[key]
    mixed = 0
    cubic = 0
    shear = 0
    for exps, c in zip(f.monoms(), f.coeffs()):
        has_j2 = exps[ij2] > 0
        has_osc = any(exps[i] > 0 for i in osc)
        mixed += has_j2 and has_osc
        cubic += has_osc
        shear += has_j2
    print(f"{key}: terms {len(f)}, with j2 {shear}, with a cubic oscillator {cubic}, with both {mixed}")
    if mixed:
        # the mixed part, linear in the oscillators: show the j2 * oscillator coefficients' sizes
        part = C.ring.from_dict({exps: c for exps, c in zip(f.monoms(), f.coeffs())
                    if exps[ij2] > 0 and any(exps[i] > 0 for i in osc)})
        print(f"   mixed part (first 400 chars): {str(part)[:400]}")

# The cubic part of each P5 row (compare b29712d1: 5(C43, C42, Q4) change by
# (3 c3 - a3, b3 - 9 d3, 2 p (a3 + 9 c3) + 4 n (b3 + 9 d3)), p = P0 here).
for key in ("C42", "C43", "Q4"):
    f = rows[key]
    part = C.ring.from_dict({exps: c for exps, c in zip(f.monoms(), f.coeffs())
                if any(exps[i] > 0 for i in osc)})
    print(f"cubic part of {key}: {part}")
