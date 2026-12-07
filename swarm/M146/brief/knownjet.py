"""M146 brief writer: known solutions. A Killing (helically symmetric) germ has constant frame-quotient data, so it is
a stationary point of D on the chart, and the eight rows vanish there at the germ's constants.

Test with the lane-facing loader only (attach/rows/laurent.py, standard library): at random rational t, c, d, dl and
random omF, omG, lFG, lGG, put a = c + d - dl t/2, hF = a^2 + 2 dl t c, u = -sigma, v = sigma, e = 0
(sigma = dl t + 2(c - d)): then Dt = Dc = Dd = Da = 0. Solve Du = 0 for hFF, De = 0 for lFF, Xi = 0 for hFFF
(each linear). Then the seven level-5 rows are affine in the five level-5 constants: report the ranks of the 7 x 5
matrix and of the augmented 7 x 6 matrix. Rank 5 / 5 means the level-5 rows are consistent at the stationary point
(two nontrivial identities), as they must be at a Killing germ.
"""
import random
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/M146/attach/rows"))
import laurent as L  # noqa: E402

LOW = ("hFF", "lFF", "hFFF")
L5 = ("hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")


def linsolve(f, pt, name):
    """f affine in pt[name]: return the root."""
    p0, p1 = dict(pt), dict(pt)
    p0[name], p1[name] = Fraction(0), Fraction(1)
    v0, v1 = L.ev(f, p0), L.ev(f, p1)
    p2 = dict(pt)
    p2[name] = Fraction(2)
    assert L.ev(f, p2) == 2 * v1 - v0, f"{name} not affine"
    assert v1 != v0, f"{name} absent"
    return -v0 / (v1 - v0)


def rank(M):
    M = [row[:] for row in M]
    r = 0
    for col in range(len(M[0])):
        piv = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col] / M[r][col]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return r


def main():
    data = L.load(ROOT / "swarm/M146/attach/rows")
    random.seed(4146)
    for trial in range(4):
        q = lambda: Fraction(random.choice([-1, 1]) * random.randint(1, 9), random.randint(1, 5))
        pt = {k: q() for k in L.ALL}
        t, c, d, dl = pt["t"], pt["c"], pt["d"], pt["dl"]
        sigma = dl * t + 2 * (c - d)
        pt.update(a=c + d - dl * t / 2, u=-sigma, v=sigma, e=Fraction(0))
        pt["hF"] = pt["a"] ** 2 + 2 * dl * t * c
        for x in ("t", "c", "d", "a"):
            assert L.ev(data.field[x], pt) == 0
        pt["hFF"] = linsolve(data.field["u"], pt, "hFF")
        assert L.ev(data.field["u"], pt) == 0 and L.ev(data.field["v"], pt) == 0
        pt["lFF"] = linsolve(data.field["e"], pt, "lFF")
        assert L.ev(data.field["e"], pt) == 0
        pt["hFFF"] = linsolve(data.chart["R0_Xi"], pt, "hFFF")
        M = []
        for name in L.ROWS[1:]:
            base = dict(pt, **{k: Fraction(0) for k in L5})
            v0 = L.ev(data.chart[name], base)
            row = []
            for k in L5:
                p1 = dict(base)
                p1[k] = Fraction(1)
                row.append(L.ev(data.chart[name], p1) - v0)
            M.append(row + [v0])
        r5 = rank([row[:5] for row in M])
        ra = rank(M)
        print(f"trial {trial}: stationary point, rank of the 7 x 5 level-5 matrix {r5}, augmented {ra}")
        assert ra == r5, "level-5 rows inconsistent at a stationary point"
    print("PASS: at random stationary points the level-5 rows are consistent (the Killing germs satisfy the rows)")


if __name__ == "__main__":
    main()
