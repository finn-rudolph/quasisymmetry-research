"""M160 first test, part H: truth samples (affine fibre at random positions and profiles, mod 32003) for smaller row
sets and at the special profiles of X89 (g = omega_F - 4 = 0; k = 2 l_FG + omega_F omega_G = 0; h_F = 0)."""
import random
from fractions import Fraction
import common
from flint import fmpq
from qslib import singular
from generators import own
from test1 import specialize, sing, RA, VEL

SETS = {
    "rows 0-8 (6H03, W12, W21)": list(range(9)),
    "rows 0-7 (no W21'')": list(range(8)),
    "rows 0,1,2,3,4,6,7 (X89's q rows)": [0, 1, 2, 3, 4, 6, 7],
    "rows 0-5 (6H03, W12)": list(range(6)),
    "rows 0,1,3,4,6,7 (orders <= 1)": [0, 1, 3, 4, 6, 7],
    "rows 0,3,6 (order 0)": [0, 3, 6],
}
SPECIAL = {"generic": {}, "g=0": {"omF": 4}, "g=k=0": {"omF": 4, "lFG": None}, "hF=0": {"hF": 0},
           "g=k=0,hF=0": {"omF": 4, "lFG": None, "hF": 0}}
for name, sub in SETS.items():
    for sp, over in SPECIAL.items():
        if sp != "generic" and not name.startswith("rows 0-8") and not name.startswith("rows 0,1,2,3,4,6,7"):
            continue
        res = []
        for seed in (21, 22):
            rng = random.Random(seed)
            pos = tuple(Fraction(rng.randint(2, 30), rng.randint(1, 7)) for _ in range(3))
            prof = {p: Fraction(rng.randint(-30, 30), rng.randint(1, 7)) for p in own.PROF}
            for k, val in over.items():
                if val is not None:
                    prof[k] = Fraction(val)
            if "lFG" in over:
                prof["lFG"] = -prof["omF"]*prof["omG"]/2
            polys = [RA.from_dict({m: fmpq(c.numerator, c.denominator)
                                   for m, c in specialize(i, pos, tuple(prof[p] for p in own.PROF)).items()})
                     for i in sub]
            src = [singular.ring(32003, VEL), singular.ideal(polys, VEL, char=32003), "ideal B = std(I);",
                   singular.emit("dim", "dim(B)"), singular.emit("vdim", "vdim(B)")]
            v = sing("\n".join(src), f"H {name} {sp} {seed}")
            res.append((v["dim"], v["vdim"]))
        print(f"{name:38s} {sp:12s} affine (dim, vdim) at two samples: {res}", flush=True)
