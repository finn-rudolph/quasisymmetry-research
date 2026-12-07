"""Select short boundary identities; the later characteristic-zero checks use only the selected ones."""
import json

from flint import fmpq_mpoly_ctx
from qslib import singular
from generators import HERE
from find_lifts import sources,corrected


def cover(f):
    R=fmpq_mpoly_ctx.get(("a","u","v","w","h"))
    return R.from_dict({(a,u,v,2*e,h):c*2**int(e) for (a,u,v,e,h),c in f.terms()})


def choose(rels,pos):
    b,s=sources(pos)
    equations=[cover(f) for f in s]
    lifts=[cover(corrected(r,b,s)) for r in rels]
    names=lifts[0].context().names()
    src=[singular.ring(32003,names),singular.ideal(equations,names,char=32003),
         singular.ideal(lifts,names,char=32003,name="L"),"""
proc score(ideal B) {
    bigintvec num=hilb(B,2);
    int d=dim(B);
    int i;
    bigint v=0;
    for(i=1;i<=size(num);i++) {
        if(d==2) {v=v+num[i]*(42-i);}
        if(d==1) {v=v+num[i];}
    }
    return(v);
}
ideal B=std(I);
ideal C;
int j; bigint old=score(B); bigint val;
string use="";
for(j=1;j<=size(L);j++){
    if(reduce(L[j],B)!=0){
        C=std(B+ideal(L[j])); val=score(C);
        if(val<old){use=use+string(j-1)+","+string(val)+"|"; B=C; old=val;}
    }
    if(old==42){break;}
}
""",singular.emit("selected","use"),singular.emit("score","old")]
    result=singular.run("\n".join(src),timeout=240,max_rss_gb=2)
    print(pos,result.summary(),flush=True)
    if not result.ok:
        print(result.error_lines[:5],result.reason)
        raise SystemExit(3)
    print(result.values,flush=True)
    return [int(item.split(",")[0]) for item in result.values["selected"].split("|") if item]


if __name__=="__main__":
    rels=json.loads((HERE/"scratch"/"candidate_lifts.json").read_text())
    use=set()
    for pos in [(1,3,5),(1,2,3)]:
        use.update(choose(rels,pos))
    print("use",sorted(use),"sizes",[len(rels[i]) for i in sorted(use)])
    (HERE/"scratch"/"selected.json").write_text(json.dumps([rels[i] for i in sorted(use)]))
