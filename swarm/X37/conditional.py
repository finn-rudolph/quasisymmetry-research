# Last updated 2026-11-18 22:35 by X37
"""Exact second-chart generator on g=-8h, r2=0 and, optionally, r3=0."""
import argparse
import math
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx, Ordering
from generate import HERE, RUNS, System
from qexp import QEng, load


def system_on_diagonal(nr3_zero=True, level=10):
    src = HERE.parent / "M31" / "runs" / f"iia_L{level}.json"
    if not src.exists():
        src = RUNS / f"iia_L{level}.raw.json"
        if not src.exists():
            engine = QEng(level,"sym","sym","0",verbose=False)
            for st in range(5,level+1):
                engine.solve_stage(st)
            engine.dump(src)
    ctx, names, orig, meta = load(src)
    assert meta["L"] == level and max(st for st,_,_ in orig)==level
    gen = dict(zip(names, ctx.gens()))
    amp = gen["s1v"]   # the physical b1; all other odd coefficients are divided by b1
    images = list(ctx.gens())
    for i, name in enumerate(names):
        if name == "g0":
            images[i] = -8*gen["h0"]
        if name.startswith("n"):
            images[i] = ctx.constant(0) if name == "nr2" or (nr3_zero and name == "nr3") else amp*gen[name]
        if name.startswith("s") and name.endswith("v"):
            j = int(name[1:-1])
            b = amp if j == 1 else amp*gen[name]
            images[i] = b - fmpq(j+1,2)*amp*gen[f"ni{j+1}"]
    s = System(ctx, names, ["h0","s1v"], 0)
    active = []
    for st in range(5,level+1):
        incoming = [(q,lab,f.compose(*images)) for q,lab,f in orig if q==st]
        for idx,num,den in s.pivots:
            incoming = [(q,lab,s.replace(f,idx,num,den)) for q,lab,f in incoming if f]
        active += [(q,lab,s.strip(f)) for q,lab,f in incoming if f]
        j = st-4
        active = s.eliminate(active,f"ni{j+1}",f"D[{j-1},0,1]")
        if st>=7:
            a = st-5
            active = s.eliminate(active,f"a{a}v",f"T[{a},1,0]")
    active = s.extra_pivots(s.clean(active), {"h0","g0","s1v"})
    used = [n for i,n in enumerate(names) if n in ("h0","s1v") or any(f.degrees()[i] for _,_,f in active)]
    small = fmpq_mpoly_ctx.get(used,Ordering.degrevlex)
    return used, [(st,lab,f.project_to_context(small)) for st,lab,f in active]


def integer_string(f):
    den = math.lcm(*(int(c.q) for c in f.coeffs()))
    return str(f*den).replace(" ", "")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--free-nr3", action="store_true")
    parser.add_argument("--level", type=int, default=10, choices=[8,9,10])
    parser.add_argument("--prefix", required=True)
    a = parser.parse_args()
    used, rows = system_on_diagonal(not a.free_nr3,a.level)
    print("Q chart variables", used, "row count", len(rows), flush=True)
    polys = []
    for st,lab,f in rows:
        print(st,lab,len(f),f.total_degree(),str(f) if len(f)<=4 else "",flush=True)
        polys.append(integer_string(f))
    path = RUNS / (a.prefix+".sing")
    header = "ring r=0,("+",".join(used+["tt"])+"),dp;\n"
    body = "ideal I=" + ",\n".join(polys+["h0*s1v*tt-1"]) + ";\n"
    path.write_text(header + body + 'ideal G=std(I); if(size(G)==1 && G[1]==1){print("X37_UNIT");} else {print("X37_OTHER");} quit;\n')
