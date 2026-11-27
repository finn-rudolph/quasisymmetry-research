# Last updated 2026-11-27 14:34 by X49
"""Weighted projective jet infinity and simultaneous h,s zero."""
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path
from pickle import loads

from flint import fmpq,fmpq_mpoly_ctx
from qslib import singular
from raw49 import P
sys.path.insert(0,"swarm/X47")
from mixed import chart
from triple import dot,fan


def run(A,j):
    source=A["names"]
    weights=(5,1,4)
    assert source[:3]==["k3v1","k3v3","k4v4"]
    rows=chart(A["polys"],j)
    others=tuple(n for i,n in enumerate(source[:3]) if i!=j)
    ns=others+("t","s","g1")
    C=fmpq_mpoly_ctx.get(ns)
    data=[]
    for f in rows:
        parts={}
        for (a,b,d,h,s,g),coef in f.items():
            e=(int(h),int(s),int(d))
            parts.setdefault(e,{})[(int(a),int(b),int(d),int(s),int(g))]=coef
        data.append(parts)
    dirs,cells=fan(data,(1,1,1))
    print("chart",source[j],"degree weights",weights,"regions",len(cells),"cones",len(dirs),flush=True)
    tall=Counter(); cache={}
    for wt,(dim,rays) in sorted(dirs.items(),key=lambda t:(t[1][0],t[0])):
        F=[]
        for data0 in data:
            v=min(dot(wt,m) for m in data0)
            ts={m:fmpq(*a) for u,b in data0.items() if dot(wt,u)==v for m,a in b.items()}
            p=C.from_dict(ts)
            exps=p.term_content().monoms()[0]
            p/=C.from_dict({(0,0)+tuple(exps[2:]):1})
            F.append(p)
        key=tuple(map(str,F))
        if key not in cache:
            if any(f.is_constant() and int(f.leading_coefficient().p)%P for f in F):
                cache[key]=-1,"constant",""
            else:
                sc=[singular.ring(P,ns+("iv",)),singular.ideal(F,char=P),
                    "ideal J=I,iv*t*s*g1-1;option(redSB);ideal B=std(J);",
                    singular.emit("dim","dim(B)"),singular.emit("basis","string(B)")]
                res=singular.run("\n".join(sc),timeout=25,max_rss_gb=2.5,cores="4-7")
                if not res.ok:
                    print("unfinished",wt,res.summary(),res.reason,flush=True)
                    raise SystemExit(3)
                cache[key]=(int(res.values["dim"]),res.summary().split(";")[1].strip(),res.values["basis"][:180])
        d,tr,note=cache[key]
        tall[d]+=1
        print("cone",dim,"direction",wt,"dimension",d,tr,"rays",rays,note,flush=True)
    print("chart tally",source[j],dict(sorted(tall.items())),"systems",len(cache),flush=True)


if __name__=="__main__":
    path=Path(sys.argv[1])
    data=path.read_bytes()
    print("core sha256",sha256(data).hexdigest())
    A=loads(data)
    for j in range(3):
        run(A,j)
