#!/usr/bin/env python3
"""closing for the square-root-spin finite systems (integral exponents in q = t^(1/2)), with the fork's eliminator
(gen/closing/elim.py): unit pivots in Markowitz order, then an exact Singular lift of 1 over Q.
With --pm: first W11[-1] / W0^3 = -(W0^2 - 1)/96 and a split into W0 = 1, W0 = -1 (pivot W0 in each branch).
usage: sqrt_close.py EQS.json OUT.json [--pm] [--explore]   (EQS.json from alt1.py sqrt_finite)"""
import copy
import json
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "closing"))
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
import elim  # noqa: E402

t0 = time.time()
d = json.loads(Path(sys.argv[1]).read_text())
tmp = Path(tempfile.mkdtemp()) / "eqs.txt"
tmp.write_text("\n".join(f"{n} :: {f}" for n, f in d["eqs"].items()) + "\n")
elim.BASE = list(d["vars"])
E = elim.Elim(tmp)
E.nonzero = {k: (E.poly(h), iv) for k, (h, iv) in d["nonzero"].items()}
E.default_strip = True        # pivots strip monomials in unit variables (M152's strip_units)
PROT = tuple({"dl", "idl"} | {iv for _, iv in d["nonzero"].values()} | set(d["nonzero"]))


def close(E, tag):
    E.drop_zero()
    E.unit_pivots(protected=PROT, allow_units=True, verbose=False)
    E.drop_zero()
    n, t, used = E.size()
    print(f"{tag}: after {sum(1 for s in E.steps if s['op'] == 'pivot')} pivots: {n} equations, {t} terms, "
          f"variables {used}", flush=True)
    for nm, f in sorted(E.eqs.items(), key=lambda kv: len(kv[1]))[:6]:
        print(f"  {nm}: {len(f)} terms, vars {[v for v, dg in zip(E.vars, f.degrees()) if dg]}: {str(f)[:140]}")
    if "--explore" in sys.argv:
        return None
    cof, r = elim.singular_lift(E, timeout=900)
    if cof is None:
        sys.exit(3)
    assert r.values["chk"].strip() == "1"
    E.keep([k for k in cof if not k.startswith("nonzero:")])
    E.steps.append({"op": "unit", "cofactors": cof})
    print(f"  {tag}: lift {len(cof)} cofactors, {sum(len(v) for v in cof.values())} chars", flush=True)
    return E.steps


if "--pm" in sys.argv:
    W0 = E.G["W0"]
    E.unit_pivots(protected=PROT, allow_units=True, verbose=False)
    E.drop_zero()
    f = E.eqs["W11[-1]"]
    k = 0
    while divmod(f, W0)[1] == 0 and f != 0:
        f, k = divmod(f, W0)[0], k + 1
    if k:
        E.eqs["W11[-1]"] = f
        E.steps.append({"op": "divide", "eq": "W11[-1]", "by_nonzero": [["W0", k]]})
    c = f.leading_coefficient()
    assert f * (1 / c) == W0 ** 2 - 1, f
    print("pre-split:", len(E.steps), "steps; W11[-1] =", f)
    branches = []
    for txt, val in (("W0 - 1", 1), ("W0 + 1", -1)):
        B = copy.copy(E)
        B.eqs, B.nonzero, B.steps = dict(E.eqs), dict(E.nonzero), []
        nm = f"[{txt}=0]"
        B.eqs[nm] = W0 - val
        B.pivot(nm, "W0")
        branches.append(close(B, txt))
    steps = E.steps + [{"op": "split", "kind": "factors", "eq": "W11[-1]", "factors": [["W0 - 1", 1], ["W0 + 1", 1]],
                        "branches": branches}]
else:
    steps = close(E, "all")
if "--explore" not in sys.argv:
    out = Path(sys.argv[2])
    out.write_text(json.dumps({"vars_extra": [], "steps": steps}))
    print(f"wrote {out}: {out.stat().st_size} bytes; {time.time()-t0:.1f} s")
