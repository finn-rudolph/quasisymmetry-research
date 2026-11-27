# Last updated 2026-11-27 12:27 by X49
"""Exact quotient of the highest raw block at the (h,s) corner."""
from itertools import combinations
from qslib import msolve, singular

from raw49 import NORMAL, load_raw, specialize, P
from symbol49 import pivot_block


def highest(ctx, g, rows):
    h,s = g["h"],g["s"]
    v0,v1,v6 = (g[f"k8v{i}"] for i in (0,1,6))
    beta = rows[56].derivative("k8v6")/280
    print("beta", beta, flush=True)
    out = []
    floor = {"k8v0":0,"k8v1":0,"k8v6":0}
    for i,r in enumerate(rows):
        lower = r.subs(floor)
        a = r.derivative("k8v0")/s
        b = r.derivative("k8v6")
        assert r == lower+a*(s*v0-(2*h+s)*v1)+b*v6
        d = (b-a*beta)/h
        if a or d:
            print("highest row",i,"Y coefficient",a,"T coefficient",d,flush=True)
        out.append(lower+a*v0+d*v6)
    return out


def geometry(ctx, g, rows):
    pnormal = [n for n in NORMAL if n != "k8v6"]+["k8v0","k8v6"]
    zero = ctx.constant(0)
    graph0 = {n:zero for n in ["s","h"]+pnormal} | {"k3v0":-g["g1"]/12}
    graph = graph0 | {"h":g["h"],"k3v0":-g["g1"]/12-g["h"]**3/3}
    err = [i for i,r in enumerate(rows) if specialize(g,r,**graph)]
    print("Explicit graph residual support",err,flush=True)
    assert not err
    F = [r.subs({"h":0,"s":0}) for r in rows]
    names = [n for n in g if n not in {"s","h","k8v1"}]+["ig"]
    L = ["12*k3v0+g1"]+[n for n in pnormal if n!="k3v0"]
    L.append("ig*g1-1")
    sc = [singular.ring(P,names),singular.ideal(F,char=P),
          "ideal J=I,ig*g1-1; option(redSB); ideal B=std(J);",
          f"ideal L={','.join(L)}; ideal H=std(L);",
          singular.emit("equalsSheet","size(reduce(L,B))+size(reduce(J,H))"),
          singular.emit("dim","dim(B)"),singular.emit("basis","string(B)")]
    ans = singular.run("\n".join(sc),timeout=45,max_rss_gb=2.5,cores="4-7")
    print("Highest quotient face", ans.summary(), ans.values if ans.ok else ans.reason, flush=True)
    if not ans.ok:
        raise SystemExit(3)
    assert ans.values["equalsSheet"]=="0"
    jnames = ["s"]+pnormal
    J = [[specialize(g,r.derivative(n),**graph0) for n in jnames] for r in rows]
    live, reduced, pivots = pivot_block(J,jnames,g)
    print("Unit quotient pivots",pivots,"remaining",live,flush=True)
    assert len(live) <= 2
    if len(live)==1:
        generators = [r[0] for r in reduced if r[0]]
    elif len(live)==2:
        generators = [f for a,b in combinations(reduced,2) if (f:=a[0]*b[1]-a[1]*b[0])]
    else:
        generators = [ctx.constant(1)]
    names = ["g1","k4v0","k5v0","k6v0","k7v0","ig"]
    sc = [singular.ring(P,names),singular.ideal(generators,char=P),
          "ideal J=I,ig*g1-1; ideal B=std(J);",
          singular.emit("dim","dim(B)"),singular.emit("basis","string(B)")]
    ans = singular.run("\n".join(sc),timeout=45,max_rss_gb=2.5,cores="4-7")
    print("Highest quotient Jacobian",ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
    if not ans.ok or ans.values["basis"]!="1":
        raise SystemExit(3)
    ix=[list(g).index(n) for n in names[:-1]]
    polys=[{tuple(m[k] for k in ix)+(0,):int(c.p)*pow(int(c.q),-1,P)%P
             for m,c in f.terms()} for f in generators]
    polys.append({(1,0,0,0,0,1):1,(0,)*6:-1})
    fn="swarm/X49/scratch/highest-rank.ms"
    info=msolve.write_input(fn,polys,P,names,keep_unused=True)
    check=msolve.run_msolve(fn,mode="g2",linalg=2,threads=4,timeout=30,max_rss_gb=2.4)
    print("Highest quotient rank F4 control",info.sha256,check.summary(),flush=True)
    if not check.answer.ok or not check.answer.is_unit:
        raise SystemExit(3)
    if not ans.ok:
        raise SystemExit(3)


if __name__ == "__main__":
    C,G,F = load_raw()
    geometry(C,G,highest(C,G,F))
