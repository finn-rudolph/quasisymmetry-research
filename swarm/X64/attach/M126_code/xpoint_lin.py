"""
The linearised system (Xi) of Proposition 7.6 at axisymmetric vacuum fields phi + f whose critical circle is a
nondegenerate X-point (f = q1 (x^2 - z^2) + 2 q2 x z + ...): exact dimension of the 1-jets of formal solutions for
sample values, truncation degrees 3, 4, 5 (result.md, Section 7e.2, Remark (vi)).  Expected: 2 for n = 1 (rigid
motions), 0 for n = 2, 3 from degree 4 on.
Run: python3 code/xpoint_lin.py        (20 s)
"""
import sys
from fractions import Fraction as Fr
import multipole_lin as ml
from rigidity_cert import GQ

def harmonic_f2(q1, q2, extra, Dmax):
    """f with quadratic part q1 (x^2 - z^2) + 2 q2 x z, exactly harmonic (axisymmetric) up to degree Dmax"""
    from math import comb
    def harm(d, g, h):
        out = {}
        for k in range(d + 1):
            c = comb(d, k)
            re, im = [(1, 0), (0, 1), (-1, 0), (0, -1)][k % 4]
            val = Fr(g) * re * c + Fr(h) * im * c
            if val != 0:
                out[(d - k, k)] = val
        return out
    f = {}
    parts = {2: harm(2, q1, q2)}
    f.update(parts[2])
    for d in range(3, Dmax + 1):
        prev = parts[d - 1]
        rhs = {}
        for (i, j), v in prev.items():
            if i >= 2:
                rhs[(i - 1, j)] = rhs.get((i - 1, j), 0) - v * i * (i - 1)
            if j >= 2:
                rhs[(i + 1, j - 2)] = rhs.get((i + 1, j - 2), 0) - v * j * (j - 1)
            if i >= 1:
                rhs[(i - 1, j)] = rhs.get((i - 1, j), 0) - v * i
        part = {}
        for b in range(2, d + 1):
            a = d - b
            r = rhs.get((a, b - 2), 0)
            part[(a, b)] = (r - (a + 2) * (a + 1) * part.get((a + 2, b - 2), 0)) / (b * (b - 1))
        g, h = extra.get(d, (0, 0))
        for k, v in harm(d, g, h).items():
            part[k] = part.get(k, 0) + v
        part = {k: v for k, v in part.items() if v != 0}
        parts[d] = part
        for k, v in part.items():
            f[k] = f.get(k, 0) + v
    return {k: GQ(v) for k, v in f.items()}

cases = [("X-point, Q real (q2=0): W=0 on axis", Fr(1, 5), Fr(0), {}),
         ("X-point, up-down symmetric (q1=0)", Fr(0), Fr(1, 5), {}),
         ("generic X-point", Fr(1, 7), Fr(1, 5), {3: (Fr(1, 3), Fr(-1, 4))})]
Ds = [3, 4, 5]
for title, q1, q2, extra in cases:
    f = harmonic_f2(q1, q2, extra, max(Ds) + 2)
    print("==", title)
    for n in (1, 2, 3):
        print("   n = %d: dim of 1-jets of solutions at D = %s: %s" % (n, Ds, [ml.one_jet_dim(n, f, D) for D in Ds]), flush=True)
