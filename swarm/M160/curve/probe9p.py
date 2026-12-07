"""(probe9p: third argument = characteristic, 0 or a prime; mod p is screening only.)
Do the curve-leaf finite closings need Xi_5 constant? Take an M155/M152 certificate, let M155's own checker build
its residual coefficient equations (the steps are not run), then decide with Singular whether
  (8) the equations + nonzero hypotheses generate (1)   [sanity: the certificate's claim], and
  (9) the same with hFFFF replaced by a series phi = hFFFF + phi1 p + phi2 p^2 + ...: on a 9-row invariant curve the
      eight rows hold with hFFFF replaced by the function Xi_5 (M160 Lemma H''), so this is the 9-row system.
The rows are affine in hFFFF; the correction to residual R[k] is sum_i phi_i * dR[k-i]/dhFFFF. Usage: probe9.py CERT"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path("swarm/M155").resolve()))
import check  # noqa: E402
from qslib import singular  # noqa: E402

CHAR = int(sys.argv[3]) if len(sys.argv) > 3 else 0
captured = {}


def fake_run_steps(self, steps, eqs, nonzero, label):
    captured.update(eqs=eqs, nonzero=nonzero, vars=list(self.vars), ctx=self.ctx)


check.Checker.run_steps = fake_run_steps
path = sys.argv[1]
try:
    check.Checker(path).run()
except Exception as e:  # the stats check after run_steps may complain; we only need the equations
    print("checker stopped after building equations:", type(e).__name__, str(e)[:200])
eqs, nonzero, names, ctx = captured["eqs"], captured["nonzero"], captured["vars"], captured["ctx"]
print("equations:", len(eqs), "names e.g.", list(eqs)[:8], flush=True)
print("nonzero:", {k: str(v[1]) for k, v in nonzero.items()}, flush=True)
hidx = names.index("hFFFF")
maxk = 0
byrow = {}
for name, f in eqs.items():
    m = re.match(r"^(.*)\[(-?\d+)\]$", name)
    if not m:
        continue
    byrow.setdefault(m.group(1), {})[int(m.group(2))] = f
    maxk = max(maxk, int(m.group(2)))
phis = [f"phi{i}" for i in range(1, maxk+8)]
names9 = names+phis
from flint import fmpq_mpoly_ctx  # noqa: E402
ctx9 = fmpq_mpoly_ctx.get(tuple(names9), "degrevlex")
gens9 = dict(zip(names9, ctx9.gens()))


def lift(f):
    return ctx9.from_dict({tuple(e)+(0,)*len(phis): c for e, c in f.to_dict().items()})


eq8 = [f for f in eqs.values()]
eq9 = []
touched = set()
for name, f in eqs.items():
    m = re.match(r"^(.*)\[(-?\d+)\]$", name)
    g = lift(f)
    if m:
        row, k = m.group(1), int(m.group(2))
        for k2, f2 in byrow[row].items():
            i = k-k2
            if i >= 1:
                s = f2.derivative(hidx)
                if s:
                    assert s.derivative(hidx) == 0
                    g += gens9[f"phi{i}"]*lift(s)
                    touched.add(row)
    eq9.append(g)
print("rows with an hFFFF correction:", sorted(touched), flush=True)


def unit_test(polys, vnames, label, extra):
    src = [singular.ring(CHAR, vnames), singular.ideal(polys, vnames, char=CHAR) if CHAR else singular.ideal(polys, vnames), extra, "ideal G = std(I);",
           singular.emit("is_unit", "(size(G) == 1 && deg(G[1]) == 0)"), singular.emit("dimG", "dim(G)"),
           singular.emit("G", "string(G)")]
    res = singular.run("\n".join(src), timeout=int(sys.argv[2]) if len(sys.argv) > 2 else 600, max_rss_gb=float(__import__("os").environ.get("M160_RSS", "1.8")),
                       cores="8-11")
    if not res.ok:
        print(label, "SINGULAR FAILED or stopped:", res.reason, res.error_lines[:3], flush=True)
        return None
    used = {vnames[j] for f in polys for j, e in enumerate(f.degrees()) if e} | {"idl"}
    print(label, "unit ideal:", res.values["is_unit"], "dim", res.values["dimG"],
          "(dim in the", len(used), "variables that occur:", int(res.values["dimG"])-(len(vnames)-len(used)), ")",
          res.summary(), flush=True)
    if res.values["is_unit"] != "1":
        print("  standard basis:", res.values["G"][:3000], flush=True)
    return res.values["is_unit"]


def pivot_all(eqs, ctx, plan):
    """The certificate's own linear pivots: eq = A var + B with A a nonzero rational times a power of dl."""
    names = ctx.names()
    eqs = dict(eqs)
    dl = ctx.gens()[names.index("dl")]
    for eqname, var in plan:
        f = eqs.get(eqname)
        i = names.index(var)
        if f is None or f.degrees()[i] != 1:
            print("  skip pivot", eqname, var, "(absent or not linear)", flush=True)
            continue
        A = f.derivative(i)
        Ad = A.to_dict()
        if not (len(Ad) == 1 and all(e == 0 or names[j] == "dl" for j, e in enumerate(list(Ad)[0]))):
            print("  skip pivot", eqname, var, "(coefficient not a constant times a power of dl)", flush=True)
            continue
        eqs.pop(eqname)
        B = f - A*ctx.gens()[i]
        new = {}
        for name, g in eqs.items():
            d = g.degrees()[i]
            if d == 0:
                new[name] = g
                continue
            out = ctx.constant(0)
            for k in range(d+1):
                # coefficient of var^k
                ck = ctx.from_dict({tuple(0 if j == i else e for j, e in enumerate(m)): c
                                    for m, c in g.to_dict().items() if m[i] == k})
                if ck:
                    out += ck*(-B)**k*A**(d-k)
            while out and out % dl == 0:
                out = out // dl
            new[name] = out
        eqs = {k: v for k, v in new.items() if v}
    return eqs


