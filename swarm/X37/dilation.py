# Last updated 2026-11-18 21:38 by X37
"""Regauge the g0=-8h0 chart to h=1 using t=k'=1/h0, g'=-8t."""
import json
import re
import sys
from pathlib import Path

from flint import Ordering, nmod_mpoly_ctx
from qslib.msolve import parse_input, write_input

src, dst = map(Path, sys.argv[1:3])
metadata = json.loads(Path(str(src)+".meta.json").read_text())
assert metadata["line"] == "diag" and metadata["form"] == "chart" and metadata["variant"] == "rab"
d = parse_input(src.read_text())
assert d.report.ok and d.variables[0] == "h0" and d.variables[-1] == "tt"
names = ["k0"] + list(d.variables[1:-1])
ctx = nmod_mpoly_ctx.get(names, d.char, Ordering.degrevlex)
weight = [1]
for name in names[1:]:
    number = int(re.search(r"\d+", name)[0])
    weight.append(number + (1 if name.startswith("s") else 0))
rows = []
for dictionary in d.polys[:-1]:
    powers = {mon:sum(e*w for e,w in zip(mon,weight)) for mon in dictionary}
    top = max(powers.values())
    moved = {}
    for mon, coefficient in dictionary.items():
        assert mon[-1] == 0
        new = (top-powers[mon],) + mon[1:-1]
        assert new not in moved
        moved[new] = coefficient
    rows.append(ctx.from_dict(moved))
gen = dict(zip(names,ctx.gens()))
guard = gen["k0"]*gen["nr2"]
info = write_input(dst, rows, d.char, names, target=guard, target_name="tt", aux_last=True)
meta = dict(line="diag",level=metadata["level"],prime=d.char,form="chart",variant="dilation",
            variables=info.variables,polynomial_count=len(rows),bytes=info.nbytes,
            guard=str(guard),sha256=info.sha256,max_terms=max(map(len,rows)),
            max_degree=max(int(f.total_degree()) for f in rows))
Path(str(dst)+".meta.json").write_text(json.dumps(meta,indent=1)+"\n")
print(json.dumps(meta))
