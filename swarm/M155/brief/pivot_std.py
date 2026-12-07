"""Unit pivots (a variable occurring only linearly, with a nonzero rational coefficient, in one equation) over Q,
then Singular std of what is left (M155 brief writer, first test).  Usage: pivot_std.py EQS.txt [modp] [timeout_s]
The pivots are exact substitutions (the format's `pivot` step); the remaining system is decided by std."""
import re
import sys
import time
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq
from qslib.singular import run, emit

lines = [l for l in Path(sys.argv[1]).read_text().splitlines() if "::" in l]
src = [l.split("::", 1)[1].strip() for l in lines]
names = sorted(set(re.findall(r"[A-Za-z][A-Za-z0-9]*", " ".join(src))))
ctx = fmpq_mpoly_ctx.get(tuple(names + ["dli"]), "degrevlex")
G = dict(zip(names + ["dli"], ctx.gens()))
G["Q"] = fmpq
eqs = [eval(re.sub(r"(\d+)/(\d+)", r"Q(\1,\2)", s).replace("^", "**"), {}, G) for s in src]
eqs = [e for e in eqs if e != 0]
eqs.append(G["dl"] * G["dli"] - 1)
protected = {"dl", "dli"}
t0 = time.time()
npiv = 0
while True:
    best = None
    occ = [0] * len(ctx.names())
    for f in eqs:
        for j, dg in enumerate(f.degrees()):
            if dg:
                occ[j] += 1
    for i, f in enumerate(eqs):
        degs = f.degrees()
        for j, v in enumerate(ctx.names()):
            if v in protected or degs[j] != 1:
                continue
            # coefficient of v must be a rational constant
            c = None
            ok = True
            for mon, co in f.terms():
                if mon[j] == 1:
                    if any(m for k, m in enumerate(mon) if k != j) or c is not None:
                        ok = False
                        break
                    c = co
            if ok and c is not None:
                size = (len(f) - 1) * (occ[j] - 1)  # Markowitz cost
                if best is None or size < best[0]:
                    best = (size, i, j, c)
    if best is None:
        break
    _, i, j, c = best
    f = eqs.pop(i)
    x = ctx.gens()[j]
    rest = f - c * x
    img = -rest / c
    args = [img if k == j else g for k, g in enumerate(ctx.gens())]
    eqs = [e.compose(*args) for e in eqs]
    eqs = [e for e in eqs if e != 0]
    npiv += 1
print(f"{npiv} unit pivots in {time.time()-t0:.1f} s; {len(eqs)} equations left, "
      f"{sum(len(e) for e in eqs)} terms", flush=True)
left = sorted({v for e in eqs for v, d in zip(ctx.names(), e.degrees()) if d})
print("variables left:", left, flush=True)
char = "32003" if "modp" in sys.argv else "0"
tmo = int(sys.argv[-1]) if sys.argv[-1].isdigit() else 600
script = f"""
ring r = {char}, ({",".join(left)}), dp;
ideal I = {",".join(str(e).replace("**", "^") for e in eqs)};
option(redSB);
ideal S = std(I);
{emit("size", "size(S)")}
{emit("dim", "dim(S)")}
string head = string(S[1]);
{emit("first", "head")}
"""
r = run(script, timeout=tmo, max_rss_gb=2.5)
print(f"char {char}: ok {r.ok} ({r.reason}), {r.seconds:.1f} s, peak rss {r.peak_rss_kb} kB")
if r.ok:
    for k, v in r.values.items():
        print(f"== {k}: {v[:300]}")
else:
    print(r.errors[-800:])
    sys.exit(3)
