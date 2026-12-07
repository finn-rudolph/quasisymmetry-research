"""closing_R1.json: R = 1, w0 free, N = 3 (brief's fin_R1w_N3.txt).  Every step is exact over Q.
1. Unit pivots (rational or dl-power slopes, Markowitz order), every equation stripped of its dl-power factor.
2. Level-1 equations (coefficients at t^1): four relations read off a Groebner basis (Singular std over Q with
   dl*idl - 1), each linear in one variable with a dl-power slope; each is derived from the level-1 equations by a
   stored `lincomb` (Singular lift with idl cleared by dl^K) and `divide` by dl^K, then pivoted.  Afterwards every
   level-1 equation is a multiple of q = 48*w0^2 + 13*w0*dl - 246.
3. split q = 0 / q != 0.
   q != 0: the level-1 equations divided by q (by_nonzero) and by dl powers; a Singular lift of 1 (4 cofactors,
   136 characters).
   q = 0: every equation reduced mod q in w0 (stored remainders), dl powers divided out.  Then recomputed
   resultants only (no stored cofactors): omG out with W11[2], x2 out, w0 out with q gives U(dl) from
   R0_Xi[2], R3_H04[2] (U = P8*(dl-36)^2*(dl+36)^2, P8 an irreducible octic); mFFG, mFGG out of R1_W12[2],
   R2_W21[2], W11[3] (mGGG leaves with them), then omG, x2, w0 gives V(dl) (degree 24).  gcd(U, V) =
   (dl-36)^2*(dl+36)^2; split on its factors; in each branch (dl = 36, dl = -36) a Singular lift of 1 over Q of the
   branch equations (6 cofactors, about 4 KB).
Usage: gen_R1.py [--in EQS.txt] [--out OUT.json]  (default: the brief's fin_R1w_N3.txt, ./closing_R1.json).
"""
import copy
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from elim import Elim, gb_with_inverse, linear_candidates, derive2, singular_lift, reduce_quadratic  # noqa: E402

QT = "48*w0^2 + 13*w0*dl - 246"
BEST = "--best" in sys.argv  # try four candidates per derived pivot, keep the smallest (changes the q = 0 chain)
t0 = time.time()
ARGS = dict(zip(sys.argv[1::2], sys.argv[2::2]))  # optional: --in EQS.txt --out OUT.json
SRC = ARGS.get("--in", str(Path(__file__).resolve().parents[2] / "brief" / "fin_R1w_N3.txt"))
E = Elim(SRC, extra=["iq"])
E.default_strip = True
E.unit_pivots(allow_units=True, verbose=False)
E.drop_zero()
print(f"after unit pivots: {E.size()[:2]}", flush=True)


def lev(n):
    return 0 if n.startswith("[") else (99 if n[0] in "gh" else int(n.split("[")[1][:-1]))


def guided(E, L, label, cnt, tmo=150, reduce_q=None):
    while True:
        names = [n for n in E.eqs if lev(n) <= L and E.eqs[n] != 0]
        gb = gb_with_inverse(E, names, timeout=120)
        if gb is None or any(g.is_constant() for g in gb):
            return cnt
        cands = linear_candidates(E, gb)
        if not cands:
            return cnt
        maxdeg = {v: max(f.degrees()[E.vars.index(v)] for f in E.eqs.values()) for v in E.vars}
        if L == 1:
            cands.sort(key=lambda c: (maxdeg[c[2]] > 1, c[0] * maxdeg[c[2]]))
        else:
            cands.sort(key=lambda c: (c[2].startswith("m"), maxdeg[c[2]] > 1, len(str(c[1]))))
        # try the first four candidates on copies; keep the one with the smallest stored multipliers
        best = None
        for sz, h, v, unit in cands[:(4 if BEST else 1)]:
            F = copy.copy(E)
            F.eqs, F.steps, F.nonzero = dict(E.eqs), list(E.steps), dict(E.nonzero)
            r_ = derive2(F, names, h, f"{label}{cnt}", timeout=tmo)
            if r_ is not None and (best is None or r_[2] < best[0][2]):
                best = (r_, F, sz, v, unit)
        if best is None:
            return cnt
        res, F, sz, v, unit = best
        E.eqs, E.steps, E.nonzero = F.eqs, F.steps, F.nonzero
        E.pivot(res[0], v, unit)
        print(f"  {label}{cnt} (level <= {L}): {sz} terms, dl^{res[1]}, multipliers {res[2]} chars; pivot {v} "
              f"unit {unit}; {E.size()[:2]}", flush=True)
        cnt += 1
        if L == 1:
            E.unit_pivots(allow_units=True, verbose=False)
        E.drop_zero()


guided(E, 1, "g", 0)
q = E.poly(QT)
for n, f in E.eqs.items():
    if lev(n) == 1:
        assert divmod(f, q)[1] == 0, n
print(f"after level-1 derived pivots: {E.size()}; every level-1 equation is a multiple of q", flush=True)
root_steps = E.steps
state = (copy.copy(E.eqs), dict(E.nonzero))

# ---- q != 0
E.steps = []
E.nonzero[QT] = (q, "iq")
lev1 = [n for n in E.eqs if lev(n) == 1]
for n in lev1:
    E.eqs[n] = divmod(E.eqs[n], q)[0]
    E.steps.append({"op": "divide", "eq": n, "by_nonzero": [[QT, 1]]})
    k = min(m[E.vars.index("dl")] for m in E.eqs[n].monoms())
    if k:
        E.divide(n, f"dl^{k}")
