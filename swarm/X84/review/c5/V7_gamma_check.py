"""Gamma (X84 intermediate.md) against X86 fork E's own W31 weight-3 form at several positions.
Gamma = 8 z (v - 128 c z)^2 + [5 (v - 128 c z) - 512 hF omG z] A, with v = r - 1 (fork E's grading, A of weight 2).
Reads own_double.py transcripts given on the command line; prints the ratio W31_3 / Gamma (must be a constant)."""
import sys
import sympy as sp
v, z, A, hF, omG = sp.symbols("v z A hF omG")
for path in sys.argv[1:]:
    blocks = open(path).read().split("positions ")[1:]
    for blk in blocks:
        head = blk.splitlines()[0]
        c = sp.Rational(head.split("c = ")[1].split(",")[0])
        w31 = next(l for l in blk.splitlines() if l.startswith("W31 weights"))
        forms = sp.sympify(w31.split(":", 1)[1].strip())
        g = 8 * z * (v - 128 * c * z)**2 + (5 * (v - 128 * c * z) - 512 * hF * omG * z) * A
        print(head, "| W31 weight-3 / Gamma =", sp.simplify(sp.sympify(forms[3]) / g))
