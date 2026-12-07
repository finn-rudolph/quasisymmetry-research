"""The 9-row system on a curve chart, hFFFF-free form (no series ansatz for Xi_5).
M155's checker builds the residual coefficient equations of a certificate (steps not run). Each H residual is affine
in hFFFF: res_j = A_j + hFFFF B_j (j = R3..R7). On a 9-row invariant curve, res_j(Xi_5) = A_j + Xi_5 B_j = 0 for all
five (M160 Lemma H''), and conversely; eliminating Xi_5 gives the series equations
    E_j := B_5 * res_j - B_j * res_5 = 0     (j = R3, R4, R6, R7; hFFFF cancels),
kept only at orders k whose convolution uses declared coefficients alone. The 9-row system is: field residuals,
R0..R2, and the E_j. It is a necessary condition, so (1) excludes the chart for the 9-row system.
Usage: probe9e.py CERT TIMEOUT CHAR [pre|greedy|greedy8]   (CHAR 0 or a prime; a prime is screening only)
  pre: alt1_R1's leading pivots; greedy: eliminate, while possible, a variable occurring linearly with a nonzero
  rational coefficient; greedy8: the same on the 8-row system (the certificate's own equations: sanity).)"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path("swarm/M155").resolve()))
import check  # noqa: E402
from qslib import singular  # noqa: E402

path, TIMEOUT, CHAR = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
MODE = sys.argv[4] if len(sys.argv) > 4 else ""
PRE = MODE == "pre"
captured = {}


def fake_run_steps(self, steps, eqs, nonzero, label):
    captured.update(eqs=eqs, nonzero=nonzero, vars=list(self.vars), ctx=self.ctx)


check.Checker.run_steps = fake_run_steps
try:
    check.Checker(path).run()
except Exception as e:
    print("checker stopped after building equations:", type(e).__name__, str(e)[:200])
eqs, nonzero, names, ctx = captured["eqs"], captured["nonzero"], captured["vars"], captured["ctx"]
print("equations:", len(eqs), flush=True)
hidx = names.index("hFFFF")
byrow = {}
for name, f in eqs.items():
    m = re.match(r"^(.*)\[(-?\d+)\]$", name)
    assert m, name
    byrow.setdefault(m.group(1), {})[int(m.group(2))] = f
H = sorted(r for r in byrow if r[:2] in ("R3", "R4", "R5", "R6", "R7"))
dep = sorted(r for r, d in byrow.items() if any(f.derivative(hidx) for f in d.values()))
print("H rows:", H, "rows depending on hFFFF:", dep, flush=True)
assert set(dep) <= set(H) and len(H) == 5
for r in H:
    for f in byrow[r].values():
        assert f.derivative(hidx).derivative(hidx) == 0
R5 = [r for r in H if r.startswith("R5")][0]
rng = {r: (min(d), max(d)) for r, d in byrow.items()}
B = {r: {k: f.derivative(hidx) for k, f in byrow[r].items()} for r in H}
vB = {r: min((k for k, b in B[r].items() if b), default=None) for r in H}
print("declared orders:", {r: rng[r] for r in H}, "lowest hFFFF order:", vB, flush=True)
out = {n: f for n, f in eqs.items() if re.match(r"^(.*)\[", n).group(1) not in H}
for r in H:
    if r == R5:
        continue
    (lj, hj), (l5, h5) = rng[r], rng[R5]
    kmin = min(vB[R5]+lj, vB[r]+l5)
    kmax = min(h5+lj, hj+vB[R5], hj+l5, h5+vB[r])
    for k in range(kmin, kmax+1):
        g = ctx.constant(0)
        for i in range(vB[R5], k-lj+1):
            g += B[R5].get(i, 0)*byrow[r].get(k-i, 0) if B[R5].get(i) and byrow[r].get(k-i) else 0
        for i in range(vB[r], k-l5+1):
            g -= B[r].get(i, 0)*byrow[R5].get(k-i, 0) if B[r].get(i) and byrow[R5].get(k-i) else 0
        assert g.derivative(hidx) == 0
        if g:
            out[f"E_{r}[{k}]"] = g
    print(f"  E_{r}: orders {kmin}..{kmax}", flush=True)

if PRE:
    PLAN = [("Da[1]", "x1"), ("Da[0]", "hF"), ("Da[3]", "x3"), ("Da[2]", "w1"), ("C3[0]", "hFF"),
            ("R0_Xi[0]", "hFFF"), ("C3[1]", "l1"), ("C3[2]", "l2"), ("C3[3]", "w2"),
            ("R1_W12[0]", "mFFF"), ("R1_W12[3]", "w3"), ("R2_W21[3]", "l3")]
    dl = ctx.gens()[names.index("dl")]
    for eqname, var in PLAN:
        f = out.get(eqname)
        i = names.index(var)
        if f is None or f.degrees()[i] != 1:
            print("  skip pivot", eqname, var, flush=True)
            continue
        A = f.derivative(i)
        Ad = A.to_dict()
        if not (len(Ad) == 1 and all(e == 0 or names[j] == "dl" for j, e in enumerate(list(Ad)[0]))):
            print("  skip pivot", eqname, var, flush=True)
            continue
        out.pop(eqname)
        Bm = f-A*ctx.gens()[i]
        new = {}
        for name, g in out.items():
            d = g.degrees()[i]
            if d == 0:
                new[name] = g
                continue
            acc = ctx.constant(0)
            for k in range(d+1):
                ck = ctx.from_dict({tuple(0 if j == i else e for j, e in enumerate(m)): c
                                    for m, c in g.to_dict().items() if m[i] == k})
                if ck:
                    acc += ck*(-Bm)**k*A**(d-k)
            while acc and acc % dl == 0:
                acc = acc//dl
            new[name] = acc
        out = {k: v for k, v in new.items() if v}
if MODE == "greedy8":
    out = dict(eqs)
    print("8-row system (sanity): the certificate's own equations", flush=True)
if MODE.startswith("greedy"):
    inv = set(nonzero) | {v[1] for v in nonzero.values()}
    gens = ctx.gens()
    npiv = 0
    while True:
        best = None
        for name, f in out.items():
            for i, e in enumerate(f.degrees()):
                if e != 1 or names[i] in inv:
                    continue
                A = f.derivative(i)
                if A.is_constant() and A != 0:
                    if best is None or len(f.to_dict()) < best[2]:
                        best = (name, i, len(f.to_dict()))
        if best is None:
            break
        name, i, _ = best
        f = out.pop(name)
        A = f.derivative(i)
        sub = -(f-A*gens[i])/A.leading_coefficient()
        new = {}
        for n2, g in out.items():
            if g.degrees()[i] == 0:
                new[n2] = g
                continue
            vals = list(gens)
            vals[i] = sub
            new[n2] = g.compose(*vals)
        out = {k: v for k, v in new.items() if v}
        npiv += 1
        if any(v.is_constant() for v in out.values()):
            break
    print("greedy linear pivots:", npiv, flush=True)
polys = list(out.values())
used = sorted({names[j] for f in polys for j, e in enumerate(f.degrees()) if e})
print(("8-row" if MODE == "greedy8" else "9-row")+" system:", len(polys), "equations in", used, flush=True)
hyp = "".join(f"I = I + ideal({v[0]}*{v[1]} - 1);\n" for v in nonzero.values())
src = [singular.ring(CHAR, names), singular.ideal(polys, names, char=CHAR) if CHAR else singular.ideal(polys, names),
       hyp, "ideal G = std(I);", singular.emit("is_unit", "(size(G) == 1 && deg(G[1]) == 0)"),
       singular.emit("dimG", "dim(G)")]
res = singular.run("\n".join(src), timeout=TIMEOUT, max_rss_gb=float(__import__("os").environ.get("M160_RSS", "1.8")),
                   cores="8-11")
if not res.ok:
    print("SINGULAR FAILED or stopped:", res.reason, res.error_lines[:3], flush=True)
    sys.exit(2)
nunused = len(names)-len(set(used) | {v[1] for v in nonzero.values()} | set(nonzero))
print(("8 rows (sanity)" if MODE == "greedy8" else "9 rows, E-form")+f", char {CHAR}: unit ideal:", res.values["is_unit"], "dim in the variables that occur:",
      int(res.values["dimG"])-nunused, res.summary(), flush=True)
