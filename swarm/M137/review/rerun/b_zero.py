"""(B), the case z == 0 (with hF = 0 this includes x == 0): one exponent r > 0.

z == 0 gives V = X(X - rL) = 0 and L != 0, so the branches are X = 0 and X = rL (guard L).  The r-axis is cut at
every tie point of two groups of a row; on each open interval and at each point the faces are read and decided as in
b_cert.py.  Stage 1 on r > 0; stage 2 (hFF = hFFF = hFFFF = 0, lFF, mFFF substituted, mFFG free) on r > 1/4.

    swarm/sw run M137 swarm/M137/b_zero.py > swarm/M137/b_zero.txt
"""
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bspec  # noqa: E402
from b_cert import ROWS, decide, strip_nonzero, X, L, r, Q, check_stage1_tops, CHECKED  # noqa: E402

t0 = time.time()


def order(key, rv):
    return F(key[0], 2) - key[1] * rv


summary = []
for stage2 in (False, True):
    bspec.KEEP.clear()
    bspec.KEEP.add("mFFG")
    E = bspec.make(zero_z=True, stage2=stage2)
    S = E.all_rows(want=["C3", "L4_W11", "L5_W12", "L5_W21", "L4_H03", "L5_H04"], contractions=False)
    syms = {n: sp.Symbol(n) for n in E.names}
    syms.update(xi=X, la=L, r=r)
    G = {n: E.groups(S[n]) for n in ROWS}
    for n in ROWS:
        assert all(k[2] == 0 for k in G[n]), "z-free rows expected"
    rmin = F(1, 4) if stage2 else F(0)
    cuts = set()
    for n in ROWS:
        ks = list(G[n])
        for i in range(len(ks)):
            for j in range(i + 1, len(ks)):
                db = ks[i][1] - ks[j][1]
                if db:
                    rv = F(ks[i][0] - ks[j][0], 2 * db)
                    if rv > rmin:
                        cuts.add(rv)
    cuts = sorted(cuts)
    pts = []
    bounds = [rmin] + cuts
    for i, a in enumerate(bounds):
        b = bounds[i + 1] if i + 1 < len(bounds) else None
        mid = (a + b) / 2 if b is not None else a + 1
        pts.append(("interval", (a, b), mid))
        if b is not None:
            pts.append(("point", b, b))
    print(f"stage {2 if stage2 else 1}: {len(cuts)} cut points; {time.time() - t0:.1f}s", flush=True)
    for kind, geom, rv in pts:
        faces = {}
        for n in ROWS:
            m = max(order(k, rv) for k in G[n])
            tops = [k for k in G[n] if order(k, rv) == m]
            faces[n] = sp.expand(sum(E.to_sympy(G[n][k], drop_corr=True, syms=syms) for k in tops))
        if kind == "point":
            params, psub = (), {r: Q(rv)}

            def member(d):
                return True
        else:
            params, psub = (r,), {}
            a, b = geom

            def member(d, a=a, b=b):
                v = F(int(sp.numer(d[r])), int(sp.denom(d[r])))
                return v > a and (b is None or v < b)
        verdicts = []
        for bname, bsub in (("X=0", {X: 0}), ("X=rL", {X: r * L})):
            gs = [L]
            eqs = {n: strip_nonzero(sp.expand(faces[n].subs(bsub).subs(psub)), gs) for n in ROWS}
            for subset in (("N",), ("C3", "L4_H03"), ("C3", "L4_H03", "L5_H04"), ("L4_W11", "P", "N")):
                res = decide([eqs[n] for n in subset], gs, params, member)
                if res == []:
                    verdicts.append(f"{bname}: EXCLUDED by {'+'.join(subset)}")
                    break
            else:
                right = (kind == "point" and rv > F(1, 4)) or (kind == "interval" and geom[0] >= F(1, 4))
                if not stage2 and right:
                    tops = {}
                    for n in ROWS:
                        mm = max(order(k, rv) for k in G[n])
                        tops[n] = [k for k in G[n] if order(k, rv) == mm]
                    check_stage1_tops(E, G, syms, tops, rv)
                verdicts.append(f"{bname}: {'stage 2' if (not stage2 and right) else 'SURVIVES'} "
                                f"{res if stage2 else ''}")
        desc = f"{kind} {geom if kind == 'interval' else rv}"
        print(f"== {desc}: " + "; ".join(verdicts), flush=True)
        summary.append((2 if stage2 else 1, desc, "; ".join(verdicts)))
print(f"stage-1 tops checked exactly on {len(CHECKED)} stage-2 strata")
print(f"total {time.time() - t0:.1f}s")
