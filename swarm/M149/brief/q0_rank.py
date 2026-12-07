"""M149 brief writer: what the rows say at a zero of q (q0 = qb0 = 0), at random real data (exact, Q(i)).
Reports: the coefficients of hFF in C3, lFF in W11, hFFF in R0 at q0 = qb0 = 0, and the complex rank of the
7 x 5 coefficient matrix of the five level-5 constants in R1..R7 there (generic rank on the chart: 5 where
Da Db != 0). Also the values of D(q0) etc.: at q0 = 0 the derivation is regular (D q0 = q1)."""
import random, sys
from fractions import Fraction as Fr
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/M149/attach/rows"))
import qform
from qform import GQ
L5 = ("hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")

def rank(M):
    M = [r[:] for r in M]; r = 0
    for col in range(len(M[0])):
        piv = next((i for i in range(r, len(M)) if not M[i][col] == 0), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and not M[i][col] == 0:
                f = M[i][col] / M[r][col]; M[i] = [x - f*y for x, y in zip(M[i], M[r])]
        r += 1
    return r

Q = qform.load(ROOT / "swarm/M149/attach/rows")
random.seed(7)
rnd = lambda: Fr(random.choice([-1, 1]) * random.randint(1, 9), random.randint(1, 5))
for trial in range(3):
    om, t = rnd(), abs(rnd())
    pt = {"t": GQ(t), "dl": GQ(0, -2*om), "a": GQ(rnd(), om*t), "q0": GQ(0), "qb0": GQ(0)}
    for j in range(1, 8):
        pt[f"q{j}"] = GQ(rnd(), rnd()); pt[f"qb{j}"] = pt[f"q{j}"].conj()
    for k in qform.CONST[1:]:
        pt[k] = GQ(rnd())
    pt["hF"] = GQ(-abs(rnd()))
    out = []
    for row, name in (("C3", "hFF"), ("W11", "lFF"), ("R0_Xi", "hFFF")):
        v0 = qform.ev(Q[row], dict(pt, **{name: GQ(0)})); v1 = qform.ev(Q[row], dict(pt, **{name: GQ(1)}))
        out.append(f"{name} coeff in {row}: {v1 - v0}")
    M = []
    for name in qform.ROWS[3:]:
        base = dict(pt, **{k: GQ(0) for k in L5}); v0 = qform.ev(Q[name], base)
        M.append([qform.ev(Q[name], dict(base, **{k: GQ(1)})) - v0 for k in L5])
    print(f"trial {trial}: " + "; ".join(out) + f"; rank of level-5 constant matrix at q0 = 0: {rank(M)}")
