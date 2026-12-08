"""Rank of the 7x5 coefficient matrix of R1..R7 in the level-5 constants at random rational points."""
import sys, os, random
sys.path.insert(0, "../rows")
import laurent
from fractions import Fraction
import sympy
L = laurent.load("../rows")
CH, CONST, ALL, ROWS = laurent.CHART, laurent.CONST, laurent.ALL, laurent.ROWS
L5 = ("hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")
rnd = random.Random(5)
for trial in range(3):
    pt = {k: Fraction(rnd.randint(-9, 9) or 1, rnd.randint(1, 5)) for k in ALL}
    M = []
    for name in ROWS[1:]:
        f = L.chart[name]
        base = dict(pt); base.update({k: 0 for k in L5})
        n0 = laurent.ev(f, base)
        row = []
        for k in L5:
            p1 = dict(base); p1[k] = 1
            row.append(laurent.ev(f, p1) - n0)
        M.append(row + [n0])
    M = sympy.Matrix([[sympy.Rational(x.numerator, x.denominator) for x in r] for r in M])
    print("trial", trial, "rank L =", M[:, :5].rank(), " augmented rank =", M.rank(), " rank of W rows =", M[:2, :5].rank(), " rank H rows", M[2:, :5].rank())
    # hFFFF column
    print("   hFFFF column:", [str(x) for x in M[:, 0]])
