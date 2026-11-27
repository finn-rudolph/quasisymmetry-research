# Last updated 2026-11-27 14:39 by X49
"""First-pole projective charts for raw level four or five."""
import argparse
from collections import Counter
import sys
from hashlib import sha256
from pathlib import Path

from flint import fmpq_mpoly_ctx
from qslib import singular
from raw49 import P,load_raw
from lower49 import level
from scaled49 import load_partial

sys.path.insert(0,"swarm/X47")
from triple import fan,dot


def run(G,F,lev,pivot,limit):
    ns=list(G)
    cols=[i for i,n in enumerate(ns) if level(n)==lev]
    ih,is_,ig=(ns.index(n) for n in ("h","s","g1"))
    active=[i for i,n in enumerate(ns) if (0<level(n)<=lev and n!=pivot)]
    coords=tuple(ns[i] for i in active)+("t","s","g1")
    R=fmpq_mpoly_ctx.get(coords)
    data=[]
    for f in F:
        d=max(sum(m[j] for j in cols) for m in f.monoms())
        parts={}
        for m,c in f.terms():
            t=d-sum(m[j] for j in cols)
            e=(int(m[ih]),int(m[is_]),int(t))
            k=tuple(int(m[j]) for j in active)+(int(t),int(m[is_]),int(m[ig]))
            assert k not in parts.setdefault(e,{})
            parts[e][k]=c
        data.append(parts)
    ds,regions=fan(data,(1,1,1))
    print("raw first pole level",lev,"pivot",pivot,"regions",len(regions),"cones",len(ds),flush=True)
    counts=Counter()
    cache={}
    for w,(d,verts) in sorted(ds.items(),key=lambda it:(it[1][0],it[0])):
        rows=[]
        for part in data:
            tm=min(dot(e,w) for e in part)
            f=R.from_dict({m:c for k,D in part.items() if dot(k,w)==tm for m,c in D.items()})
            a=f.term_content().monoms()[0]
            a=tuple(v if i>=len(active) else 0 for i,v in enumerate(a))
            rows.append(f/R.from_dict({a:1}))
        key=tuple(map(str,rows))
        if key not in cache:
            if any(f.is_constant() and int(f.leading_coefficient().p)%P for f in rows):
                cache[key]=-1,"constant"
            else:
                sc=[singular.ring(P,coords+("iv",)),singular.ideal(rows,char=P),
                    "ideal J=I,iv*t*s*g1-1; ideal B=std(J);",singular.emit("dim","dim(B)"),
                    singular.emit("size","size(B)")]
                ans=singular.run("\n".join(sc),timeout=limit,cores="4-7",max_rss_gb=2.5)
                if not ans.ok:
                    print("unfinished cone",w,d,verts,ans.summary(),ans.reason,flush=True)
                    raise SystemExit(3)
                cache[key]=int(ans.values["dim"]),ans.summary().split(";")[1].strip()
        k,msg=cache[key]
        print(w,"cone",d,"dim",k,msg,"rays",verts,flush=True)
        counts[k]+=1
    print("tally",pivot,dict(sorted(counts.items())),"systems",len(cache),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("level",type=int,choices=(4,5))
    p.add_argument("--pivot")
    p.add_argument("--time",type=int,default=20)
    a=p.parse_args()
    C,G,_=load_raw()
    F=load_partial(C,G,a.level+1)
    print("projection SHA-256",sha256(Path(f"swarm/X49/scratch/partial{a.level+1}.pkl").read_bytes()).hexdigest())
    for n in G:
        if level(n)==a.level and a.pivot in (None,n):
            run(G,F,a.level,n,a.time)
