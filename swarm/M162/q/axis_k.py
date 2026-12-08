"""M162: X89's axis-layer identity extended to k != 0.  At g = 0 (omega_F = 4), l_FG = (k - 4 omega_G)/2, all other
profiles symbolic, positions t, c, d symbolic: the first-h remainders of the 24 rows at the boundary point
x = v = eta = 0 of q (X89 sec. 5, axis_layer.py) equal c_i(t,c,d) * k, with no other profile constant.
Rows: the X89 referee's export (indep_rows.py, from X88's raw.py), delta = 1.  Same linear algebra as X89's
axis_layer.py: the boundary columns of rows 0, 3, 6 at t = c = d = 1 (X88 sec. 3: one position unit per row) give
the first-h corrections of (v0, e0, s0); substitute into all 24 rows.
Usage: swarm/sw run M162 swarm/M162/q/axis_k.py
"""
import sys
from collections import defaultdict
from math import comb
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89/review"))
from indep_rows import rows as export  # noqa: E402
from indep_checks import DEG, NU, PROF  # noqa: E402

R = export(None, log=lambda s: None)
remaining = [p for p in PROF if p not in ("omF", "lFG")]
SH = 8                                                      # shift for Laurent position exponents
ctx = fmpq_mpoly_ctx.get(("t", "c", "d", "k", *remaining))
gens = dict(zip(ctx.names(), ctx.gens()))
mat, rhs = [], []
for i, row in enumerate(R):
    r = [fmpq(0)] * 3
    hp1 = ctx.constant(0)
    for (T, C, Dd, a, u, v, e, *p), co in row.items():
        hp = DEG[i] - (a + u + v + 2 * e)
        prof = dict(zip(PROF, p))
        co = co * 4 ** prof.pop("omF")                      # g = 0
        lfg = prof.pop("lFG")                               # l_FG = k/2 - 2 omG
        if hp == 0 and not any(prof.values()) and lfg == 0:
            if u + v + e == 1:
                r[0] += v * co
                r[1] += e * co
            if u + v + e == 2:
                r[2] += (-1) ** v * co
        if hp == 1 and u + v + e == 0:
            base = {"t": T - NU[i // 3] + SH, "c": C - 1 + SH, "d": Dd - 1 + SH}
            assert min(base.values()) >= 0
            for j in range(lfg + 1):                        # (k/2 - 2 omG)^lfg
                ex = [base["t"], base["c"], base["d"], j] + [prof[q] + (lfg - j if q == "omG" else 0)
                                                             for q in remaining]
                hp1 += ctx.from_dict({tuple(ex): co * comb(lfg, j) * fmpq(1, 2 ** j) * (-2) ** (lfg - j)})
    mat.append(r)
    rhs.append(hp1)
piv = [0, 3, 6]
inv = fmpq_mat([mat[i] for i in piv]).inv()
tangent = [-sum((inv[a, b] * rhs[k] for b, k in enumerate(piv)), ctx.constant(0)) for a in range(3)]
allk = True
for i in range(24):
    rem = rhs[i] + sum((p * v for p, v in zip(mat[i], tangent)), ctx.constant(0))
    kdeg = {int(m[3]) for m in rem.monoms()}
    other = any(sum(m[4:]) for m in rem.monoms())
    ok = (not rem) or (kdeg == {1} and not other)
    allk &= ok
    print(f"row {i:2d}: first-h remainder at the boundary point = k * ({rem // gens['k'] if ok and rem else rem})"
          if rem else f"row {i:2d}: first-h remainder 0", flush=True)
print("g = 0: every first-h remainder at q is k times a polynomial in t, c, d (no other profile):", allk)
for nm, tv in zip(("v0", "e0", "s0"), tangent):
    print(f"first-h correction of {nm} (times shift units):", tv)
