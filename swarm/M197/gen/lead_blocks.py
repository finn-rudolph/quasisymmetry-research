"""M197: block structure of the weighted leading matrix L of the eight rows at the jet.

Reads rowNum / rowDen from lean-pressure/QS/Data/AngularEightData.lean (the Lean input itself), forms
L[i][j] = coeff_{r_i + c_j} of d_i C_i[j] with the weights of QS/Lib/AngularEightTruncated.lean, prints its
zero pattern, and tests whether L is block triangular with a 4 x 4 fast block (columns y d u e) and a slow
block (columns s w h r), and how det L compares with a^43 * fast * slow (QS.AngularEight.predictedTop).
Run from the checkout root:  swarm/sw run <ID> swarm/M197/gen/lead_blocks.py
"""
import ast
import itertools
import re
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "lean-pressure/QS/Data/AngularEightData.lean"
RW = [1, 0, 0, 0, 0, 1, 1, 2]
CW = [4, 3, 3, 3, 0, 0, 2, 1]
COLS = "y d u e s w h r".split()


def lean_def(text, name):
    m = re.search(rf"def {name} : [^\n]*:=\n(.*?)\n\n", text, re.S)
    body = m.group(1)
    body = re.sub(r"Int\.ofNat \(nat_lit (\d+)\)", r"\1", body)
    body = re.sub(r"Int\.negSucc \(nat_lit (\d+)\)", lambda g: str(-(int(g.group(1)) + 1)), body)
    body = re.sub(r"nat_lit (\d+)", r"\1", body)
    body = re.sub(r"\(\((-?\d+) : ℚ\) / (\d+)\)", r"(\1, \2)", body)
    return ast.literal_eval(body.strip())


def det(m):
    n = len(m)
    m = [[Fraction(x) for x in r] for r in m]
    d = Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if m[r][c] != 0), None)
        if p is None:
            return Fraction(0)
        if p != c:
            m[c], m[p] = m[p], m[c]
            d = -d
        d *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            for k in range(c, n):
                m[r][k] -= f * m[c][k]
    return d


def main():
    text = DATA.read_text()
    rows = lean_def(text, "rowNum")
    dens = lean_def(text, "rowDen")
    L = [[(rows[i][j][RW[i] + CW[j]] if RW[i] + CW[j] < len(rows[i][j]) else 0) for j in range(8)]
         for i in range(8)]
    print("zero pattern of L (rows C_0..C_7, columns", " ".join(COLS) + "):")
    for i in range(8):
        print(f"  C_{i}  " + " ".join("x" if L[i][j] else "." for j in range(8)))
    print("nonzero entries:", sum(1 for r in L for v in r if v))
    fast, slow = range(4), range(4, 8)
    # Is there a set of 4 rows whose fast-column block and complementary slow block factor det L?
    dL = det(L)
    print("det L (integer rows) =", dL)
    hits = []
    for R in itertools.combinations(range(8), 4):
        S = [i for i in range(8) if i not in R]
        zero_rs = all(L[i][j] == 0 for i in R for j in slow)   # rows R vanish on slow columns
        zero_sf = all(L[i][j] == 0 for i in S for j in fast)   # rows S vanish on fast columns
        if zero_rs or zero_sf:
            df = det([[L[i][j] for j in fast] for i in R])
            ds = det([[L[i][j] for j in slow] for i in S])
            sign = (-1) ** (sum(R) - sum(range(4)))
            hits.append((R, zero_rs, zero_sf, df, ds, sign * df * ds == dL))
    for h in hits:
        print("rows", h[0], "zero on slow cols" if h[1] else "", "zero on fast cols" if h[2] else "",
              "| det fast block", h[3], "| det slow block", h[4], "| product = det L:", h[5])
    if not hits:
        print("no block-triangular split of L into fast and slow columns")
    prod_den = 1
    for d in dens:
        prod_den *= d
    print("det L / prod d_i =", dL / prod_den)


if __name__ == "__main__":
    main()
