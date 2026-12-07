"""Discovery test for small lift subsets. The global rational chart test reached its time limit."""
import argparse
import json
from itertools import combinations

from flint import fmpq_mpoly_ctx
from qslib import singular
from generators import HERE
from find_lifts import sources,corrected


def chart(fs,centre):
    names=fs[0].context().names()
    r=fmpq_mpoly_ctx.get(tuple(n for n in names if n!=centre))
    vals=dict(zip(r.names(),r.gens()))
    vals[centre]=r.constant(1)
    return [f.compose(*(vals[n] for n in names),ctx=r) for f in fs]


def check(fs,cs,p,fast=False):
    results={}
    for centre in ("u","v"):
        a=chart(fs,centre)
        b=chart(cs,centre)
        names=a[0].context().names()
        src=[singular.ring(p,names),singular.ideal(a,names,char=p),
             singular.ideal(b,names,char=p,name="L"),"ideal G=std(I+L);",
             singular.emit("len","vdim(G)")]
        if not fast:
            mons=",".join(n+"^7" for n in names)
            src += [singular.emit("support",f"size(reduce(ideal({mons}),G))"),
                    "ideal B=I+maxideal(5);",
                    singular.emit("jet","vdim(std(B))"),
                    singular.emit("jet1","vdim(std(B+ideal(h)))"),
                    singular.emit("jet2","vdim(std(B+ideal(h^2)))"),
                    singular.emit("jet3","vdim(std(B+ideal(h^3)))"),
                    singular.emit("basis","lead(G)")]
        res=singular.run("\n".join(src),timeout=180,max_rss_gb=2)
        if not res.ok:
            print(res.summary(),res.error_lines[:4],flush=True)
            raise SystemExit(3)
        if fast and res.values["len"]!="7":
            return False
        results[centre]=res.values
    if fast:
        return True
    R=fmpq_mpoly_ctx.get(("a","e"))
    a,e=R.gens()
    z=R.constant(0)
    lone=[f.compose(a,z,z,e,R.constant(1),ctx=R) for f in fs+cs]
    cmd=[singular.ring(p,R.names()),singular.ideal(lone,R.names(),char=p),
         singular.emit("unit","int(reduce(1,std(I))==0)")]
    res=singular.run("\n".join(cmd),timeout=90,max_rss_gb=1)
    if not res.ok:
        print(res.summary(),res.error_lines[:4],flush=True)
        raise SystemExit(3)
    assert res.values["unit"]=="1"
    for k,V in results.items():
        print(k,V,flush=True)
        assert [int(V[f]) for f in ("len","support","jet","jet1","jet2","jet3")]==[7,0,17,10,16,17]
    print("u=v=0, h=1: unit",flush=True)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--select",action="store_true")
    args=ap.parse_args()
    src=HERE/"scratch"/"selected.json" if args.select else HERE/"lifts.json"
    rels=json.loads(src.read_text())
    prepared=[]
    for pos in ((1,3,5),(1,2,3)):
        b,s=sources(pos)
        c=[corrected(r,b,s) for r in rels]
        if not args.select:
            print("direction",pos,"rational identities",len(c),"sizes",list(map(len,rels)),flush=True)
            check(s,c,0)
        prepared.append((s,c))
    if args.select:
        for n in range(1,len(rels)+1):
            for ix in combinations(range(len(rels)),n):
                if all(check(s,[c[j] for j in ix],32003,True) for s,c in prepared):
                    print("selected indices",ix,"sizes",[len(rels[j]) for j in ix],flush=True)
                    (HERE/"lifts.json").write_text(json.dumps([rels[j] for j in ix],indent=0)+"\n")
                    return
        raise SystemExit(3)


if __name__=="__main__":
    main()