E.keep(lev1)
cof, r = singular_lift(E, timeout=120)
assert cof is not None and r.values["chk"].strip() == "1"
E.keep([k for k in cof if not k.startswith("nonzero:")])
E.steps.append({"op": "unit", "cofactors": cof})
nz_steps = E.steps
print(f"q != 0: closed, {len(cof)} cofactors, {sum(len(c) for c in cof.values())} chars", flush=True)

# ---- q = 0
E.eqs, E.nonzero = state
E.steps = []
qname = f"[{QT}=0]"
E.eqs[qname] = q
rem = {}
for n, f in list(E.eqs.items()):
    if n == qname:
        continue
    rr = reduce_quadratic(E, f, "w0", q)
    if rr != f:
        rem[n] = rr
        E.eqs[n] = rr
E.steps.append({"op": "reduce", "mod": qname, "remainders": {n: str(f) for n, f in rem.items()}})
for n, f in list(E.eqs.items()):
    if f != 0:
        k = min(m[E.vars.index("dl")] for m in f.monoms())
        if k:
            E.divide(n, f"dl^{k}")
E.drop_zero()
print(f"q = 0: reduced mod q: {E.size()}", flush=True)
branch_names = list(E.eqs)


def res(a, b, var, name, red=True):
    r = E.eqs[a].resultant(E.eqs[b], var)
    E.eqs[name] = r
    E.steps.append({"op": "resultant", "a": a, "b": b, "var": var, "name": name})
    if red:
        rr = reduce_quadratic(E, r, "w0", q)
        if rr != r:
            E.eqs[name] = rr
            E.steps.append({"op": "reduce", "mod": qname, "remainders": {name: str(rr)}})
    f = E.eqs[name]
    k = min(m[E.vars.index("dl")] for m in f.monoms())
    if k:
        E.divide(name, f"dl^{k}")
    return E.eqs[name]


def info(f):
    return {v: d for v, d in zip(E.vars, f.degrees()) if d}


# U: the m-free level-2 equations; omG out with W11[2], x2 out, w0 out with q
res("W11[2]", "R0_Xi[2]", "omG", "Y0")
res("W11[2]", "R3_H04[2]", "omG", "Y3")
res("Y0", "Y3", "x2", "Z03")
U = res(qname, "Z03", "w0", "U", red=False)
# V: m out of R1_W12[2], R2_W21[2], W11[3] (mFFG, then mFGG; mGGG leaves with them), then omG, x2, w0
res("R1_W12[2]", "R2_W21[2]", "mFFG", "G1")
res("R1_W12[2]", "W11[3]", "mFFG", "G2")
H = res("G1", "G2", "mFGG", "H")
assert not any(k.startswith("m") for k in info(H)), info(H)
res("W11[2]", "H", "omG", "K1")
res("Y0", "K1", "x2", "K2")
V = res(qname, "K2", "w0", "V", red=False)
assert set(info(U)) == {"dl"} and set(info(V)) == {"dl"}, (info(U), info(V))
g = U.gcd(V)
E.eqs["Gd"] = g
E.steps.append({"op": "gcd", "eqs": ["U", "V"], "name": "Gd"})
print(f"q = 0: U degree {U.degrees()[E.vars.index('dl')]}, V degree {V.degrees()[E.vars.index('dl')]}, "
      f"gcd {g.factor()}", flush=True)
k = min(m[E.vars.index("dl")] for m in g.monoms())
if k:
    E.divide("Gd", f"dl^{k}")
    g = E.eqs["Gd"]
if g.is_constant():
    E.steps.append({"op": "unit", "cofactors": {"Gd": str(1 / g.leading_coefficient())}})
    z_steps = E.steps
else:
    c, facs = g.factor()
    print("q = 0: split on the factors of the gcd:", facs, flush=True)
    branches = []
    pre = E.steps
    keep_eqs = dict(E.eqs)
    for h, m in facs:
        E.steps = []
        E.eqs = {n: keep_eqs[n] for n in branch_names}
        hn = f"[{h}=0]"
        E.eqs[hn] = h
        E.steps.append({"op": "keep", "eqs": sorted(E.eqs)})
        cof, r = singular_lift(E, timeout=200)
        assert cof is not None and r.values["chk"].strip() == "1", str(h)
        E.steps.append({"op": "unit", "cofactors": cof})
        print(f"  factor {h}: lift {len(cof)} cofactors, {sum(len(x) for x in cof.values())} chars", flush=True)
        branches.append(E.steps)
    z_steps = pre + [{"op": "split", "kind": "factors", "eq": "Gd", "factors": [[str(h), m] for h, m in facs],
                      "branches": branches}]
steps = root_steps + [{"op": "split", "kind": "zero_nonzero", "poly": QT, "inverse": "iq",
                       "zero": z_steps, "nonzero": nz_steps}]
out = Path(ARGS.get("--out", str(Path(__file__).parent / "closing_R1.json")))
out.write_text(json.dumps({"vars_extra": ["iq"], "steps": steps}))
print(f"wrote {out.name}: {out.stat().st_size} bytes; {time.time()-t0:.1f} s")
