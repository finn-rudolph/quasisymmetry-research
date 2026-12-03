"""Referee: (B) with z == 0 (one exponent r), every interval and cut point re-decided with Singular, all six rows at
once (redecide_B.decide), from M137's z-free groups (validated pointwise by indep_run.py at six r values).

    swarm/sw run M137 swarm/M137/review/redecide_Bzero.py > swarm/M137/review/redecide_Bzero.txt
"""
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import redecide_B as RB  # noqa: E402
import bspec  # noqa: E402
from b_cert import ROWS, X, L, r, Q  # noqa: E402

t0 = time.time()
for stage2 in (False, True):
    bspec.KEEP.clear()
    bspec.KEEP.add("mFFG")
    E = bspec.make(zero_z=True, stage2=stage2)
    S = E.all_rows(want=["C3", "L4_W11", "L5_W12", "L5_W21", "L4_H03", "L5_H04"], contractions=False)
    syms = {n: sp.Symbol(n) for n in E.names}
    syms.update(xi=X, la=L, r=r)
    G = {n: E.groups(S[n]) for n in ROWS}
    rmin = F(1, 4) if stage2 else F(0)
    cuts = sorted({F(a[0] - b[0], 2 * (a[1] - b[1])) for n in ROWS for a in G[n] for b in G[n]
                   if a[1] != b[1] and F(a[0] - b[0], 2 * (a[1] - b[1])) > rmin})
    bounds = [rmin] + cuts
    surv = []
    for i, a in enumerate(bounds):
        b = bounds[i + 1] if i + 1 < len(bounds) else None
        items = [("interval", (a, b), (a + b) / 2 if b is not None else a + 1)]
        if b is not None:
            items.append(("point", b, b))
        for kind, geom, rv in items:
            faces = {}
            for n in ROWS:
                o = {k: F(k[0], 2) - k[1] * rv for k in G[n]}
                mx = max(o.values())
                faces[n] = sp.expand(sum(E.to_sympy(G[n][k], drop_corr=True, syms=syms) for k in G[n] if o[k] == mx))
            if kind == "point":
                params, psub, member = (), {r: Q(rv)}, (lambda dd: True)
            else:
                params, psub = (r,), {}

                def member(dd, a=a, b=b):
                    v = F(int(sp.numer(dd[r])), int(sp.denom(dd[r])))
                    return v > a and (b is None or v < b)
            for bname, bsub in (("X=0", {X: 0}), ("X=rL", {X: r * L})):
                eqs = [sp.expand(faces[n].subs(bsub).subs(psub)) for n in ROWS]
                res = RB.decide(eqs, [L.subs(psub)], params, member)
                if res:
                    right = rv > F(1, 4) if kind == "point" else a >= F(1, 4)
                    tag = "to stage 2" if (not stage2 and right) else f"SURVIVES {res}"
                    surv.append(f"{kind} {geom} {bname}: {tag}")
    print(f"stage {2 if stage2 else 1}: {len(cuts)} cuts, {2 * (2 * len(cuts) + 1)} branch-strata; not excluded:")
    for s_ in surv:
        print("   ", s_)
print(f"total {time.time() - t0:.0f}s")
