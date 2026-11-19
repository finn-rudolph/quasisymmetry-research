# Last updated 2026-11-18 22:50 by X37
"""Test a necessary subsystem: omit equations containing the last real jet."""
import argparse
import json
import time
from pathlib import Path

from flint import Ordering, nmod_mpoly_ctx
from qslib.msolve import parse_input, write_input
from generate import System

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("src", type=Path)
parser.add_argument("dst", type=Path)
parser.add_argument("--raw", action="store_true", help="skip multivariate remainder reduction")
options = parser.parse_args()
src, dst = options.src, options.dst
started = time.monotonic()
meta = json.loads(Path(str(src)+".meta.json").read_text())
assert meta["line"] in ("g6", "plane", "diag", "point") and meta["form"] in ("ratio_h", "ratio")
last_jet = f'nr{meta["level"]-3}'
d = parse_input(src.read_text())
assert d.report.ok
p = d.char
base = nmod_mpoly_ctx.get(d.variables,p,Ordering.degrevlex)
names = [n for n in d.variables if n not in (last_jet,"tt")]
ctx = nmod_mpoly_ctx.get(names,p,Ordering.degrevlex)
inverse = d.variables.index("tt")
last = d.variables.index(last_jet)
guard_row = base.from_dict(d.polys[-1])
assert guard_row.degrees()[inverse] == 1 and guard_row.degrees()[last] == 0
assert guard_row.subs({inverse:0}) == base.constant(p-1)
guard = guard_row.derivative(inverse).project_to_context(ctx)
assert len(guard) == 1
system = System(ctx,names,[n for n,e in zip(names,guard.degrees()) if e],p)
dropped = []
rows = []
for (st,label,_,_),terms in zip(meta["rows"],d.polys[:-1],strict=True):
    f = base.from_dict(terms)
    if f.degrees()[last] > 0:
        dropped.append(label)
    else:
        rows.append((st,label,f.project_to_context(ctx)))
kept = []
print("Discarded",dropped,"raw rows left",len(rows),flush=True)
for st,label,f in sorted(rows,key=lambda row:(row[0],row[2].total_degree(),len(row[2]),row[1])):
    while f and not options.raw:
        old = f
        for _,_,q in kept:
            _, f = divmod(f,q)
        f = system.strip(f)
        if f == old:
            break
    if f:
        kept.append((st,label,f))
        print("retained",label,"terms",len(f),"seconds",round(time.monotonic()-started,2),flush=True)
written = write_input(dst,[f for _,_,f in kept],p,names,target=guard,target_name="tt",aux_last=True)
metrics = dict(line=meta["line"],level=meta["level"],prime=p,form=meta["form"]+" subsystem",variant="rab",variables=written.variables,
               polynomial_count=len(kept),max_terms=max(len(f) for _,_,f in kept),
               max_degree=max(int(f.total_degree()) for _,_,f in kept),sha256=written.sha256,
               guard=str(guard),dropped=dropped,remainder_reduction=not options.raw,
               rows=[(st,label,len(f),int(f.total_degree())) for st,label,f in kept])
Path(str(dst)+".meta.json").write_text(json.dumps(metrics,indent=1)+"\n")
print("Discarded rows",dropped,"remaining",metrics["rows"])
