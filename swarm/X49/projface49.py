# Last updated 2026-11-27 14:44 by X49
"""Exact face and derivative tests for the saturated high-level projections."""
from itertools import combinations
import argparse
from flint import fmpq
from qslib import singular
from raw49 import load_raw,j48,NORMAL,P
from lower49 import level
from scaled49 import load_partial
from symbol49 import pivot_block


def check(C,G,F,lev,vertical=False):
    names=list(G)
    face=[f.subs({"h":0,"s":0}) for f in F]
    low=[n for n in NORMAL if level(n)<lev]
    ln={"k3v0":-G["g1"]/12} | {n:C.constant(0) for n in low if n!="k3v0"}
    pts=[ln.get(n,g) for n,g in G.items()]
    errs=[f.compose(*pts) for f in face]
    print("exact zero-base residual",[(i,len(e)) for i,e in enumerate(errs) if e],flush=True)
    bd=list(dict.fromkeys([n for n in names if 0<level(n)<lev]+["g1"]))
    bd=[n for n in j48.active(face,names) if n not in bd]+bd+["ig"]
    S=singular.ring(P,bd)
    J=[S,singular.ideal(face,char=P),
       "ideal J=I,ig*g1-1;option(redSB);ideal B=std(J);",
       singular.emit("dim","dim(B)"),singular.emit("size","size(B)")]
    for j,z in enumerate(("k3v3","8*k3v3-1")):
        J += [f"ideal C{j}=std(J,{z});", singular.emit(f"dim{j}",f"dim(C{j})"),
              singular.emit(f"base{j}",f"string(C{j})")]
    res=singular.run("\n".join(J),timeout=30,max_rss_gb=2.5,cores="4-7")
    print("projection faces",res.summary(),{k:a[:1100] for k,a in res.values.items()} if res.ok else res.reason,flush=True)
    if not res.ok:
        raise SystemExit(3)
    if any(errs):
        return
    graph={"s":C.constant(0)}|ln|{"k3v0":-G["g1"]/12-G["h"]**3/3}
    gpts=[graph.get(n,g) for n,g in G.items()]
    problems=[(i,len(f.compose(*gpts))) for i,f in enumerate(F) if f.compose(*gpts)]
    print("exact s=0 graph residual",problems,flush=True)
    if not vertical:
        low=["s"]+low
    base=ln|{"h":C.constant(0),"s":C.constant(0)}
    pts=[base.get(n,g) for n,g in G.items()]
    M=[[f.derivative(n).compose(*pts) for n in low] for f in F]
    free,rows,pivots=pivot_block(M,low,G)
    print("projection jac",len(pivots),free,flush=True)
    if not free:
        return
    # The augmented rank-drop locus can remain even though face is exactly L.
    if len(free)>3:
        return
    from flint import fmpq_mat
    def det(D):
        if len(D)==1:
            return D[0][0]
        if len(D)==2:
            return D[0][0]*D[1][1]-D[0][1]*D[1][0]
        return sum((-1)**j*D[0][j]*det([r[:j]+r[j+1:] for r in D[1:]]) for j in range(len(D)))
    M=[p for r in combinations([r for r in rows if any(r)],len(free)) if (p:=det(r))]
    ff=j48.active(M,names)
    if "g1" not in ff:
        ff.append("g1")
    ff+=["ig"]
    J=[singular.ring(P,ff),singular.ideal(M,char=P),
       "ideal J=I,ig*g1-1;option(redSB);ideal B=std(J);",
       singular.emit("basis","string(B)")]
    res=singular.run("\n".join(J),timeout=30,max_rss_gb=2.5,cores="4-7")
    print("rank-drop",res.summary(),res.values if res.ok else res.reason,flush=True)
    if not res.ok:
        raise SystemExit(3)


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("level",type=int)
    a.add_argument("--joined",action="store_true")
    a.add_argument("--vertical",action="store_true")
    args=a.parse_args()
    lev=args.level
    C,G,_=load_raw()
    F=load_partial(C,G,lev)
    if args.joined:
        F+=load_partial(C,G,f"{lev}_small")
    check(C,G,F,lev,args.vertical)
