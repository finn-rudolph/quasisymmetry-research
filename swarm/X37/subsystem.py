# Last updated 2026-11-18 22:00 by X37
"""Test a necessary subsystem: omit equations containing the last real jet."""
import json
import sys
from pathlib import Path

from flint import Ordering, nmod_mpoly_ctx
from qslib.msolve import parse_input, write_input
from generate import System

src, dst = map(Path,sys.argv[1:3])
meta = json.loads(Path(str(src)+".meta.json").read_text())
assert meta["line"]=="g6" and meta["form"]=="ratio_h"
d = parse_input(src.read_text())
assert d.report.ok
p = d.char
base = nmod_mpoly_ctx.get(d.variables,p,Ordering.degrevlex)
names = [n for n in d.variables if n not in ("nr7","tt")]
ctx = nmod_mpoly_ctx.get(names,p,Ordering.degrevlex)
system = System(ctx,names,["h0","nr2"],p)
dropped = []
rows = []
for (st,label,_,_),terms in zip(meta["rows"],d.polys[:-1],strict=True):
    f = base.from_dict(terms)
    if f.degrees()[d.variables.index("nr7")] > 0:
        dropped.append(label)
    else:
        rows.append((st,label,f.project_to_context(ctx)))
kept = []
for st,label,f in sorted(rows,key=lambda row:(row[0],row[2].total_degree(),len(row[2]),row[1])):
    while f:
        old = f
        for _,_,q in kept:
            _, f = divmod(f,q)
        f = system.strip(f)
        if f == old:
            break
    if f:
        kept.append((st,label,f))
g = dict(zip(names,ctx.gens()))
written = write_input(dst,[f for _,_,f in kept],p,names,target=g["h0"]*g["nr2"],target_name="tt",aux_last=True)
metrics = dict(line="g6",form="ratio_h subsystem",variant="rab",variables=written.variables,
               polynomial_count=len(kept),max_terms=max(len(f) for _,_,f in kept),
               max_degree=max(int(f.total_degree()) for _,_,f in kept),sha256=written.sha256,
               dropped=dropped,rows=[(st,label,len(f),int(f.total_degree())) for st,label,f in kept])
Path(str(dst)+".meta.json").write_text(json.dumps(metrics,indent=1)+"\n")
print("Discarded rows",dropped,"remaining",metrics["rows"])
