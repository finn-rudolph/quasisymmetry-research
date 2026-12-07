#!/usr/bin/env python3
"""row 2 (alt. 3) finite closing: unit pivots (strip_units), then split W0 = 0 / W0 != 0 and the factor splits of the
leading equations (X73's three residues and the branch W0 = +-2 X0), each branch closed by unit pivots and an exact Singular lift of 1.
usage: close_tree.py EQS.json OUT.json [--explore]   (EQS.json from alt3.py finite)"""
import copy
import json
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "closing"))
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
import elim  # noqa: E402
from flint import fmpq  # noqa: E402

t0 = time.time()
d = json.loads(Path(sys.argv[1]).read_text())
tmp = Path(tempfile.mkdtemp()) / "eqs.txt"
tmp.write_text("\n".join(f"{n} :: {f}" for n, f in d["eqs"].items()) + "\n")
elim.BASE = list(d["vars"]) + ["iW0"]
E = elim.Elim(tmp)
E.nonzero = {k: (E.poly(h), iv) for k, (h, iv) in d["nonzero"].items()}
E.default_strip = True
PROT = ("dl", "idl", "X0", "iX0", "iW0")
G = E.G


def branch(E, steps=None):
    B = copy.copy(E)
    B.eqs, B.nonzero, B.steps = dict(E.eqs), dict(E.nonzero), []
    return B


def pivots(B):
    B.drop_zero()
    B.unit_pivots(protected=PROT, allow_units=True, verbose=False)
    B.drop_zero()


def lift(B, tag):
    n, t, used = B.size()
    print(f"{tag}: {n} equations, {t} terms, variables {used}", flush=True)
    if "--explore" in sys.argv:
        for nm, f in sorted(B.eqs.items(), key=lambda kv: len(kv[1]))[:5]:
            print(f"   {nm}: {str(f)[:160]}")
        return [{"op": "open"}]
    def order(n):
        return int(n.rsplit("[", 1)[1].rstrip("]")) if not n.startswith("[") and "[" in n else -99
    cof = None
    for k in (-3, -2, -1, 0, 1, 99):   # the smallest order range whose equations give the unit ideal
        names = [n for n, f in B.eqs.items() if f != 0 and order(n) <= k]
        cof, r = elim.singular_lift(B, names=names, timeout=600)
        if cof is not None:
            print(f"  {tag}: unit ideal from the orders <= {k} ({len(names)} equations)", flush=True)
            break
    if cof is None:
        print(f"  {tag}: lift failed")
        return [{"op": "open"}]
    assert r.values["chk"].strip() == "1"
    B.keep([k for k in cof if not k.startswith("nonzero:")])
    B.steps.append({"op": "unit", "cofactors": cof})
    print(f"  {tag}: lift {len(cof)} cofactors, {sum(len(v) for v in cof.values())} chars", flush=True)
    return B.steps


def strip_by(B, eq, var):
    """divide eq by the largest power of the hypothesis variable var dividing it"""
    f, k = B.eqs[eq], 0
    while f != 0 and divmod(f, G[var])[1] == 0:
        f, k = divmod(f, G[var])[0], k + 1
    if k:
        B.eqs[eq] = f
        B.steps.append({"op": "divide", "eq": eq, "by_nonzero": [[var, k]]})
    return f


def factor_split(B, eq, factors, tag, after):
    """split eq (a constant times the product of the factors) into one branch per factor"""
    f = B.eqs[eq]
    prod = E.ctx.constant(1)
    for h in factors:
        prod = prod * B.poly(h)
    q, r = divmod(f, prod)
    assert r == 0 and q.is_constant() and q != 0, (eq, str(f)[:300])
    brs = []
    for h in factors:
        C = branch(B)
        C.eqs[f"[{h}=0]"] = C.poly(h)
        brs.append(after(C, h, f"{tag}/{h}=0"))
    B.steps.append({"op": "split", "kind": "factors", "eq": eq, "factors": [[h, 1] for h in factors],
                    "branches": brs})
    return B.steps


pivots(E)
# W0 = 0 (zero spin) / W0 != 0
Z = branch(E)
Z.eqs["[W0=0]"] = G["W0"]
Z.pivot("[W0=0]", "W0")
pivots(Z)


