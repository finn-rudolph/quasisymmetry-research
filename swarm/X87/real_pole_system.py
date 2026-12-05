"""Three necessary systems for real profiles, including nonreal initial slope."""
import argparse
import json
from flint import fmpq_mpoly
from qslib import msolve
from full_scalar import CTX
from natural_scalars import convert,rows as natural_rows
from pole_paths import SCRATCH
from pole_system import square_slope
from slope_scalars import rows as special_rows


def make(chart,depth):
    if chart=="zero":
        ps=special_rows(0,depth,True,"sym0_7")
    elif chart=="nonzero":
        data=json.loads((SCRATCH/"symnonzeroscalar.json").read_text())
        ps={s:convert(square_slope(fmpq_mpoly(v,CTX))) for s,v in data["rows"].items()
            if int(s.split("_h")[1])<=depth}
    elif chart=="degenerate":
        ps=natural_rows(depth,True)
        ctx=next(iter(ps.values())).context()
        images=[ctx.constant(0) if s in ("d","p","i") else w for s,w in zip(ctx.names(),ctx.gens())]
        ps={s:q for s,p in ps.items() if (q:=p.compose(*images))}
    else:raise ValueError(chart)
    ctx=next(iter(ps.values())).context()
    g=dict(zip(ctx.names(),ctx.gens()))
    guards=[g["N"]] if chart=="zero" else [g["N"],g["A"]]
    if chart=="degenerate":guards.append(g["A"]-1)
    return ps,guards


def write(chart,depth,path,prime,weight):
    ps,guards=make(chart,depth)
    for nm,p in ps.items():
        print(nm,len(p),p.total_degree(),flush=True)
        if len(p)<=9:print("  ",p,flush=True)
    guard=guards[0]
    for g in guards[1:]:guard*=g
    info=msolve.write_input(path,list(ps.values()),prime,variables=list(guard.context().names()),guards=[guard],guard_weight=weight)
    assert msolve.lint_file(path).ok
    print("input",info.variables,info.n_polys,info.sha256,flush=True)


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("chart",choices=["zero","nonzero","degenerate"]);a.add_argument("depth",type=int,choices=[4,5])
    a.add_argument("--prime",type=int,default=0);a.add_argument("--weight",type=int,default=1)
    a.add_argument("--file",required=True);o=a.parse_args()
    write(o.chart,o.depth,o.file,o.prime,o.weight)
