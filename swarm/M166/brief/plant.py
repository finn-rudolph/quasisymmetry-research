"""M166 brief writer, control for pair.py: plant a rational point P in Z(kappa).

Random rational P in U and random kappa_low (delta != 0); the six level-4/5 constants (hFFF, mFFF, mFFG, mFGG, mGGG,
hFFFF) are solved from R0 = R1 = R2 = R3 = DR1 = DR2 = 0 at P (affine in them; Theorem B.1 of M163: unique solution when
Da*Db != 0).  Prints the spec for pair.py and P.  A pair cut through P's coordinates must then NOT be the unit ideal.

Usage: swarm/sw run M166 swarm/M166/brief/plant.py SEED [lowspec]
  lowspec: "dl=1" to keep kappa_low at the radial model (all other low constants 0), else random.
"""
import os
import random
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gens  # noqa: E402
import fl  # noqa: E402

HI = ("hFFF", "mFFF", "mFFG", "mFGG", "mGGG", "hFFFF")


def main():
    seed = int(sys.argv[1])
    rnd = random.Random(seed)
    low = {k: Fraction(rnd.randint(-9, 9) or 1, rnd.randint(1, 5)) for k in fl.CONST if k not in HI}
    if len(sys.argv) > 2 and sys.argv[2] == "dl=1":
        low = {k: Fraction(0) for k in low}
        low["dl"] = Fraction(1)
    P = {n: Fraction(rnd.randint(-9, 9) or 1, rnd.randint(1, 5)) for n in fl.CHART}
    S = fl.Sys(low, free=HI)
    R = {"R0": S.rows["R0_Xi"], "R1": S.rows["R1_W12"], "R2": S.rows["R2_W21"], "R3": S.rows["R3_H04"]}
    R["DR1"] = S.D(R["R1"]); R["DR2"] = S.D(R["R2"])
    # each generator at P is affine in HI: build the 6x7 system
    import flint
    M = []
    for k in gens.NAMES:
        num = R[k][0]
        row = [Fraction(0)] * 7
        for ex, co in zip(num.monoms(), num.coeffs()):
            val = Fraction(int(co.p), int(co.q))
            for n, e in zip(S.names, ex):
                if e and n in fl.CHART:
                    val *= P[n] ** int(e)
            hi = [int(e) for n, e in zip(S.names, ex) if n in HI]
            assert sum(hi) <= 1
            j = hi.index(1) if sum(hi) == 1 else 6
            row[j] += val
        M.append(row)
    A = flint.fmpq_mat([[flint.fmpq(x.numerator, x.denominator) for x in r[:6]] for r in M])
    b = flint.fmpq_mat([[flint.fmpq(-r[6].numerator, r[6].denominator)] for r in M])
    sol = A.solve(b)
    kap = dict(low)
    for j, n in enumerate(HI):
        q = sol[j, 0]
        kap[n] = Fraction(int(q.p), int(q.q))
    # check
    S2, R2 = gens.six({k: v for k, v in kap.items() if v != 0})
    for k in gens.NAMES:
        num = R2[k][0]
        val = Fraction(0)
        for ex, co in zip(num.monoms(), num.coeffs()):
            v = Fraction(int(co.p), int(co.q))
            for n, e in zip(S2.names, ex):
                if e:
                    v *= P[n] ** int(e)
            val += v
        assert val == 0, k
    print("SPEC " + ",".join("%s=%s" % (k, v) for k, v in kap.items() if v != 0))
    print("P " + " ".join("%s=%s" % (n, P[n]) for n in fl.CHART))


if __name__ == "__main__":
    main()