PLAN = [("Da[1]", "x1"), ("Da[0]", "hF"), ("Da[3]", "x3"), ("Da[2]", "w1"), ("C3[0]", "hFF"),
        ("R3_H04[0]", "hFFFF"), ("R0_Xi[0]", "hFFF"), ("C3[1]", "l1"), ("C3[2]", "l2"), ("C3[3]", "w2"),
        ("R1_W12[0]", "mFFF"), ("R1_W12[3]", "w3"), ("R2_W21[3]", "l3")]
if "alt1_R1" not in path and "alt1_R2_finite" not in path and "alt1_R2_N" not in path:
    PLAN = []   # other certificates: no pre-pivoting (the plan is read from alt1_R1_finite only)
eqs9 = {}
for (name, f), g in zip(eqs.items(), eq9):
    eqs9[name] = g
kmax = max(int(re.match(r"^.*\[(-?\d+)\]$", n).group(1)) for n in eqs9 if n.startswith("R5_H22["))
plan9 = [(f"R5_H22[{k}]", f"phi{k}") for k in range(1, kmax+1)]+PLAN
red8 = pivot_all(eqs, ctx, PLAN)
red9 = pivot_all(eqs9, ctx9, plan9)
used8 = sorted({names[j] for f in red8.values() for j, e in enumerate(f.degrees()) if e})
used9 = sorted({names9[j] for f in red9.values() for j, e in enumerate(f.degrees()) if e})
print("after pivots: 8 rows:", len(red8), "equations in", used8, flush=True)
print("after pivots: 9 rows:", len(red9), "equations in", used9, flush=True)
hyp = "I = I + ideal(dl*idl - 1);\n"
if CHAR != 0 and not __import__("os").environ.get("M160_ONLY9"):   # over Q only the 9-row test (time)
    unit_test(list(red8.values()), names, "8 rows (certificate's system, pre-pivoted):", hyp)
unit_test(list(red9.values()), names9, "9 rows (hFFFF -> series, pre-pivoted):", hyp)
