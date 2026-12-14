"""M197: is there an optimal dual (row weights r, column weights c, sum 21, deg C_i[j] <= r_i + c_j) whose
weighted leading matrix L is block triangular for a split of the rows into 4 + 4, with a fast block on columns
y d u e and a slow block on s w h r? If so, coeff_det_of_weights + a block determinant would prove the
recombination a_21 = (fast block) * (slow block) structurally. Integer LP per row split (scipy HiGHS).
Run from the checkout root:  swarm/sw run <ID> swarm/M197/gen/block_weights.py
"""
import itertools
import re
from pathlib import Path

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

ROOT = Path(__file__).resolve().parents[3]
s = (ROOT / "lean-pressure/QS/Data/AngularEightData.lean").read_text()
body = s.split("def rowNum")[1].split("def detNum")[0]
toks = re.findall(r"\[|\]|Int\.(?:ofNat|negSucc) \(nat_lit \d+\)", body)


def val(t):
    k, n = re.match(r"Int\.(ofNat|negSucc) \(nat_lit (\d+)\)", t).groups()
    return int(n) if k == "ofNat" else -int(n) - 1


stack = [[]]
for t in toks:
    if t == "[":
        stack.append([])
    elif t == "]":
        x = stack.pop()
        stack[-1].append(x)
    else:
        stack[-1].append(val(t))
M = stack[0][0]
deg = [[len(p) - 1 for p in r] for r in M]   # -1 for the zero polynomial
FAST, SLOW = range(4), range(4, 8)
BIG = 60


def solve(R, mode):
    """r, c integers, r_i + c_j >= deg_ij, sum = 21; strict (> deg) on the off-diagonal block:
    mode 'RS': rows R on slow columns; mode 'SF': the other rows on fast columns."""
    S = [i for i in range(8) if i not in R]
    A, lo = [], []
    for i in range(8):
        for j in range(8):
            if deg[i][j] < 0:
                continue
            strict = (mode == "RS" and i in R and j in SLOW) or (mode == "SF" and i in S and j in FAST)
            row = np.zeros(16)
            row[i] = 1
            row[8 + j] = 1
            A.append(row)
            lo.append(deg[i][j] + (1 if strict else 0))
    A.append(np.ones(16))
    lo.append(21)
    up = [np.inf] * (len(lo) - 1) + [21]
    res = milp(c=np.zeros(16), constraints=LinearConstraint(np.array(A), lo, up),
               integrality=np.ones(16), bounds=Bounds(-BIG, BIG))
    return None if res.x is None else [round(v) for v in res.x]


found = 0
for R in itertools.combinations(range(8), 4):
    for mode in ("RS", "SF"):
        w = solve(R, mode)
        if w:
            found += 1
            r, c = w[:8], w[8:]
            print("rows", R, "mode", mode, "r", r, "c", c)
print("block-triangular optimal duals found:", found)
