"""M149 brief writer: at random rational chart points (constants random), the 7 x 5 coefficient matrix of the five
level-5 constants in R1..R7 and the augmented 7 x 6 matrix: ranks (X73's rank lemma says 3 + [Da != 0] + [Db != 0],
consistent where Da Db != 0). Also at points with Da = 0 (hF := a^2 + 2 dl t c)."""
import random, sys
from fractions import Fraction as Fr
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/M149/attach/rows"))
import laurent as L
sys.path.insert(0, str(ROOT / "swarm/M149/brief"))
from check_q import rank
L5 = ("hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")
data = L.load(ROOT / "swarm/M149/attach/rows")
random.seed(5)
rnd = lambda: Fr(random.choice([-1, 1]) * random.randint(1, 9), random.randint(1, 5))
for trial in range(4):
    pt = {k: rnd() for k in L.ALL}
    if trial == 3:
        pt["hF"] = pt["a"] ** 2 + 2 * pt["dl"] * pt["t"] * pt["c"]
    M = []
    for name in L.ROWS[1:]:
        base = dict(pt, **{k: Fr(0) for k in L5}); v0 = L.ev(data.chart[name], base)
        M.append([L.ev(data.chart[name], dict(base, **{k: Fr(1)})) - v0 for k in L5] + [v0])
    Da = L.ev(data.field["a"], pt)
    print(f"trial {trial}: Da = {Da}; rank {rank([r[:5] for r in M])}, augmented {rank(M)}")
