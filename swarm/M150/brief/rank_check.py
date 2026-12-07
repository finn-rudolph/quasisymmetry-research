"""Rank of the seven level-5 chart rows R1..R7 in the five level-5 constants (they are affine in them), at random
rational points: generic (expect 5), on D a = 0 (expect 4), on D a = D b = 0 with b = a + dl t (expect 3).
Run: swarm/sw run M150 swarm/M150/brief/rank_check.py"""
import sys, random
from fractions import Fraction as Fr
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "M146" / "attach" / "rows"))
import laurent  # noqa: E402
L = laurent.load(str(Path(__file__).resolve().parents[2] / "M146" / "attach" / "rows"))
LV5 = ("hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")
random.seed(150)


def rnd():
    return Fr(random.randint(-9, 9) or 1, random.randint(1, 7))


def rank(M):
    M = [r[:] for r in M]
    rk, cols = 0, len(M[0])
    for j in range(cols):
        piv = next((i for i in range(rk, len(M)) if M[i][j] != 0), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][j] != 0:
                f = M[i][j] / M[rk][j]
                M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk


def coeff_matrix(pt):
    rows = []
    for r in laurent.ROWS[1:]:
        base = dict(pt, **{k: 0 for k in LV5})
        b0 = laurent.ev(L.chart[r], base)
        rows.append([laurent.ev(L.chart[r], dict(base, **{k: 1})) - b0 for k in LV5])
    return rows


if __name__ == '__main__':
    ok = True
    for trial in range(3):
        pt = {n: rnd() for n in laurent.ALL}
        r_gen = rank(coeff_matrix(pt))
        # D a = 0: hF = a^2 + 2 dl t c
        p1 = dict(pt); p1["hF"] = p1["a"] ** 2 + 2 * p1["dl"] * p1["t"] * p1["c"]
        r_a = rank(coeff_matrix(p1))
        # D a = D b = 0: also D(a + dl t) = dl D t = 0 -> D t = 0 -> a = c + d - dl t / 2
        p2 = dict(pt); p2["a"] = p2["c"] + p2["d"] - p2["dl"] * p2["t"] / 2
        p2["hF"] = p2["a"] ** 2 + 2 * p2["dl"] * p2["t"] * p2["c"]
        r_ab = rank(coeff_matrix(p2))
        print(f"trial {trial}: generic {r_gen}, Da=0 {r_a}, Da=Db=0 {r_ab}")
        ok &= (r_gen, r_a, r_ab) == (5, 4, 3)
    print("OK" if ok else "UNEXPECTED")
    sys.exit(0 if ok else 3)
