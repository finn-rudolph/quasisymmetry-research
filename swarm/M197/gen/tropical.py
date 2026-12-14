"""M197: tropical determinant of the entry degrees of the eight rows (max over permutations of the summed
degrees), and the determinant of the leading coefficients on the optimal assignments."""
import re, itertools, sys
from fractions import Fraction
s = open("lean-pressure/QS/Data/AngularEightData.lean").read()
body = s.split("def rowNum")[1].split("def detNum")[0]
rows = []
for rtxt in body.split("],\n   [")[0:]:
    pass
# parse with a tiny tokenizer
toks = re.findall(r"\[|\]|Int\.(?:ofNat|negSucc) \(nat_lit \d+\)", body)
def val(t):
    k, n = re.match(r"Int\.(ofNat|negSucc) \(nat_lit (\d+)\)", t).groups()
    return int(n) if k == "ofNat" else -int(n) - 1
stack = [[]]
for t in toks:
    if t == "[": stack.append([])
    elif t == "]":
        x = stack.pop(); stack[-1].append(x)
    else: stack[-1].append(val(t))
M = stack[0][0]
deg = [[len(p) - 1 for p in r] for r in M]
for r in deg: print(r)
best = max(sum(deg[i][p[i]] for i in range(8)) for p in itertools.permutations(range(8)))
opt = [p for p in itertools.permutations(range(8)) if sum(deg[i][p[i]] for i in range(8)) == best]
print("tropical determinant (max summed degree)", best, "optimal assignments", len(opt))

# Dual weights: r_i + c_j >= deg_ij with sum = best (min-cost cover, by LP over small integer search).
from scipy.optimize import linprog
import numpy as np
NEG = -50
D = np.array([[d if d >= 0 else NEG for d in r] for r in deg], dtype=float)
# variables r_0..r_7, c_0..c_7 ; minimize sum ; constraints -(r_i + c_j) <= -D_ij
A_ub = []; b_ub = []
for i in range(8):
    for j in range(8):
        row = [0.0] * 16; row[i] = -1; row[8 + j] = -1
        A_ub.append(row); b_ub.append(-D[i, j])
res = linprog(np.ones(16), A_ub=np.array(A_ub), b_ub=np.array(b_ub), bounds=[(None, None)] * 16, method="highs")
w = [round(v) for v in res.x]
r, c = w[:8], w[8:]
shift = -min(c)
r = [x - shift for x in r]; c = [x + shift for x in c]
assert all(r[i] + c[j] >= deg[i][j] for i in range(8) for j in range(8))
print("row weights", r, "column weights", c, "sum", sum(r) + sum(c))
from flint import fmpq_mat, fmpq
den = [int(x) for x in re.findall(r"nat_lit (\d+)", s.split("def rowDen")[1].split("def rowNum")[0])]
Lm = [[fmpq(M[i][j][r[i] + c[j]], den[i]) if 0 <= r[i] + c[j] < len(M[i][j]) else fmpq(0) for j in range(8)] for i in range(8)]
tight = [["x" if (0 <= r[i] + c[j] < len(M[i][j]) and M[i][j][r[i] + c[j]] != 0) else "." for j in range(8)] for i in range(8)]
print("nonzero pattern of the leading matrix L (columns y d u e s w h r):")
for t in tight: print("  ", " ".join(t))
detL = fmpq_mat(Lm).det()
print("det L =", detL)
top = s.split("def predictedTop : ℚ := ")[1].split("\n")[0]
print("predictedTop line:", top[:120])
