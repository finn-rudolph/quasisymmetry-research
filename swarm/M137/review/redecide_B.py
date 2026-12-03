"""Referee: re-decide every stratum of M137's (B) certificate with Singular (own decision procedure), from M137's
parametric faces (validated pointwise against the referee's own engine in indep_run.py) and M137's strata geometry.

For each stratum and branch: faces (+ guard) -> Singular elimination onto the free exponents.  Unit -> excluded.
One free exponent: rational roots of the eliminant inside the open stratum are re-tested as points.  Two free
exponents: eliminate onto r; its rational roots whose line meets the open cell are re-tested as edges in q.
The membership tests are M137's geometry (b_cert.stratum_params); the algebra is Singular's.

    swarm/sw run M137 swarm/M137/review/redecide_B.py > swarm/M137/review/redecide_B.txt
"""
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import indep_faces as IF  # noqa: E402
import b_cert as BC  # noqa: E402

t0 = time.time()
X, L, Z, r, q = BC.X, BC.L, BC.Z, BC.r, BC.q
inv = sp.Symbol("inv")


def elim(eqs, guards, keep):
    eqs = IF.presolve([sp.expand(e) for e in eqs if sp.expand(e) != 0])
    if any(e.is_number for e in eqs):
        return [sp.Integer(1)]
    g = sp.expand(sp.prod(guards)) if guards else sp.Integer(1)
    sysm = eqs + [sp.expand(inv * g - 1)]
    vs = sorted(set().union(*[e.free_symbols for e in sysm]) | set(keep), key=str)
    names = [str(v) for v in vs]
    others = "*".join(n for n in names if n not in [str(k) for k in keep])
    from qslib import singular
    script = singular.ring(0, names, order="dp", name="RR") + "\n" + singular.ideal(sysm, variables=names) + "\n" + \
        f"ideal E = eliminate(I, {others});\n" + singular.emit("E", "E")
    run = singular.run(script, timeout=600, max_rss_gb=2.5, cores="0-3")
    if not run.ok:
        raise RuntimeError("Singular failed")
    return [sp.sympify(p) for p in run.values["E"].split(",") if p.strip()]


def rat_roots(polys, var):
    """rational roots common to the univariate polynomials in var (None if no nonzero univariate generator)"""
    uni = [p for p in polys if p != 0 and p.free_symbols <= {var}]
    if not uni:
        return None
    if any(p.is_number for p in uni):
        return []
    g = uni[0]
    for p in uni[1:]:
        g = sp.gcd(g, p)
    if g.is_number:
        return []
    return sorted(set(sp.roots(sp.Poly(g, var), filter="Q", multiple=True)))


def decide(eqs, guards, params, member, depth=0):
    """returns list of surviving parameter dicts; 'FAMILY' entries mean a positive-dimensional survivor."""
    if not params:
        E = elim(eqs, guards, [])
        return [] if E == [1] or any(p.is_number and p != 0 for p in E) else [{}]
    last = params[-1]
    E = elim(eqs, guards, list(params))
    if any(p.is_number and p != 0 for p in E):
        return []
    Er = elim(eqs, guards, [last]) if len(params) > 1 else E
    roots = rat_roots(Er, last)
    if roots is None:
        return [{"FAMILY": tuple(str(p) for p in params), "E": E}]
    out = []
    for rt in roots:
        if not member({last: rt}):
            continue
        rest = tuple(p for p in params if p != last)
        sub = {last: rt}
        res = decide([e.subs(sub) for e in eqs], [g.subs(sub) for g in guards], rest,
                     (lambda d, sub=sub: member({**d, **sub})) if rest else member, depth + 1)
        for s_ in res:
            s_ = dict(s_)
            s_[last] = rt
            out.append(s_)
    return out


def main():
    summary = []
    for stage2 in (False, True):
        E, G, rows, syms, tri, rmin = BC.analyse_stage(stage2)
        st = BC.strata_list(rows, tri)
        for kind, geom, c in st:
            u, v = c
            w = 1 - u - v
            if w <= 0 or u <= 0 or u / w <= rmin:
                continue
            if not stage2 and kind == "vertex" and BC.to_rq(geom) == (F(1, 4), F(1, 2)):
                continue   # the corner: not decided by M137 either (excluded elsewhere, ACCEPTED)
            line = (v == 0)
            params, psub, member = BC.stratum_params(kind, geom)
            tops = {R.name: tuple(sorted(R.tops(c))) for R in rows}
            faces = {n: BC.face(E, G, syms, n, tops[n]) for n in BC.ROWS}
            if line:
                branches = [("Z=V", {Z: X * (X - r * L)}, [X, X - r * L])]
            else:
                branches = [("X=0", {X: 0}, [L, Z]), ("X=rL", {X: r * L}, [L, Z])]
            right = (all(4 * p[0] - (1 - p[0] - p[1]) > 0 for p in [geom]) if kind == "vertex" else
                     all(4 * p[0] - (1 - p[0] - p[1]) >= 0 for p in geom) and 4 * u - w > 0)
            verdicts = []
            for bname, bsub, guards in branches:
                gs = [sp.expand(g.subs(psub)) for g in guards]
                eqs = [sp.expand(faces[n].subs(bsub).subs(psub)) for n in BC.ROWS]
                res = decide(eqs, gs, params, member)
                if not res:
                    verdicts.append(f"{bname}: EXCLUDED")
                elif not stage2 and right:
                    verdicts.append(f"{bname}: to stage 2")
                else:
                    verdicts.append(f"{bname}: SURVIVES {res}")
            line_ = f"stage {2 if stage2 else 1}: {BC.describe(kind, geom)}{' [LINE]' if line else ''}: " + \
                "; ".join(verdicts)
            print(line_, flush=True)
            summary.append(line_)
    print(f"total {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
