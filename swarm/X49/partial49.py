# Last updated 2026-11-27 14:42 by X49
"""Exact elimination of high raw levels with lower levels protected."""
import argparse
import time
from hashlib import sha256
from pathlib import Path
from pickle import dumps

from qslib import singular
from raw49 import load_raw,j48,P
from lower49 import level


def strip_par_content(f,C,pset):
    if not f:
        return f,None
    mon=f.term_content().monoms()[0]
    exponents=tuple(e if i in pset else 0 for i,e in enumerate(mon))
    f/=C.from_dict({exponents:1})
    coef=f.leading_coefficient()
    assert int(coef.q)%P
    return (f/coef if int(coef.p)%P else f), (exponents if any(exponents) else None)


def partial(C,G,F,top,order="top"):
    names=list(G)
    ps=[names.index(n) for n in ("h","s","g1")]
    lower=[n for n in names if 0<level(n)<top]
    j48.strip_par_content=strip_par_content
    fs,pivots,guards,nonmono=j48.eliminate(F,C,names,ps,order=order,verbose=False,skip=lower,maxterms=600000)
    print("partial minimum level",top, "rows",len(fs),"terms",sum(map(len,fs)),
          "active",j48.active(fs,names),"guards",guards,flush=True)
    print("pivots",pivots,flush=True)
    retained = {"k8v1"} | ({"k4v4"} if top == 4 else set())
    if any(level(n)>=top and n not in retained for n in j48.active(fs,names)):
        raise SystemExit(3)
    if nonmono:
        print("nonmonomial leftovers",[(name,str(f)[:100]) for name,f,*tail in nonmono],flush=True)
    return fs


def face(C, G, F,top):
    R=[f.subs({"h":0,"s":0}) for f in F]
    names=j48.active(R,list(G))
    for n in G:
        if 0<level(n)<top and n not in names:
            names.append(n)
    if "g1" not in names:
        names.append("g1")
    names+=["ig"]
    sc=[singular.ring(P,names),singular.ideal(R,char=P),
        "ideal J=I,ig*g1-1; option(redSB); ideal B=std(J);",
        singular.emit("dim","dim(B)"),singular.emit("size","size(B)"),
        singular.emit("first","string(B[1])"),
        "ideal E=eliminate(B,ig);",singular.emit("base","string(E)")]
    t=time.monotonic()
    ans=singular.run("\n".join(sc),timeout=90,max_rss_gb=2.5,cores="4-7")
    if not ans.ok:
        print(ans.summary(),ans.reason,flush=True)
        raise SystemExit(3)
    print(ans.summary(),{label:value[:900] for label,value in ans.values.items()},
          "wall",round(time.monotonic()-t,1),flush=True)


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("top",type=int,choices=range(4,9))
    a.add_argument("--order",choices=("top","small"),default="top")
    args=a.parse_args()
    C,G,F=load_raw()
    fs=partial(C,G,F,args.top,args.order)
    data=dumps((list(G),[{tuple(m):(int(c.p),int(c.q)) for m,c in f.terms()} for f in fs]))
    suffix = "_small" if args.order == "small" else ""
    dest=Path(f"swarm/X49/scratch/partial{args.top}{suffix}.pkl")
    dest.write_bytes(data)
    print("export sha256",sha256(data).hexdigest(),flush=True)
    face(C,G,fs,args.top)