def derive_hyp(B, names, h, label):
    """find X0^a W0^b h in (eqs[names]) (no inverse), lift it, record lincomb and divide by the hypotheses"""
    from qslib.singular import run
    gens = [B.eqs[n] for n in names]
    used = elim.sing_vars(B, gens + [h])
    body = f"ring r = 0, ({','.join(used)}), dp;\nideal I = " + ",\n".join(str(f) for f in gens) + ";\n"
    body += f"poly h = {h};\noption(redSB); ideal S = std(I); int A = -1; int Bb = -1; int a; int b;\n"
    body += ("for (a = 0; a <= 6 && A < 0; a++) { for (b = 0; b <= 6; b++) { if (reduce(X0^a*W0^b*h, S) == 0) "
             "{ A = a; Bb = b; break; } } }\n")
    body += "print(\"K:\" + string(A) + \":\" + string(Bb));\n"
    body += ("if (A >= 0) { matrix T = lift(I, X0^A*W0^Bb*h); int i; for (i=1; i<=ncols(I); i++) "
             "{ print(\"C:\" + string(T[i,1])); } }\n")
    r = run(body, timeout=300, max_rss_gb=1.2)
    assert r.ok, (r.reason, r.errors[-300:])
    A, Bb = map(int, [l for l in r.output.splitlines() if l.startswith("K:")][0][2:].split(":"))
    assert A >= 0, "derive_hyp: not in the ideal"
    cs = [l[2:] for l in r.output.splitlines() if l.startswith("C:")]
    terms = [[n, c] for n, c in zip(names, cs) if c.strip() != "0"]
    acc = B.ctx.constant(0)
    for n, c in terms:
        acc = acc + B.eqs[n] * B.poly(c)
    assert acc == h * G["X0"] ** A * G["W0"] ** Bb
    B.eqs[label] = acc
    B.steps.append({"op": "lincomb", "name": label, "terms": terms})
    bn = [[v, k] for v, k in (("X0", A), ("W0", Bb)) if k]
    if bn:
        B.eqs[label] = h
        B.steps.append({"op": "divide", "eq": label, "by_nonzero": bn})
    print(f"  derived {label} = {h} with X0^{A} W0^{Bb}: {sum(len(c) for _, c in terms)} chars", flush=True)


def reduce_all(B, mod, x):
    q = B.eqs[mod]
    rem = {}
    for n, f in list(B.eqs.items()):
        if n == mod or f == 0 or f.degrees()[B.vars.index(x)] < 2:
            continue
        r = elim.reduce_quadratic(B, f, x, q)
        rem[n] = str(r)
        B.eqs[n] = r
    if rem:
        B.steps.append({"op": "reduce", "mod": mod, "remainders": rem})
    print(f"  reduce mod {mod} in {x}: {len(rem)} equations", flush=True)


def close_leaf(C, h, tag):
    if C.poly(h).degrees()[C.vars.index("W0")] == 1 and len(C.poly(h).derivative("W0")) == 1:
        C.pivot(f"[{h}=0]", "W0")
    pivots(C)
    if h.startswith("16*W0^2"):   # the spinning end: X0^2 = -3711/57904, then normal forms mod the two quadratics
        names = [n for n, f in C.eqs.items() if f != 0 and
                 all(dg == 0 or v in ("X0", "W0") for v, dg in zip(C.vars, f.degrees()))]
        derive_hyp(C, names, C.poly("57904*X0^2 + 3711"), "Tspin")
        reduce_all(C, f"[{h}=0]", "W0")
        reduce_all(C, "Tspin", "X0")
        C.nonzero["W0"] = (G["W0"], "iW0")
        pivots(C)
    out = lift(C, tag)                # C.steps with the closing unit appended, or [open]
    return out if out is C.steps else C.steps + out


f0 = Z.eqs["R2_W21[-3]"]
print("W0=0: R2_W21[-3] =", f0)
zero_steps = factor_split(Z, "R2_W21[-3]", ["9*X0^2 + 1", "583*X0^2 - 5"], "W0=0", close_leaf)
N = branch(E)
N.nonzero["W0"] = (G["W0"], "iW0")
w = strip_by(N, "W11[-3]", "W0")
print("W0!=0: W11[-3]/W0^k =", w)
nz_steps = factor_split(N, "W11[-3]", ["W0 - 2*X0", "W0 + 2*X0", "16*W0^2 - 64*X0^2 + 29"], "W0!=0", close_leaf)
steps = E.steps + [{"op": "split", "kind": "zero_nonzero", "poly": "W0", "inverse": "iW0", "zero": zero_steps,
                    "nonzero": nz_steps}]
out = Path(sys.argv[2])
out.write_text(json.dumps({"vars_extra": ["iW0"], "steps": steps}))
print(f"wrote {out}: {out.stat().st_size} bytes; {time.time()-t0:.1f} s")
